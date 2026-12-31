---

title: "shtool-fixperm(1)"
name: "shtool-fixperm"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shtool-fixperm/"
description: "shtool-fixperm – GNU shtool file permission fixing command"
---

<p>shtool-fixperm – GNU shtool file permission fixing command</p> <h2>SYNOPSIS</h2>
<pre><code>shtool fixperm [-v|--verbose] [-t|--trace] path [path ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>shtool fixperm</b> fixes file permissions inside a source tree under <i>path</i> by cleaning up the permission bits. It determines the cleaned up permission from the already set bits. It is intended to be run before a tarball is rolled (usually with <b>shtool tarball</b>) out of a source tree. The trick is that this is more convenient than having to set the permissions manually or by using a large file list.</p> <h2>OPTIONS</h2>
<p>The following command line options are available.</p>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Display some processing information.</dd> 
<dt><b>-t</b>, <b>--trace</b></dt> 
<dd>Enable the output of the essential shell commands which are executed.</dd>
</dl> <h2>EXAMPLE</h2>
<pre> #   Makefile.in
 dist:
     shtool fixperm -v *
     ...
</pre> <h2>HISTORY</h2>
<p>The <b>GNU shtool</b> <b>fixperm</b> command was originally written by Ralf S. Engelschall &lt;rse@engelschall.com&gt; in 1996 for <i>OSSP eperl</i>. It was later taken over into <b>GNU shtool</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-shtool/">shtool</a></b>(1), <b><a href="/docs/linux/man/1-chmod/">chmod</a></b>(1).</p>
