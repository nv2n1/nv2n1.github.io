---
title: "Lintian::Changelog::Version(3)"
name: "lintian-changelog-version"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lintian-changelog-version/"
description: "Lintian::Changelog::Version – Parse a literal version string into its constituents"
---

<p>Lintian::Changelog::Version -- Parse a literal version string into its constituents</p> <h2>SYNOPSIS</h2>
<pre><code> use Lintian::Changelog::Version;
 my $version = Lintian::Changelog::Version-&gt;new;
 $version-&gt;assign('1.2.3-4', undef);</code></pre><h2>DESCRIPTION</h2>
<p>A class for parsing literal version strings</p> <h2>CLASS METHODS</h2>
<dl> 
<dt>new ()</dt> 
<dd>Creates a new Lintian::Changelog::Version object.</dd>
</dl> <h2>INSTANCE METHODS</h2>
<dl> 
<dt>assign (LITERAL, NATIVE)</dt> 
<dd>Assign the various members in the Lintian::Changelog::Version object using the LITERAL version string and the NATIVE boolean selector.</dd> 
<dt>literal</dt> 
 
<dt>epoch</dt> 
 
<dt>no_epoch</dt> 
 
<dt>upstream</dt> 
 
<dt>maintainer_revision</dt> 
 
<dt>debian_source</dt> 
 
<dt>debian_no_epoch</dt> 
 
<dt>source_nmu</dt> 
 
<dt>binary_nmu</dt> 
 
<dt>without_source_nmu</dt> 
 
<dt>debian_without_backport</dt> 
 
<dt>backport_release</dt> 
 
<dt>backport_revision</dt> 
 
<dt>without_backport</dt> 

</dl> <h2>AUTHOR</h2>
<p>Originally written by Felix Lechner &lt;felix.lechner@lease-up.com&gt; for Lintian.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lintian/">lintian</a></b>(1)</p>
