---
title: "Menlo::Index::MetaDB(3)"
name: "menlo-index-metadb"
section: "3"
letter: "m"
url: "/docs/linux/man/3-menlo-index-metadb/"
description: "Menlo::Index::MetaDB – Search index via CPAN MetaDB"
---

<p>Menlo::Index::MetaDB – Search index via CPAN MetaDB</p> <h2>SYNOPSIS</h2>
<pre><code>  use CPAN::Common::Index::MetaDB;
  $index = CPAN::Common::Index::MetaDB-&gt;new;
  $index-&gt;search_packages({ package =&gt; "Moose" });
  $index-&gt;search_packages({ package =&gt; "Moose", version_range =&gt; "&gt;= 2.0" });</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a CPAN::Common::Index that searches for packages against the same CPAN MetaDB API used by cpanminus.</p>
<p>There is no support for advanced package queries or searching authors. It just takes a package name and returns the corresponding version and distribution.</p>
