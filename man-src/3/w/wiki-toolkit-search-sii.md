---
title: "Wiki::Toolkit::Search::SII(3)"
name: "wiki-toolkit-search-sii"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wiki-toolkit-search-sii/"
description: "Wiki::Toolkit::Search::SII – Search::InvertedIndex plugin for Wiki::Toolkit."
---

<p>Wiki::Toolkit::Search::SII – Search::InvertedIndex plugin for Wiki::Toolkit.</p> <h2>SYNOPSIS</h2>
<pre><code>  my $indexdb = Search::InvertedIndex::DB::Mysql-&gt;new( ... );
  my $search = Wiki::Toolkit::Search::SII-&gt;new( indexdb =&gt; $indexdb );
  my %wombat_nodes = $search-&gt;search_nodes("wombat");</code></pre><p>Provides search-related methods for Wiki::Toolkit.</p><p>See also Wiki::Toolkit::Search::Base, for methods not documented here.</p><h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd> <pre>  # EITHER
  my $indexdb = Search::InvertedIndex::DB::Mysql-&gt;new(
                   -db_name    =&gt; $dbname,
                   -username   =&gt; $dbuser,
                   -password   =&gt; $dbpass,
           -hostname   =&gt; '',
                   -table_name =&gt; 'siindex',
                   -lock_mode  =&gt; 'EX' );
  # OR
  my $indexdb = Search::InvertedIndex::DB::DB_File_SplitHash-&gt;new(
                   -map_name  =&gt; &quot;/home/wiki/indexes.db&quot;,
                   -lock_mode =&gt; &quot;EX&quot; );
  # THEN
  my $search = Wiki::Toolkit::Search::SII-&gt;new( indexdb =&gt; $indexdb );
    </pre> <p>Takes only one parameter, which is mandatory. &quot;indexdb&quot; must be a &quot;Search::InvertedIndex::DB::*&quot; object.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Wiki::Toolkit, Wiki::Toolkit::Search::Base.</p>
