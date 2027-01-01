---
title: "Lintian::Relation::Version(3)"
name: "lintian-relation-version"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lintian-relation-version/"
description: "Lintian::Relation::Version – Comparison operators on Debian versions"
---

<p>Lintian::Relation::Version – Comparison operators on Debian versions</p> <h2>SYNOPSIS</h2>
<pre><code>    print encode_utf8("yes\n") if versions_equal('1.0', '1.00');
    print encode_utf8("yes\n") if versions_gte('1.1', '1.0');
    print encode_utf8("no\n") if versions_lte('1.1', '1.0');
    print encode_utf8("yes\n") if versions_gt('1.1', '1.0');
    print encode_utf8("no\n") if versions_lt('1.1', '1.1');
    print encode_utf8("yes\n") if versions_compare('1.1', '&lt;=', '1.1');</code></pre><h2>DESCRIPTION</h2>
<p>This module provides five functions for comparing version numbers. The underlying implementation uses &quot;libapt-pkg-perl&quot; to ensure that the results match what dpkg will expect.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>versions_equal(A, B)</dt> 
<dd>Returns true if A is equal to B (&quot;=&quot;) and false otherwise.</dd> 
<dt>versions_lte(A, B)</dt> 
<dd>Returns true if A is less than or equal (&quot;&lt;=&quot;) to B and false otherwise.</dd> 
<dt>versions_gte(A, B)</dt> 
<dd>Returns true if A is greater than or equal (&quot;&gt;=&quot;) to B and false otherwise.</dd> 
<dt>versions_lt(A, B)</dt> 
<dd>Returns true if A is less than (&quot;&lt;&lt;&quot;) B and false otherwise.</dd> 
<dt>versions_gt(A, B)</dt> 
<dd>Returns true if A is greater than (&quot;&gt;&gt;&quot;) B and false otherwise.</dd> 
<dt>versions_compare(A, OP, B)</dt> 
<dd>Returns true if A OP B, where OP is one of &quot;=&quot;, &quot;&lt;=&quot;, &quot;&gt;=&quot;, &quot;&lt;&lt;&quot;, or &quot;&gt;&gt;&quot;, and false otherwise.</dd> 
<dt>versions_comparator (A, B)</dt> 
<dd>Returns -1, 0 or 1 if the version A is (respectively) less than, equal to or greater than B. This is useful for (e.g.) sorting a list of versions:  <pre> foreach my $version (sort versions_comparator @versions) {
    ...
 }
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Originally written by Russ Allbery &lt;rra@debian.org&gt; for Lintian and adapted to use libapt-pkg-perl by Adam D. Barratt &lt;adam@adam-barratt-org.uk&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lintian/">lintian</a></b>(1)</p>
