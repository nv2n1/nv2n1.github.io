---
title: "cdist-new-type(1)"
name: "cdist-new-type"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cdist-new-type/"
description: "cdist-new-type – Create new type skeleton"
---

<p>cdist-new-type – Create new type skeleton</p> <h2>SYNOPSIS</h2>
<pre><code>cdist-new-type TYPE-NAME AUTHOR-NAME AUTHOR-EMAIL [TYPE-BASE-PATH]</code></pre><h2>DESCRIPTION</h2>
<p>cdist-new-type is a helper script that creates new type skeleton. It is then up to the type author to finish the type.</p>
<p>It creates skeletons for the following files:</p> <ul> <li>man.rst</li> <li>manifest</li> <li>gencode-remote.</li>
</ul><p>Upon creation it prints the path to the newly created type directory.</p> <h2>ARGUMENTS</h2> <dl> 
<dt><b>TYPE-NAME</b></dt> 
<dd>Name of the new type.</dd> 
<dt><b>AUTHOR-NAME</b></dt> 
<dd>Type author's full name.</dd> 
<dt><b>AUTHOR-NAME</b></dt> 
<dd>Type author's email.</dd> 
<dt><b>TYPE-BASE-PATH</b></dt> 
<dd>Path to the base directory of the type. If not set it defaults to '$PWD/type'.</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Create new type __foo in ~/.cdist directory.
$ cd ~/.cdist
$ cdist-new-type '__foo' 'Foo Bar' 'foo.bar at foobar.org'
/home/foo/.cdist/type/__foo
</pre>
<h2>SEE ALSO</h2>
<p><b>cdist</b>(1)</p> <h2>AUTHORS</h2>
<pre>Steven Armstrong &lt;&lt;steven-cdist--@--armstrong.cc&gt;&gt;
Darko Poljak &lt;&lt;darko.poljak--@--ungleich.ch&gt;&gt;</pre>
 <h2>COPYING</h2>
<p>Copyright (C) 2019 Steven Armstrong, Darko Poljak. Free use of this software is granted under the terms of the GNU General Public License v3 or later (GPLv3+).</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
