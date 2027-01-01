---
title: "Lintian::Processable::NotJustDocs(3)"
name: "lintian-processable-notjustdocs"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lintian-processable-notjustdocs/"
description: "Lintian::Processable::NotJustDocs – Lintian interface to installable package data collection"
---

<p>Lintian::Processable::NotJustDocs – Lintian interface to installable package data collection</p> <h2>SYNOPSIS</h2>
<pre><code>    my $processable = Lintian::Processable::Installable-&gt;new;
    my $is_empty = $processable-&gt;not_just_docs;</code></pre><h2>DESCRIPTION</h2>
<p>Lintian::Processable::NotJustDocs provides an interface to package data for installation packages.</p> <h2>INSTANCE METHODS</h2>
<dl> 
<dt>not_just_docs</dt> 
<dd>Returns a truth value if the package appears to be empty.</dd>
</dl> <h2>AUTHOR</h2>
<p>Originally written by Felix Lechner &lt;felix.lechner@lease-up.com&gt; for Lintian.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lintian/">lintian</a></b>(1)</p>
