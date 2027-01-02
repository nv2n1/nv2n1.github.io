---
title: "freeaptxdec(1)"
name: "freeaptxdec"
section: "1"
letter: "f"
url: "/docs/linux/man/1-freeaptxdec/"
description: "freeaptxdec – aptX decoder utility"
---

<p>freeaptxdec – aptX decoder utility</p> <h2>SYNOPSIS</h2>
<pre><code>freeaptxdec [options]</code></pre><h2>DESCRIPTION</h2>
<p>This utility decodes aptX or aptX HD audio stream from stdin to a raw 24 bit signed stereo on stdout</p>
<p>When input is damaged it tries to synchronize and recover</p>
<p>Non-zero return value indicates that input was damaged and some bytes from input aptX audio stream were dropped</p> <h2>OPTIONS</h2>
<p>The program follows the usual GNU command line syntax, with long options starting with two dashes (`-’). A summary of options is included below.</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display this help</dd> 
<dt><b>--hd</b></dt> 
<dd>Decode from aptX HD</dd>
</dl> <h2>BUGS</h2>
<p>The upstream BTS can be found at https://github.com/iamthehorker/libfreeaptx/issues/new.</p> <h2>SEE ALSO</h2>
<p><b>freeaptxenc</b>(1)</p> <h2>AUTHOR</h2>
<dl> 
<dt>Kentaro Hayashi &lt;kenhys@xdump.org&gt;</dt> 
<dd>Wrote this manpage for the Debian system.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 2021 Kentaro Hayashi</p>
<p>This manual page was written for the Debian system (and may be used by others).</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or (at your option) any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
