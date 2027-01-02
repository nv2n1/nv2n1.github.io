---
title: "xcorr(1)"
name: "xcorr"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xcorr/"
description: "xcorr – xcorr"
---

<p>xcorr – xcorr</p> <h2>SYNOPSIS</h2>
<pre><code>xcorr master.PRM aligned.PRM [-time] [-real] [-freq] [-nx n] [-ny n] [-xsearch xs] [-ysearch ys]</code></pre><h2>DESCRIPTION</h2>
<p>This program is part of GMTSAR.</p>
<dl> 
 
<dd>xcorr [GMTSAR] - Compute 2-D cross-correlation of two images</dd>
</dl>
<p>master.PRM PRM file for reference image aligned.PRM PRM file of secondary image <b>-time</b> use time cross-correlation <b>-freq</b> use frequency cross-correlation (default) <b>-real</b> read float numbers instead of complex numbers <b>-noshift</b> ignore ashift and rshift in prm file (set to 0) <b>-nx</b> nx number of locations in x (range) direction (int) <b>-ny</b> ny number of locations in y (azimuth) direction (int) <b>-nointerp</b> do not interpolate correlation function <b>-range_interp</b> ri interpolate range by ri (power of two) [default: 2] <b>-norange</b> do not range interpolate <b>-xsearch</b> xs search window size in x (range) direction (int power of 2 [32 64 128 256]) <b>-ysearch</b> ys search window size in y (azimuth) direction (int power of 2 [32 64 128 256]) <b>-interp</b> factor interpolate correlation function by factor (int) [default, 16] <b>-v</b> verbose output:</p>
<dl> 
 
<dd>freq_xcorr.dat (default) time_xcorr.dat (if <b>-time</b> option))</dd>
</dl>
<p>use fitoffset.csh to convert output to PRM format</p>
<p>Example: xcorr IMG-HH-ALPSRP075880660-H1.0__A.PRM IMG-HH-ALPSRP129560660-H1.0__A.PRM <b>-nx</b> 20 <b>-ny</b> 50 xcorr file1.grd file2.grd <b>-nx</b> 20 <b>-ny</b> 50 (takes grids with real numbers)</p>
<p>Usage: xcorr master.PRM aligned.PRM [-time] [-real] [-freq] [-nx n] [-ny n] [-xsearch xs] [-ysearch ys] master.PRM PRM file for reference image aligned.PRM PRM file of secondary image <b>-time</b> use time cross-correlation <b>-freq</b> use frequency cross-correlation (default) <b>-real</b> read float numbers instead of complex numbers <b>-noshift</b> ignore ashift and rshift in prm file (set to 0) <b>-nx</b> nx number of locations in x (range) direction (int) <b>-ny</b> ny number of locations in y (azimuth) direction (int) <b>-nointerp</b> do not interpolate correlation function <b>-range_interp</b> ri interpolate range by ri (power of two) [default: 2] <b>-norange</b> do not range interpolate <b>-xsearch</b> xs search window size in x (range) direction (int power of 2 [32 64 128 256]) <b>-ysearch</b> ys search window size in y (azimuth) direction (int power of 2 [32 64 128 256]) <b>-interp</b> factor interpolate correlation function by factor (int) [default, 16] <b>-v</b> verbose output:</p>
<dl> 
 
<dd>freq_xcorr.dat (default) time_xcorr.dat (if <b>-time</b> option))</dd>
</dl>
<p>use fitoffset.csh to convert output to PRM format</p>
<p>Example: xcorr IMG-HH-ALPSRP075880660-H1.0__A.PRM IMG-HH-ALPSRP129560660-H1.0__A.PRM <b>-nx</b> 20 <b>-ny</b> 50 xcorr file1.grd file2.grd <b>-nx</b> 20 <b>-ny</b> 50 (takes grids with real numbers)</p>
