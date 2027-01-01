---
title: "Lintian::Processable::Installable::Changelog(3)"
name: "lintian-processable-installable-changelog"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lintian-processable-installable-changelog/"
description: "Lintian::Processable::Installable::Changelog – access to collected changelog data"
---

<p>Lintian::Processable::Installable::Changelog – access to collected changelog data</p> <h2>SYNOPSIS</h2>
<pre><code>    use Lintian::Processable;</code></pre><h2>DESCRIPTION</h2>
<p>Lintian::Processable::Installable::Changelog provides an interface to changelog data.</p> <h2>INSTANCE METHODS</h2>
<dl> 
<dt>changelog_item</dt> 
 
<dt>changelog</dt> 
<dd>For binary: <p>Returns the changelog of the binary package as a Parse::DebianChangelog object, or an empty object if the changelog doesn't exist. The changelog-file collection script must have been run to create the changelog file, which this method expects to find in <i>changelog</i>.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Originally written by Felix Lechner &lt;felix.lechner@lease-up.com&gt; for Lintian.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lintian/">lintian</a></b>(1)</p>
