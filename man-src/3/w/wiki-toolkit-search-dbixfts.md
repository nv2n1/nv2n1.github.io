---
title: "Wiki::Toolkit::Search::DBIxFTS(3)"
name: "wiki-toolkit-search-dbixfts"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wiki-toolkit-search-dbixfts/"
description: "Wiki::Toolkit::Search::DBIxFTS – DBIx::FullTextSearch search plugin for Wiki::Toolkit."
---

<p>Wiki::Toolkit::Search::DBIxFTS – DBIx::FullTextSearch search plugin for Wiki::Toolkit.</p> <h2>REQUIRES</h2>
<p>DBIx::FullTextSearch</p> <h2>SYNOPSIS</h2>
<pre><code>  my $store = Wiki::Toolkit::Store::MySQL-&gt;new(
                                    dbname =&gt; "wiki", dbpass=&gt;"wiki" );
  my $search = Wiki::Toolkit::Search::DBIxFTS-&gt;new( dbh =&gt; $store-&gt;dbh );
  my %wombat_nodes = $search-&gt;search_nodes("wombat");</code></pre><p>Provides search-related methods for Wiki::Toolkit.</p><p>See also Wiki::Toolkit::Search::Base, for methods not documented here.</p><h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd> <pre>  my $search = Wiki::Toolkit::Search::DBIxFTS-&gt;new( dbh =&gt; $dbh );
    </pre> <p>You must supply a handle to a database that has the DBIx::FullTextSearch indexes already set up. (Currently though there's no checking that what you supply is even a database handle at all, let alone one that is compatible with DBIx::FullTextSearch.)</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Wiki::Toolkit, Wiki::Toolkit::Search::Base.</p>
