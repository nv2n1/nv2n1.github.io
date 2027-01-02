---
title: "freeaptxenc(1)"
name: "freeaptxenc"
section: "1"
letter: "f"
url: "/docs/linux/man/1-freeaptxenc/"
description: "freeaptxenc – aptX encoder utility"
---

<p>freeaptxenc – aptX encoder utility</p> <h2>SYNOPSIS</h2>
<p>libfreeaptx -e this [--example=that] [{-e | --example} this] [{-e | --example} {this | that}]</p><p>libfreeaptx [{-h | *--help} | {-v | --version**}]</p><h2>DESCRIPTION</h2>
<p>This utility encodes a raw 24 bit signed stereo samples from stdin to aptX or aptX HD on stdout</p> <h2>OPTIONS</h2>
<p>The program follows the usual GNU command line syntax, with long options starting with two dashes (`-’). A summary of options is included below.</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display this help</dd> 
<dt><b>--hd</b></dt> 
<dd>Decode from aptX HD</dd>
</dl> <h2>BUGS</h2>
<p>The upstream BTS can be found at https://github.com/iamthehorker/libfreeaptx/issues/new.</p> <h2>SEE ALSO</h2>
<p><b>freeaptxdec</b>(1)</p> <h2>AUTHOR</h2>
<dl> 
<dt>Kentaro Hayashi &lt;kenhys@xdump.org&gt;</dt> 
<dd>Wrote this manpage for the Debian system.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 2021 Kentaro Hayashi</p>
<p>This manual page was written for the Debian system (and may be used by others).</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or (at your option) any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
