---
title: "Lintian::Processable::Installable(3)"
name: "lintian-processable-installable"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lintian-processable-installable/"
description: "Lintian::Processable::Installable – An installation package Lintian can process"
---

<p>Lintian::Processable::Installable -- An installation package Lintian can process</p> <h2>SYNOPSIS</h2>
<pre><code> use Lintian::Processable::Installable;
 my $processable = Lintian::Processable::Installable-&gt;new;
 $processable-&gt;init_from_file('path');</code></pre><h2>DESCRIPTION</h2>
<p>This class represents a 'deb' or 'udeb' file that Lintian can process. Objects of this kind are often part of a Lintian::Group, which represents all the files in a changes or buildinfo file.</p> <h2>INSTANCE METHODS</h2>
<dl> 
<dt>init_from_file (PATH)</dt> 
<dd>Initializes a new object from PATH.</dd>
</dl> <h2>AUTHOR</h2>
<p>Originally written by Felix Lechner &lt;felix.lechner@lease-up.com&gt; for Lintian.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lintian/">lintian</a></b>(1)</p>
<p>Lintian::Processable</p>
