---
title: "i.fft(1)"
name: "i-fft"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i-fft/"
description: "i.fft – Fast Fourier Transform (FFT) for image processing."
---

<p><i></i><b>i.fft</b> - Fast Fourier Transform (FFT) for image processing.</p> <h2>KEYWORDS</h2>
<p>imagery, transformation, Fast Fourier Transform</p> <h2>SYNOPSIS</h2>
<p>i.fft i.fft --help i.fft input=name real=name imaginary=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>--overwrite</b></dt> 
<dd>Allow output files to overwrite existing files</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>input</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input raster map</dd> 
<dt><b>real</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output real part arrays stored as raster map</dd> 
<dt><b>imaginary</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output imaginary part arrays stored as raster map</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>i.fft</i> is an image processing program based on the FFT algorithm given by Frigo et al. (1998), that processes a single input raster map layer (<b>input</b>) and constructs the real and imaginary Fourier components in frequency space.</p> <h2>NOTES</h2>
<p>The real and imaginary components are stored into the <b>real</b> and <b>imaginary</b> raster map layers. In these raster map layers the low frequency components are in the center and the high frequency components are toward the edges. The <b>input</b> need not be square. A color table is assigned to the resultant map layer.</p>
<p>The current geographic region and mask settings are respected when reading the input file. The presence of nulls or a mask will make the resulting fast Fourier transform invalid.</p> <h2>EXAMPLE</h2>
<p>North Carolina example: <br/>
</p>
<pre>g.region raster=lsat7_2002_70
i.fft input=lsat7_2002_70 real=lsat7_2002_70.real imaginary=lsat7_2002_70.imag
# set region to resulting FFT output map (due to new FFT coordinate space):
g.region raster=lsat7_2002_70.real -p
d.mon x0
d.rast lsat7_2002_70.real
d.rast lsat7_2002_70.imag
</pre> <h2>REFERENCES</h2> <ul> <li>M. Frigo and S. G. Johnson (1998): &quot;FFTW: An Adaptive Software Architecture for the FFT&quot;. See www.FFTW.org: FFTW is a C subroutine library for computing the Discrete Fourier Transform (DFT) in one or more dimensions, of both real and complex data, and of arbitrary input size.</li> <li>John A. Richards, 1986. Remote Sensing Digital Image Analysis, Springer-Verlag.</li> <li>Personal communication, between program author and Ali R. Vali, Space Research Center, University of Texas, Austin, 1990.</li>
</ul> <h2>SEE ALSO</h2>
<p><i></i> <i>i.cca,</i> <i>g.gui.iclass,</i> <i>i.ifft,</i> <i>i.pca</i> <i></i></p> <h2>AUTHORS</h2>
<p>David Satnik, GIS Laboratory, Central Washington University <br/> Glynn Clements (FFTW support)</p> <h2>SOURCE CODE</h2>
<p>Available at: i.fft source code (history)</p>
<p>Latest change: Friday Jan 02 21:25:59 2026 in commit: 83362df5af36c1e7d95fad93dff0a57b4dfde476</p>
<p>Main index | Imagery index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
