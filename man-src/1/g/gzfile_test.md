---
title: "gzFile_test(1)"
name: "gzfile_test"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gzfile_test/"
description: "gzFile_test – IBM Hardware Accelerator Tool."
---

<p>gzFile_test – IBM Hardware Accelerator Tool.</p> <h2>SYNOPSIS</h2>
<pre><code>gzFile_test [OPTION]... [IN_FILE] [OUT_FILE]...</code></pre><h2>DESCRIPTION</h2> <h3>Special options for testing and debugging:</h3>
<p><b>-v</b>, <b>--verbose</b></p>
<p><b>-A</b>, <b>--accelerator-type</b>=<i>GENWQE</i>|CAPI CAPI is only available for IBM System p</p>
<p><b>-B</b>, <b>--card=</b>&lt;card_no&gt; <b>-1</b> is for automatic card selection</p>
<p><b>-O</b>, <b>--offset=</b>&lt;offset&gt; Cut out data at this byte offset.</p>
<dl> 
<dt><b>-s</b>, <b>--size=</b>&lt;size&gt;</dt> 
<dd>Cut &lt;size&gt; bytes out.</dd> 
<dt><b>-i</b>, <b>--i_bufsize</b></dt> 
<dd>input buffer size (32 KiB)</dd> 
<dt><b>-o</b>, <b>--o_bufsize</b></dt> 
<dd>output buffer size (8 KiB)</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs via https://github.com/ibm-genwqe/genwqe-user.</p>
