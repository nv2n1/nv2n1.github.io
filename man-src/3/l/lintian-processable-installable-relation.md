---
title: "Lintian::Processable::Installable::Relation(3)"
name: "lintian-processable-installable-relation"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lintian-processable-installable-relation/"
description: "Lintian::Processable::Installable::Relation – Lintian interface to binary package data collection"
---

<p>Lintian::Processable::Installable::Relation – Lintian interface to binary package data collection</p> <h2>SYNOPSIS</h2>
<pre><code>    my ($name, $type, $dir) = ('foobar', 'binary', '/path/to/lab-entry');
    my $collect = Lintian::Processable::Installable::Relation-&gt;new($name);</code></pre><h2>DESCRIPTION</h2>
<p>Lintian::Processable::Installable::Relation provides an interface to package data for binary packages. It implements data collection methods specific to binary packages.</p>
<p>This module is in its infancy. Most of Lintian still reads all data from files in the laboratory whenever that data is needed and generates that data via collect scripts. The goal is to eventually access all data about binary packages via this module so that the module can cache data where appropriate and possibly retire collect scripts in favor of caching that data in memory.</p>
<p>Native heuristics are only available in source packages.</p> <h2>INSTANCE METHODS</h2>
<dl> 
<dt>relation (FIELD)</dt> 
<dd>Returns a Lintian::Relation object for the specified FIELD, which should be one of the possible relationship fields of a Debian package or one of the following special values:</dd>
</dl> <dl> 
<dt>All</dt> 
<dd>The concatenation of Pre-Depends, Depends, Recommends, and Suggests.</dd> 
<dt>Strong</dt> 
<dd>The concatenation of Pre-Depends and Depends.</dd> 
<dt>Weak</dt> 
<dd>The concatenation of Recommends and Suggests.</dd>
</dl> <p>If FIELD isn't present in the package, the returned Lintian::Relation object will be empty (always present and satisfies nothing).</p> <dl> 
<dt>saved_relations</dt> 

</dl> <h2>AUTHOR</h2>
<p>Originally written by Frank Lichtenheld &lt;djpig@debian.org&gt; for Lintian. Amended by Felix Lechner &lt;felix.lechner@lease-up.com&gt; for Lintian.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lintian/">lintian</a></b>(1)</p>
