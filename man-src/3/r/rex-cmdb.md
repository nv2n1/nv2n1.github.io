---
title: "Rex::CMDB(3)"
name: "rex-cmdb"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-cmdb/"
description: "Rex::CMDB – Function to access the CMDB (configuration management database)"
---

<p>Rex::CMDB – Function to access the CMDB (configuration management database)</p> <h2>DESCRIPTION</h2>
<p>This module exports a function to access a CMDB via a common interface. When the 0.51 feature flag or later is used, the CMDB is enabled by default with Rex::CMDB::YAML as the default provider.</p> <h2>SYNOPSIS</h2>
<pre><code> use Rex::CMDB;
 set cmdb =&gt; {
   type           =&gt; 'YAML',
   path           =&gt; [ 'cmdb/{hostname}.yml', 'cmdb/default.yml', ],
   merge_behavior =&gt; 'LEFT_PRECEDENT',
 };
 task 'prepare', 'server1', sub {
   my %all_information          = get cmdb;
   my $specific_item            = get cmdb('item');
   my $specific_item_for_server = get cmdb( 'item', 'server' );
 };</code></pre><h2>EXPORTED FUNCTIONS</h2> <h3>set cmdb</h3>
<pre> set cmdb =&gt; {
   type =&gt; 'YAML',
   %provider_options,
 };
</pre>
<p>Instantiate a specific &quot;type&quot; of CMDB provider with the given options. Returns the provider instance.</p>
<p>Please consult the documentation of the given provider for their supported options.</p> <h3>cmdb([$item, $server])</h3>
<p>Function to query a CMDB.</p>
<p>If called without arguments, it returns the full CMDB data structure for the current connection.</p>
<p>If only a defined $item is passed, it returns only the value for the given CMDB item, for the current connection.</p>
<p>If only a defined $server is passed, it returns the whole CMDB data structure for the given server.</p>
<p>If both $item and $server are defined, it returns the given CMDB item for the given server.</p>
<p>The value returned is a Rex::Value, so you may need to use the &quot;get cmdb(...)&quot; form if you'd like to assign the result to a Perl variable:</p>

<pre> task 'prepare', 'server1', sub {
   my %all_information          = get cmdb;
   my $specific_item            = get cmdb('item');
   my $specific_item_for_server = get cmdb( 'item', 'server' );
 };
</pre>
<p>If caching is enabled, this function caches the full data structure for the given server under the &quot;cmdb/$CMDB_PROVIDER/$server&quot; cache key after the first query.</p>
