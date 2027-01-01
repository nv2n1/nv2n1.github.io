---
title: "i.ifft(1)"
name: "i-ifft"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i-ifft/"
description: "i.ifft – Inverse Fast Fourier Transform (IFFT) for image processing."
---

<p><i></i><b>i.ifft</b> - Inverse Fast Fourier Transform (IFFT) for image processing.</p> <h2>KEYWORDS</h2>
<p>imagery, transformation, Fast Fourier Transform</p> <h2>SYNOPSIS</h2>
<p>i.ifft i.ifft --help i.ifft real=name imaginary=name output=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>real</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input raster map (image fft, real part)</dd> 
<dt><b>imaginary</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input raster map (image fft, imaginary part</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>i.ifft</i> is an image processing program based on the algorithm given by Frigo et al. (1998), that converts real and imaginary frequency space images (produced by <i>i.fft</i>) into a normal image.</p> <h2>NOTES</h2>
<p>The current mask is respected when reading the real and imaginary component files; thus, creating a mask is a primary step for selecting the portion of the frequency space data to be included in the inverse transform. The module <i>wxGUI vector digitizer</i> can be used to create masks while viewing the real or imaginary component image. Alternatively <i>r.circle</i> can be used to generate high-, low- and donut filters specifying the DC point as circle/ring center. When <i>i.ifft</i> is executed, it (automatically) uses the same GRASS region definition setting that was used during the original transformation done with <i>i.fft</i>.</p> <h2>REFERENCES</h2> <ul> <li>M. Frigo and S. G. Johnson (1998): &quot;FFTW: An Adaptive Software Architecture for the FFT&quot;. See www.fftw.org: FFTW is a C subroutine library for computing the Discrete Fourier Transform (DFT) in one or more dimensions, of both real and complex data, and of arbitrary input size.</li> <li>Richards, J.A (1986): <b>Remote Sensing Digital Image</b> <b>Analysis</b>, Springer-Verlag, 1986.</li> <li>Personal communication, between program author and Ali R. Vali, Space Research Center, University of Texas, Austin, 1990.</li>
</ul> <h2>SEE ALSO</h2>
<p><i></i> <i>i.cca,</i> <i>g.gui.iclass,</i> <i>i.fft,</i> <i>i.pca,</i> <i>r.circle,</i> <i>wxGUI vector digitizer</i> <i></i></p> <h2>AUTHORS</h2>
<p>David Satnik, GIS Laboratory, Central Washington University <br/> Glynn Clements (FFTW support)</p> <h2>SOURCE CODE</h2>
<p>Available at: i.ifft source code (history)</p>
<p>Latest change: Friday Jan 02 21:25:59 2026 in commit: 83362df5af36c1e7d95fad93dff0a57b4dfde476</p>
<p>Main index | Imagery index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
