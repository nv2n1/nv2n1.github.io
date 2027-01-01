---
title: "Lintian::Processable::Installable::Class(3)"
name: "lintian-processable-installable-class"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lintian-processable-installable-class/"
description: "Lintian::Processable::Installable::Class – Lintian interface to binary package data collection"
---

<p>Lintian::Processable::Installable::Class – Lintian interface to binary package data collection</p> <h2>SYNOPSIS</h2>
<pre><code>    my ($name, $type, $dir) = ('foobar', 'binary', '/path/to/lab-entry');
    my $collect = Lintian::Processable::Installable::Class-&gt;new($name);</code></pre><h2>DESCRIPTION</h2>
<p>Lintian::Processable::Installable::Class provides an interface to package data for binary packages.</p> <h2>INSTANCE METHODS</h2>
<dl> 
<dt>is_debug_package</dt> 
<dd>The package probably contains only debug symbols.</dd> 
<dt>is_auto_generated</dt> 
<dd>The package was probably generated automatically.</dd> 
<dt>is_transitional</dt> 
<dd>The package is probably transitional, i.e. it probably depends <br/> on stuff will eventually disappear.</dd> 
<dt>is_meta_package</dt> 
<dd>This package is probably some kind of meta or task package. A meta package is usually empty and just depend on stuff. It also returns a true value for &quot;tasks&quot; (i.e. tasksel &quot;tasks&quot;).</dd>
</dl> <h2>AUTHOR</h2>
<p>Originally written by Frank Lichtenheld &lt;djpig@debian.org&gt; for Lintian. Amended by Felix Lechner &lt;felix.lechner@lease-up.com&gt; for Lintian.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lintian/">lintian</a></b>(1)</p>
