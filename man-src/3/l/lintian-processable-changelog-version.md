---
title: "Lintian::Processable::Changelog::Version(3)"
name: "lintian-processable-changelog-version"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lintian-processable-changelog-version/"
description: "Lintian::Processable::Changelog::Version – Lintian interface to source package data collection"
---

<p>Lintian::Processable::Changelog::Version – Lintian interface to source package data collection</p> <h2>SYNOPSIS</h2>
<pre><code>    my ($name, $type, $dir) = ('foobar', 'source', '/path/to/lab-entry');
    my $collect = Lintian::Processable::Changelog::Version-&gt;new($name);
    if ($collect-&gt;native) {
        print "Package is native\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>Lintian::Processable::Changelog::Version provides an interface to package data for source packages. It implements data collection methods specific to source packages.</p>
<p>This module is in its infancy. Most of Lintian still reads all data from files in the laboratory whenever that data is needed and generates that data via collect scripts. The goal is to eventually access all data about source packages via this module so that the module can cache data where appropriate and possibly retire collect scripts in favor of caching that data in memory.</p> <h2>INSTANCE METHODS</h2>
<dl> 
<dt>changelog_version</dt> 
<dd>Returns a fully parsed Lintian::Changelog::Version for the source package's version string.</dd>
</dl> <h2>AUTHOR</h2>
<p>Originally written by Russ Allbery &lt;rra@debian.org&gt; for Lintian. Amended by Felix Lechner &lt;felix.lechner@lease-up.com&gt; for Lintian.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lintian/">lintian</a></b>(1)</p>
