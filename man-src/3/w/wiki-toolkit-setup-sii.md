---
title: "Wiki::Toolkit::Setup::SII(3)"
name: "wiki-toolkit-setup-sii"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wiki-toolkit-setup-sii/"
description: "Wiki::Toolkit::Setup::SII – Set up Search::InvertedIndex indexes for Wiki::Toolkit"
---

<p>Wiki::Toolkit::Setup::SII – Set up Search::InvertedIndex indexes for Wiki::Toolkit</p> <h2>SYNOPSIS</h2>
<pre><code>  use Wiki::Toolkit::Setup::SII;
  my $indexdb = Search::InvertedIndex::DB::Mysql-&gt;new(
                   -db_name    =&gt; $dbname,
                   -username   =&gt; $dbuser,
                   -password   =&gt; $dbpass,
           -hostname   =&gt; '',
                   -table_name =&gt; 'siindex',
                   -lock_mode  =&gt; 'EX' );
  Wiki::Toolkit::Setup::SII::setup( indexdb =&gt; $indexdb );</code></pre><h2>DESCRIPTION</h2>
<p>Set up Search::InvertedIndex indexes for use with Wiki::Toolkit. Has only one function, &quot;setup&quot;, which takes one mandatory argument, &quot;indexdb&quot;, the &quot;Search::InvertedIndex::DB::*&quot; object to use as the backend, and one optional argument, &quot;store&quot;, a &quot;Wiki::Toolkit::Store::* object&quot; corresponding to existing data that you wish to (re-)index.</p>
<p>Note that any pre-existing Wiki::Toolkit indexes stored in &quot;indexdb&quot; will be <i>cleared</i> by this function, so if you have existing data you probably want to use the &quot;store&quot; parameter to get it re-indexed.</p> <h2>AUTHOR</h2>
<p>Kake Pugh (kake@earth.li).</p> <h2>COPYRIGHT</h2>
<pre>     Copyright (C) 2002 Kake Pugh.  All Rights Reserved.
</pre>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Wiki::Toolkit, Wiki::Toolkit::Setup::MySQL, DBIx::FullTextSearch</p>
