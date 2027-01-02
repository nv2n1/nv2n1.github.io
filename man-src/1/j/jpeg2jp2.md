---
title: "jpeg2jp2(1)"
name: "jpeg2jp2"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jpeg2jp2/"
description: "jpeg2jp2 – Convert JPEG to JPEG 2000."
---

<p>jpeg2jp2 – Convert JPEG to JPEG 2000.</p> <h2>DESCRIPTION</h2>
<p>usage: jpeg2jp2 [--capture-resolution VRESC HRESC] [--display-resolution VRESD HRESD] [--cratio CRATIO [CRATIO ...]] [--psnr PSNR [PSNR ...]] [--codeblocksize cblkh cblkw] [--numres NUMRES] [--prog {lrcp,rlcp,rpcl,prcl,cprl}] [--irreversible] [--eph] [--plt] [--sop] [--num-threads NUM_THREADS] [--tilesize NROWS NCOLS] [--include-icc-profile] [--help] [--verbosity {critical,error,warning,info,debug}] jpeg jp2k</p> <h3>options:</h3>
<dl> 
<dt><b>--help</b>, <b>-h</b></dt> 
<dd>Show this help message and exit</dd> 
<dt><b>--verbosity</b> {critical,error,warning,info,debug}</dt> 
<dd>Logging level, one of &quot;critical&quot;, &quot;error&quot;, &quot;warning&quot;, &quot;info&quot;, or &quot;debug&quot;. (default: warning)</dd>
</dl> <h3>JP2K:</h3>
<dl> 
 
<dd>Pass-through arguments to Jp2k.</dd>
</dl>
<dl> 
<dt><b>--capture-resolution</b> VRESC HRESC</dt> 
<dd>Capture resolution parameters (default: None)</dd> 
<dt><b>--display-resolution</b> VRESD HRESD</dt> 
<dd>Display resolution parameters (default: None)</dd> 
<dt><b>--cratio</b> CRATIO [CRATIO ...]</dt> 
<dd>Compression ratios for successive layers. (default: None)</dd> 
<dt><b>--psnr</b> PSNR [PSNR ...]</dt> 
<dd>PSNR for successive layers. (default: None)</dd> 
<dt><b>--codeblocksize</b> cblkh cblkw</dt> 
<dd>Codeblock size. (default: None)</dd> 
<dt><b>--numres</b> NUMRES</dt> 
<dd>Number of decomposition levels. (default: 6)</dd> 
<dt><b>--prog</b> {lrcp,rlcp,rpcl,prcl,cprl}</dt> 
<dd>Progression order. (default: lrcp)</dd> 
<dt><b>--irreversible</b></dt> 
<dd>Use irreversible 9x7 transform. (default: False)</dd> 
<dt><b>--eph</b></dt> 
<dd>Generate EPH markers. (default: False)</dd> 
<dt><b>--plt</b></dt> 
<dd>Generate PLT markers. (default: False)</dd> 
<dt><b>--sop</b></dt> 
<dd>Generate SOP markers. (default: False)</dd> 
<dt><b>--num-threads</b> NUM_THREADS</dt> 
<dd>Use this many threads/cores. (default: 1)</dd> 
<dt><b>--tilesize</b> NROWS NCOLS</dt> 
<dd>Dimensions of JP2K tile. If not provided, the JPEG2000 image will be written as a single tile. (default: None)</dd>
</dl> <h3>JPEG:</h3>
<dl> 
 
<dd>Arguments specific to conversion of JPEG imagery.</dd>
</dl>
<dl> 
<dt><b>--include-icc-profile</b></dt> 
<dd>If specified, subsume any ICC profile found in an APP2 segment(s) into the colour specification box. This will involve a file copy and is therefore a potentially costly operation. (default: False)</dd> 
<dt>jpeg</dt> 
<dd>Input JPEG file.</dd> 
<dt>jp2k</dt> 
<dd>Output JPEG 2000 file.</dd>
</dl>
