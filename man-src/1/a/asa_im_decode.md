---
title: "asa_im_decode(1)"
name: "asa_im_decode"
section: "1"
letter: "a"
url: "/docs/linux/man/1-asa_im_decode/"
description: "asa_im_decode – asa_im_decode"
---

<p>asa_im_decode – asa_im_decode</p> <h2>SYNOPSIS</h2>
<pre><code>asa_im_decode &lt;asa_im&gt; &lt;asa_ins&gt; &lt;out&gt; &lt;outType&gt; &lt;near_range&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This program is part of GMTSAR.</p>
<p>*** asa_im_decode v1.1 by smb ***</p>
<p>Decodes Envisat ASAR Image Mode Level 0 data.</p>
<dl> 
<dt>asa_im</dt> 
<dd>input image file(s) (multiple files if merging along-track)</dd> 
<dt>asa_ins</dt> 
<dd>input auxiliary instrument characterization data file</dd> 
<dt>out</dt> 
<dd>output raw data file</dd> 
<dt>outType</dt> 
<dd>output file type (1=byte,4=float)</dd> 
<dt>near_range</dt> 
<dd>near range to which to align all lines (0=use first line near range)</dd>
</dl>
<p>Notes:</p>
<p>out is a complex file with no headers (byte/float I1, byte/float Q1, byte/float I2, byte/float Q2, ...)</p>
<p>if outType is byte, then the decoded floats are multiplied by 127.5, shifted by 127.5, rounded to the nearest integer and limited to the range 0-255</p>
<p>starting range computed as (rank*pri+windowStartTime)*c/2 where rank is the number of pri between transmitted pulse and return echo</p>
<p>calibration/noise lines are replaced with previous echo data line</p>
<p>missing lines within a data set and between adjacent along-track data sets are filled with zeroes in float mode and 0.*127.5+127.5 + .5 = 128 for byte mode</p>
<p>auxiliary data files can be found at http://envisat.esa.int/services/auxiliary_data/asar/</p>
<p>Envisat ASAR Product Handbook, Issue 1.1, 1 December 2002 can be found at http://envisat.esa.int/dataproducts/asar/CNTR6-3-6.htm#eph.asar.asardf.0pASA_IM__0P</p>
<p>*** asa_im_decode v1.1 by smb ***</p>
<p>Decodes Envisat ASAR Image Mode Level 0 data.</p>
<p>Usage: asa_im_decode &lt;asa_im&gt; &lt;asa_ins&gt; &lt;out&gt; &lt;outType&gt; &lt;near_range&gt;</p>
<dl> 
<dt>asa_im</dt> 
<dd>input image file(s) (multiple files if merging along-track)</dd> 
<dt>asa_ins</dt> 
<dd>input auxiliary instrument characterization data file</dd> 
<dt>out</dt> 
<dd>output raw data file</dd> 
<dt>outType</dt> 
<dd>output file type (1=byte,4=float)</dd> 
<dt>near_range</dt> 
<dd>near range to which to align all lines (0=use first line near range)</dd>
</dl>
<p>Notes:</p>
<p>out is a complex file with no headers (byte/float I1, byte/float Q1, byte/float I2, byte/float Q2, ...)</p>
<p>if outType is byte, then the decoded floats are multiplied by 127.5, shifted by 127.5, rounded to the nearest integer and limited to the range 0-255</p>
<p>starting range computed as (rank*pri+windowStartTime)*c/2 where rank is the number of pri between transmitted pulse and return echo</p>
<p>calibration/noise lines are replaced with previous echo data line</p>
<p>missing lines within a data set and between adjacent along-track data sets are filled with zeroes in float mode and 0.*127.5+127.5 + .5 = 128 for byte mode</p>
<p>auxiliary data files can be found at http://envisat.esa.int/services/auxiliary_data/asar/</p>
<p>Envisat ASAR Product Handbook, Issue 1.1, 1 December 2002 can be found at http://envisat.esa.int/dataproducts/asar/CNTR6-3-6.htm#eph.asar.asardf.0pASA_IM__0P</p>
