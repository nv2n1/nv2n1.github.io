---
title: "Lintian::Processable::Diffstat(3)"
name: "lintian-processable-diffstat"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lintian-processable-diffstat/"
description: "Lintian::Processable::Diffstat – access to collected diffstat data"
---

<p>Lintian::Processable::Diffstat – access to collected diffstat data</p> <h2>SYNOPSIS</h2>
<pre><code>    use Lintian::Processable;</code></pre><h2>DESCRIPTION</h2>
<p>Lintian::Processable::Diffstat provides an interface to diffstat data.</p> <h2>INSTANCE METHODS</h2>
<dl> 
<dt>diffstat</dt> 
<dd>Returns the path to diffstat output run on the Debian packaging diff (a.k.a. the &quot;diff.gz&quot;) for 1.0 non-native packages. For source packages without a &quot;diff.gz&quot; component, this returns the path to an empty file (this may be a device like /dev/null).</dd>
</dl> <h2>AUTHOR</h2>
<p>Originally written by Felix Lechner &lt;felix.lechner@lease-up.com&gt; for Lintian.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lintian/">lintian</a></b>(1)</p>
