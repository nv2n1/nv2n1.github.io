---
title: "dirt(1)"
name: "dirt"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dirt/"
description: "dirt – dput information retrieval tool"
---

<p>dirt – dput information retrieval tool</p> <h2>SYNOPSIS</h2>
<pre><code>dirt [-h] {hosts,blame,list,info} ...</code></pre><h2>DESCRIPTION</h2>
<p><b>dirt</b> is a data retrieval and change tool, being able to retrieve meta information about <b>dput</b>(1) configuration files and hooks.</p>
<p>This command is not completed yet. Interface and behavior changes are expected in future releases.</p> <h2>OPTIONS</h2> <h3>SUB COMMANDS</h3>
<p><b>hosts</b></p>
<p>print the lists of hosts that dput knows about</p>
<p><b>blame</b></p>
<p>get information on where dput is finding keys</p>
<p><b>list</b></p>
<p>list all the hooks registered to dput</p>
<p><b>info</b></p>
<p>get some help on a hook</p> <h2>EXIT STATUS</h2>
<p><b>0</b></p>
<p>Success</p>
<p><b>1</b></p>
<p>A runtime check returned an error</p>
<p><b>2</b></p>
<p>An internal error was detected, for example while loading configuration files</p>
<p><b>3</b></p>
<p>An upload error was detected, for example a permission or authentication problem while uploading files</p> <h2>BUGS</h2>
<p>Report bugs to http://bugs.debian.org/cgi-bin/pkgreport.cgi?pkg=dput-ng</p> <h2>EXAMPLES</h2> <pre>$ dirt list</pre>  <pre>$ dirt blame -p ftp-master</pre>  <pre>$ dirt info --hook source</pre> <h2>AUTHOR</h2>
<p>dput-ng was originally written by Arno Töll &lt;arno(a)debian.org&gt; and Paul Richard I by the Grace of God of the United Kingdom of Debian and Ubuntu and of his other realms and territories King Head of the Fluxbox Window Manager Defender of the Faith Tagliamonte &lt;paultag(a)debian.org&gt;.</p> <h2>BUGS</h2>
<p>This command is not completed yet. Interface and behavior changes are expected in future releases.</p> <h2>RESOURCES</h2>
<p><b>dput(5)</b>, <b>dput.cf(5)</b>, <b>dcut(1)</b></p> <h2>COPYING</h2>
<p>Copyright © 2012 dput-ng authors. Free use of this software is granted under the terms of the GNU General Public License (GPL) Version 2 or later.</p>
