---
title: "Lintian::Processable::Source::Format(3)"
name: "lintian-processable-source-format"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lintian-processable-source-format/"
description: "Lintian::Processable::Source::Format – Lintian interface to source format"
---

<p>Lintian::Processable::Source::Format – Lintian interface to source format</p> <h2>SYNOPSIS</h2>
<pre><code>    my $collect = Lintian::Processable::Source::Format-&gt;new;</code></pre><h2>DESCRIPTION</h2>
<p>Lintian::Processable::Source::Format provides an interface to source format information.</p> <h2>INSTANCE METHODS</h2>
<dl> 
<dt>source_format</dt> 
 
<dt>native</dt> 
<dd>Returns true if the source package is native and false otherwise. This is generally determined from the source format, though in the 1.0 case the nativeness is determined by looking for the diff.gz (using the name of the source package and its version). <p>If the source format is 1.0 and the version number is absent, this will return false (as native packages are a lot rarer than non-native ones).</p> <p>Note if the source format is missing, it is assumed to be a 1.0 package.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Originally written by Russ Allbery &lt;rra@debian.org&gt; for Lintian. Amended by Felix Lechner &lt;felix.lechner@lease-up.com&gt; for Lintian.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lintian/">lintian</a></b>(1), <b>Lintian::Relation</b>(3)</p>
