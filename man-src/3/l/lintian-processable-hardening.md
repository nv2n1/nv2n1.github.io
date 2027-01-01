---
title: "Lintian::Processable::Hardening(3)"
name: "lintian-processable-hardening"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lintian-processable-hardening/"
description: "Lintian::Processable::Hardening – access to collected hardening data"
---

<p>Lintian::Processable::Hardening – access to collected hardening data</p> <h2>SYNOPSIS</h2>
<pre><code>    use Lintian::Processable;</code></pre><h2>DESCRIPTION</h2>
<p>Lintian::Processable::Hardening provides an interface to collected hardening data.</p> <h2>INSTANCE METHODS</h2>
<dl> 
<dt>hardening_info</dt> 
<dd>Returns a hashref mapping a FILE to its hardening issues. <p>NB: This is generally only useful for checks/binaries to emit the hardening-no-* tags.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Originally written by Felix Lechner &lt;felix.lechner@lease-up.com&gt; for Lintian.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lintian/">lintian</a></b>(1)</p>
