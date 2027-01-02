---
title: "tiff2jp2(1)"
name: "tiff2jp2"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tiff2jp2/"
description: "tiff2jp2 – convert TIFF to JPEG 2000."
---

<p>tiff2jp2 – convert TIFF to JPEG 2000.</p> <h2>DESCRIPTION</h2>
<p>usage: tiff2jp2 [-h] [--tilesize h w]</p>
<dl> 
 
<dd>[--verbosity {critical,error,warning,info,debug}] [--cratio CRATIO] [--psnr PSNR] [--codeblocksize cblkh cblkw] [--numres NUMRES] [--prog {lrcp,rlcp,rpcl,prcl,cprl}] [--irreversible] [--eph] [--plt] [--sop] [--nouuid] tifffile jp2kfile</dd>
</dl>
<p>Convert TIFF to JPEG 2000.</p> <h3>positional arguments:</h3>
<dl> 
 
<dd>tifffile jp2kfile</dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--tilesize</b> h w</dt> 
<dd>Dimensions of JP2K tile. (default: None)</dd> 
<dt><b>--verbosity</b> {critical,error,warning,info,debug}</dt> 
<dd>Logging level, one of &quot;critical&quot;, &quot;error&quot;, &quot;warning&quot;, &quot;info&quot;, or &quot;debug&quot;. (default: warning)</dd> 
<dt><b>--cratio</b> CRATIO</dt> 
<dd>Compression ratio for successive layers. You may specify more than once to get multiple layers. (default: None)</dd> 
<dt><b>--psnr</b> PSNR</dt> 
<dd>PSNR for successive layers. You may specify more than once to get multiple layers. (default: None)</dd> 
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
<dt><b>--nouuid</b></dt> 
<dd>Do not create UUID box for TIFF metadata. (default: True)</dd>
</dl>
<p>Normally you should at least provide the tilesize argument. tiff2jp2 will NOT automatically use the TIFF tile dimensions (if tiled).</p>
<dl> 
 
<dd>[--verbosity {critical,error,warning,info,debug}] [--cratio CRATIO] [--psnr PSNR] [--codeblocksize cblkh cblkw] [--numres NUMRES] [--prog {lrcp,rlcp,rpcl,prcl,cprl}] [--irreversible] [--eph] [--plt] [--sop] [--nouuid] tifffile jp2kfile</dd>
</dl>
<p>tiff2jp2: error: the following arguments are required: tifffile, jp2kfile</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>usage:</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>usage:</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info usage:</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
