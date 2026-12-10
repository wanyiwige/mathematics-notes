"""教材16.5计算实习；依赖 numpy、matplotlib。"""
from pathlib import Path
import json, math, time, statistics
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
OUT=Path(__file__).resolve().parent
def timing(fn):
    out=[]
    for _ in range(15):
        t=time.perf_counter(); fn(); out.append(time.perf_counter()-t)
    return statistics.median(out)
def direct(a,b):
    c=np.zeros(len(a)+len(b)-1)
    for i,v in enumerate(a):
        for j,w in enumerate(b): c[i+j]+=v*w
    return c
runs=[]
for N in (32,64,128):
    k=np.arange(N)
    x=np.sin(2*np.pi*3*k/N)+.4*np.cos(2*np.pi*7*k/N)+.05*np.sin(2*np.pi*11*k/N)
    X=np.fft.fft(x); errors=[]
    for rate in (.02,.1,.3):
        z=np.fft.ifft(np.where(abs(X)<rate*N,0,X))
        errors.append({'threshold_over_N':rate,'rms_error':float(np.sqrt(np.mean(abs(z-x)**2))),'imag_error':float(max(abs(z.imag)))})
    y=np.exp(-k/N); M=1<<(2*N-2).bit_length(); ref=direct(x,y)
    def fast(): return np.fft.ifft(np.fft.fft(x,M)*np.fft.fft(y,M)).real[:2*N-1]
    err=float(max(abs(ref-fast()))); assert err<1e-11
    cyc=np.fft.ifft(np.fft.fft(x)*np.fft.fft(y)).real
    fold=ref[:N].copy(); fold[:N-1]+=ref[N:]
    assert max(abs(cyc-fold))<1e-11
    runs.append({'N':N,'thresholds':errors,'convolution_error':err,'direct_median_seconds':timing(lambda:direct(x,y)),'fft_median_seconds':timing(fast)})
    if N==128:
        fig,axs=plt.subplots(3,1,figsize=(8,7),layout='constrained')
        axs[0].plot(k,x,lw=1); axs[0].set(title='Original sequence (N=128)',xlabel='Sample k')
        axs[1].stem(np.arange(N//2+1),abs(X[:N//2+1])/N,basefmt=' '); axs[1].set(title='DFT magnitude / N',xlabel='Frequency bin')
        for rate in (.02,.1,.3):
            z=np.fft.ifft(np.where(abs(X)<rate*N,0,X)).real
            axs[2].plot(k,z-x,label=f'threshold = {rate} N',lw=1)
        axs[2].set(title='Reconstruction error',xlabel='Sample k'); axs[2].legend(fontsize=8)
        for ax in axs: ax.grid(alpha=.2)
        fig.savefig(OUT/'fft-practice.pdf'); plt.close(fig)
m=8; a=np.zeros(2*m+2); b=np.zeros(2*m+1)
for n in range(m+1):
    a[2*n+1]=(-1)**n/math.factorial(2*n+1); b[2*n]=(-1)**n/math.factorial(2*n)
fft=np.fft.ifft(np.fft.fft(a,64)*np.fft.fft(b,64)).real[:len(a)+len(b)-1]
ref=np.convolve(a,b); theory=np.zeros(2*m+2)
for n in range(m+1): theory[2*n+1]=(-1)**n*2**(2*n)/math.factorial(2*n+1)
poly={'m':m,'fft_vs_direct_error':float(max(abs(fft-ref))),'taylor_error_degrees_0_to_17':float(max(abs(fft[:2*m+2]-theory))),'direct_coefficients':ref.tolist(),'fft_coefficients':fft.tolist()}
assert poly['fft_vs_direct_error']<1e-12 and poly['taylor_error_degrees_0_to_17']<1e-12
data={'normalization':'DFT unnormalized; IFFT divided by N','sequence_runs':runs,'polynomial':poly,'timing':'Median of 15 runs including Python overhead, not an asymptotic benchmark.'}
(OUT/'fft-results.json').write_text(json.dumps(data,indent=2),encoding='utf-8')
print(json.dumps({'runs':runs,'polynomial_errors':{k:v for k,v in poly.items() if 'error' in k}},indent=2))
