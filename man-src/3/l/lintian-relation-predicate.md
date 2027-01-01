---
title: "Lintian::Relation::Predicate(3)"
name: "lintian-relation-predicate"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lintian-relation-predicate/"
description: "Lintian::Relation::Predicate – Lintian type for relationship predicates"
---

<p>Lintian::Relation::Predicate – Lintian type for relationship predicates</p> <h2>SYNOPSIS</h2>
<pre><code>    use Lintian::Relation::Predicate;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides functions for parsing and evaluating package relationships such as Depends and Recommends for binary packages and Build-Depends for source packages. It parses a relationship into an internal format and can then answer questions such as &quot;does this dependency require that a given package be installed&quot; or &quot;is this relationship a superset of another relationship.&quot;</p> <h2>INSTANCE METHODS</h2>
<dl> 
<dt>literal</dt> 
 
<dt>&quot;parsable&quot;</dt> 
 
<dt>name</dt> 
 
<dt>multiarch_qualifier</dt> 
 
<dt>version_operator</dt> 
 
<dt>reference_version</dt> 
 
<dt>build_architecture</dt> 
 
<dt>build_profile</dt> 
 
<dt>parse</dt> 
 
<dt>satisfies</dt> 
 
<dt>satisfies_inverse</dt> 
 
<dt>to_string</dt> 

</dl> <h2>AUTHOR</h2>
<p>Originally written by Russ Allbery &lt;rra@debian.org&gt; for Lintian.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lintian/">lintian</a></b>(1)</p>
