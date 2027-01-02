---
title: "writems(1)"
name: "writems"
section: "1"
letter: "w"
url: "/docs/linux/man/1-writems/"
description: "writems – Create one or more MeasurementSets"
---

<p>writems – Create one or more MeasurementSets</p> <h2>SYNOPSIS</h2>
<pre><code>writems parm=value ...</code></pre><h2>Parameters</h2>
<dl> 
<dt><b>nms</b></dt> 
<dd>Number of MeasurementSets to create (0 means 1 MS without suffix; default, &gt;0 also creates MultiMS)</dd> 
<dt><b>msname</b></dt> 
<dd>Name of the output MeasurementSet (suffix _p&lt;i&gt; is added if nms&gt;0)</dd> 
<dt><b>ra</b></dt> 
<dd>One or more J2000 Right Ascensions (as hh:mm:ss.sss); defines the fields</dd> 
<dt><b>dec</b></dt> 
<dd>One or more J2000 Declinations (as dd.mm.ss.sss); defines the fields</dd> 
<dt><b>anttab</b></dt> 
<dd>Name of the ANTENNA table giving the antenna parameters to use (zero/empty values if not given)</dd> 
<dt><b>startfreq</b></dt> 
<dd>Start frequency (Hz) per spw (1 value counts on for other spws; default: 1e9)</dd> 
<dt><b>chanwidth</b></dt> 
<dd>Channel frequency width (Hz) per spw (1 value applies to all spws; default: 1e6)</dd> 
<dt><b>starttime</b></dt> 
<dd>Start time (e.g., 23Mar2016/12:00:00)</dd> 
<dt><b>timestep</b></dt> 
<dd>Time interval (sec; default: 1)</dd> 
<dt><b>ntime</b></dt> 
<dd>Number of time steps (default: 1) <b>ntimefield</b> Number of time steps per field (0=all fields for all times; default)</dd> 
<dt><b>nspw</b></dt> 
<dd>Number of spectral windows (default: 1)</dd> 
<dt><b>npol</b></dt> 
<dd>Number of polarizations per spectral window; 1 value applies to all spws (default: 4)</dd> 
<dt><b>nchan</b></dt> 
<dd>Number of channels per spectral window; 1 value applies to all spws (default: 256)</dd> 
<dt><b>nant</b></dt> 
<dd>Number of antennae to use; it anttab is given maximum to use is its size (default: 0)</dd> 
<dt><b>calcuvw</b></dt> 
<dd>Calculate UVW coordinates? (default: false)</dd> 
<dt><b>autocorr</b></dt> 
<dd>Write autocorrelations? (default: true)</dd> 
<dt><b>weightspectrum</b></dt> 
<dd>Write WEIGHT_SPECTRUM column? (default: false)</dd> 
<dt><b>imagercolumns</b></dt> 
<dd>Write imager columns (MODEL_DATA, CORRECTED_DATA)? (default: false)</dd> 
<dt><b>rowwise</b></dt> 
<dd>Write the data row wise (thus a put per row) (default: true)</dd> 
<dt><b>nflagbits</b></dt> 
<dd>int Write multiple flag bits (0, 8, 16 or 32) mapped to FLAG (default: 0)</dd> 
<dt><b>flagcolumn</b></dt> 
<dd>Name of the FlagBits column if nflagbits&gt;0 (default: &quot;FLAG_BITS&quot;)</dd> 
<dt><b>tilesize</b></dt> 
<dd>Size of data tiles (KBytes); default is 1024</dd> 
<dt><b>tilesizefreq</b></dt> 
<dd>Number of channels in data tiles; default is all channels</dd> 
<dt><b>multifile</b></dt> 
<dd>Use the MultiFile feature? (default: false)</dd> 
<dt><b>multihdf5</b></dt> 
<dd>Use the MultiHDF5 feature? (default: false)</dd> 
<dt><b>mfsize</b></dt> 
<dd>MultiFile/HDF5 block size (KBytes); default is tilesize</dd> 
<dt><b>ashdf5</b></dt> 
<dd>bool Write the data in HDF5 format (default: false)</dd>
</dl>
