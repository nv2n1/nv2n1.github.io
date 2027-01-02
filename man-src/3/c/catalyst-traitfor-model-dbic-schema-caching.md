---
title: "Catalyst::TraitFor::Model::DBIC::Schema::Caching(3)"
name: "catalyst-traitfor-model-dbic-schema-caching"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-traitfor-model-dbic-schema-caching/"
description: "Catalyst::TraitFor::Model::DBIC::Schema::Caching – Query caching support for Catalyst::Model::DBIC::Schema"
---

<p>Catalyst::TraitFor::Model::DBIC::Schema::Caching – Query caching support for Catalyst::Model::DBIC::Schema</p> <h2>SYNOPSIS</h2>
<pre><code>    __PACKAGE__-&gt;config({
        traits =&gt; ['Caching'],
        connect_info =&gt; 
            ['dbi:mysql:db', 'user', 'pass'],
    });
    $c-&gt;model('DB::Table')-&gt;search({ foo =&gt; 'bar' }, { cache_for =&gt; 18000 });</code></pre><h2>DESCRIPTION</h2>
<p>Enable caching support using DBIx::Class::Cursor::Cached and Catalyst::Plugin::Cache.</p>
<p>In order for this to work, Catalyst::Plugin::Cache must be configured and loaded. A possible configuration would look like this:</p>

<pre>  &lt;Plugin::Cache&gt;
    &lt;backend&gt;       
      class Cache::FastMmap
      unlink_on_exit 1
      share_file /tmp/myapp_share
    &lt;/backend&gt;
  &lt;/Plugin::Cache&gt;
</pre>
<p>Then in your queries, set the &quot;cache_for&quot; ResultSet attribute to the number of seconds you want the query results to be cached for, eg.:</p>

<pre>  $c-&gt;model('DB::Table')-&gt;search({ foo =&gt; 'bar' }, { cache_for =&gt; 18000 });
</pre> <h2>CONFIG PARAMETERS</h2> <h3>caching</h3>
<p>Turn caching on or off, you can use:</p>

<pre>    $c-&gt;model('DB')-&gt;caching(0);
</pre> <h2>SEE ALSO</h2>
<p>Catalyst::Model::DBIC::Schema, DBIx::Class, Catalyst::Plugin::Cache, Cache::FastMmap, DBIx::Class::Cursor::Cached</p> <h2>AUTHOR</h2>
<p>See &quot;AUTHOR&quot; in Catalyst::Model::DBIC::Schema and &quot;CONTRIBUTORS&quot; in Catalyst::Model::DBIC::Schema.</p> <h2>COPYRIGHT</h2>
<p>See &quot;COPYRIGHT&quot; in Catalyst::Model::DBIC::Schema.</p> <h2>LICENSE</h2>
<p>This program is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
