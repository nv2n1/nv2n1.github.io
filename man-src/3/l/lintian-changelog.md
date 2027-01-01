---
title: "Lintian::Changelog(3)"
name: "lintian-changelog"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lintian-changelog/"
description: "Lintian::Changelog – Parse a literal version string into its constituents"
---

<p>Lintian::Changelog -- Parse a literal version string into its constituents</p> <h2>SYNOPSIS</h2>
<pre><code> use Lintian::Changelog;
 my $version = Lintian::Changelog-&gt;new;
 $version-&gt;set('1.2.3-4', undef);</code></pre><h2>DESCRIPTION</h2>
<p>A class for parsing literal version strings</p> <h2>CLASS METHODS</h2>
<dl> 
<dt>new ()</dt> 
<dd>Creates a new Lintian::Changelog object.</dd> 
<dt>find_closes</dt> 
<dd>Takes one string as argument and finds &quot;Closes: #123456, #654321&quot; statements as supported by the Debian Archive software in it. Returns all closed bug numbers in an array reference.</dd>
</dl> <h2>INSTANCE METHODS</h2>
<dl> 
<dt>parse (STRING)</dt> 
<dd>Parses STRING as the content of a debian/changelog file.</dd> 
<dt>errors</dt> 
 
<dt>entries</dt> 

</dl> <h2>AUTHOR</h2>
<p>Originally written by Felix Lechner &lt;felix.lechner@lease-up.com&gt; for Lintian.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lintian/">lintian</a></b>(1)</p>
