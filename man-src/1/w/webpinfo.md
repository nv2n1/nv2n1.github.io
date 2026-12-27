---
title: "webpinfo(1)"
name: "webpinfo"
section: "1"
letter: "w"
url: "/docs/linux/man/1-webpinfo/"
description: "webpinfo – print out the chunk level structure of WebP files along with basic integrity checks."
---

<p>webpinfo – print out the chunk level structure of WebP files along with basic integrity checks.</p> <h2>SYNOPSIS</h2>
<pre><code>webpinfo OPTIONS INPUT
webpinfo [-h|-help|-H|-longhelp]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents the <b>webpinfo</b> command.</p>
<p><b>webpinfo</b> can be used to print out the chunk level structure and bitstream header information of WebP files. It can also check if the files are of valid WebP format.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-version</b></dt> 
<dd>Print the version number (as major.minor.revision) and exit.</dd> 
<dt><b>-quiet</b></dt> 
<dd>Do not show chunk parsing information.</dd> 
<dt><b>-diag</b></dt> 
<dd>Show parsing error diagnosis.</dd> 
<dt><b>-summary</b></dt> 
<dd>Show chunk stats summary.</dd> 
<dt><b>-bitstream_info</b></dt> 
<dd>Parse bitstream header.</dd> 
<dt><b>-h, -help</b></dt> 
<dd>A short usage summary.</dd> 
<dt><b>-H, -longhelp</b></dt> 
<dd>Detailed usage instructions.  </dd>
</dl> <h2>INPUT</h2>
<p>Input files in WebP format. Input files must come last, following options (if any). There can be multiple input files.</p>
 <h2>EXIT STATUS</h2>
<p>If there were no problems during execution, <b>webpinfo</b> exits with the value of the C constant <b>EXIT_SUCCESS</b>. This is usually zero.</p>
<p>If an error occurs, <b>webpinfo</b> exits with the value of the C constant <b>EXIT_FAILURE</b>. This is usually one.</p>
 <h2>EXAMPLES</h2>
<p>webpinfo -h <br/> webpinfo -diag -summary input_file.webp <br/> webpinfo -bitstream_info input_file_1.webp input_file_2.webp <br/> webpinfo *.webp</p>
 <h2>AUTHORS</h2>
<p><b>webpinfo</b> is a part of libwebp and was written by the WebP team. <br/> The latest source tree is available at https://chromium.googlesource.com/webm/libwebp</p>
<p>This manual page was written by Hui Su &lt;huisu@google.com&gt;, for the Debian project (and may be used by others).</p>
 <h2>REPORTING BUGS</h2>
<p>Please report all bugs to the issue tracker: https://issues.webmproject.org <br/> Patches welcome! See this page to get started: https://www.webmproject.org/code/contribute/submitting-patches/</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-webpmux/">webpmux</a></b>(1) <br/> Please refer to https://developers.google.com/speed/webp/ for additional information.</p>
