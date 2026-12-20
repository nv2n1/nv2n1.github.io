---
title: "base64(1)"
name: "base64"
section: "1"
letter: "b"
url: "/docs/linux/man/1-base64/"
description: "base64 – base64 encode/decode data and print to standard output"
---

<p>base64 – base64 encode/decode data and print to standard output</p> <h2>SYNOPSIS</h2>
<pre><code>base64 [OPTION]... [FILE]</code></pre><h2>DESCRIPTION</h2>
<p>Base64 encode or decode FILE, or standard input, to standard output.</p>
<p>With no FILE, or when FILE is -, read standard input.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>-d, --decode</b></dt> 
<dd>decode data</dd> 
<dt><b>-i, --ignore-garbage</b></dt> 
<dd>when decoding, ignore non-alphabet characters</dd> 
<dt><b>-w, --wrap=COLS</b></dt> 
<dd>wrap encoded lines after COLS character (default 76). Use 0 to disable line wrapping</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p>The data are encoded as described for the base64 alphabet in RFC 4648. When decoding, the input may contain newlines in addition to the bytes of the formal base64 alphabet. Use <b>--ignore-garbage</b> to attempt to recover from any other non-alphabet bytes in the encoded stream.</p> <h2>AUTHOR</h2>
<p>Written by Simon Josefsson.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-basenc/">basenc</a></b>(1)</p>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/base64&gt; <br/> or available locally via: info '(coreutils) base64 invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
