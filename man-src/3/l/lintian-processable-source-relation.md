---
title: "Lintian::Processable::Source::Relation(3)"
name: "lintian-processable-source-relation"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lintian-processable-source-relation/"
description: "Lintian::Processable::Source::Relation – Lintian interface to source package data collection"
---

<p>Lintian::Processable::Source::Relation – Lintian interface to source package data collection</p> <h2>SYNOPSIS</h2>
<pre><code>    my ($name, $type, $dir) = ('foobar', 'source', '/path/to/lab-entry');
    my $collect = Lintian::Processable::Source::Relation-&gt;new($name);
    if ($collect-&gt;native) {
        print encode_utf8("Package is native\n");
    }</code></pre><h2>DESCRIPTION</h2>
<p>Lintian::Processable::Source::Relation provides an interface to package data for source packages. It implements data collection methods specific to source packages.</p>
<p>This module is in its infancy. Most of Lintian still reads all data from files in the laboratory whenever that data is needed and generates that data via collect scripts. The goal is to eventually access all data about source packages via this module so that the module can cache data where appropriate and possibly retire collect scripts in favor of caching that data in memory.</p> <h2>INSTANCE METHODS</h2>
<dl> 
<dt>binary_relation (PACKAGE, FIELD)</dt> 
<dd>Returns a Lintian::Relation object for the specified FIELD in the binary package PACKAGE in the <i>debian/control</i> file. FIELD should be one of the possible relationship fields of a Debian package or one of the following special values:</dd>
</dl> <dl> 
<dt>All</dt> 
<dd>The concatenation of Pre-Depends, Depends, Recommends, and Suggests.</dd> 
<dt>Strong</dt> 
<dd>The concatenation of Pre-Depends and Depends.</dd> 
<dt>Weak</dt> 
<dd>The concatenation of Recommends and Suggests.</dd>
</dl> <p>If FIELD isn't present in the package, the returned Lintian::Relation object will be empty (present but satisfies nothing).</p>
<p>Any substvars in <i>debian/control</i> will be represented in the returned relation as packages named after the substvar.</p> <dl> 
<dt>saved_binary_relations</dt> 
 
<dt>relation (FIELD)</dt> 
<dd>Returns a Lintian::Relation object for the given build relationship field FIELD. In addition to the normal build relationship fields, the following special field names are supported:</dd>
</dl> <dl> 
<dt>Build-Depends-All</dt> 
<dd>The concatenation of Build-Depends, Build-Depends-Arch and Build-Depends-Indep.</dd> 
<dt>Build-Conflicts-All</dt> 
<dd>The concatenation of Build-Conflicts, Build-Conflicts-Arch and Build-Conflicts-Indep.</dd>
</dl> <p>If FIELD isn't present in the package, the returned Lintian::Relation object will be empty (present but satisfies nothing).</p> <dl> 
<dt>saved_relation</dt> 
 
<dt>relation_norestriction (FIELD)</dt> 
<dd>The same as &quot;relation (FIELD)&quot;, but ignores architecture restrictions and build profile restrictions in the FIELD field.</dd> 
<dt>saved_relations_norestriction</dt> 

</dl> <h2>AUTHOR</h2>
<p>Originally written by Russ Allbery &lt;rra@debian.org&gt; for Lintian. Amended by Felix Lechner &lt;felix.lechner@lease-up.com&gt; for Lintian.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lintian/">lintian</a></b>(1)</p>
