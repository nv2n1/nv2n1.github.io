---
title: "zerofill(1)"
name: "zerofill"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zerofill/"
description: "zerofill – clear unused disk space and blank devices."
---

<p>zerofill – clear unused disk space and blank devices.</p> <h2>SYNOPSIS</h2>
<pre><code>zerofill [options] [devices] ...</code></pre><h2>DESCRIPTION</h2>
<p>This command is a relative of nullfile. Like nullfile, it can be used to write all unused disk space with '0', thereby making file systems that are stored on virtual machines easier to pack. In addition, zerofill can fill unused disk space with random data before zeroing, which can be useful to remove forensic trace of deleted files. Finally, zerofile can be told to operate on and zero (erase) complete disk devices.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--random=</b><i>count</i></dt> 
<dd>Number of passes to use writing random data before wiping data.</dd> 
<dt><b>--help</b></dt> 
<dd>Outputs help screen for the user.</dd>
</dl> <h2>AUTHOR</h2>
<p><b>zerofill</b> was written by David Sugar &lt;dyfet@gnutelephony.org&gt;.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to bug-commoncpp@gnu.org or bugs@gnutelephony.org.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2010-2014 David Sugar, Tycho Softworks. <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
