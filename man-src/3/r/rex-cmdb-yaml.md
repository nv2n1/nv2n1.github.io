---
title: "Rex::CMDB::YAML(3)"
name: "rex-cmdb-yaml"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-cmdb-yaml/"
description: "Rex::CMDB::YAML – YAML-based CMDB provider for Rex"
---

<p>Rex::CMDB::YAML – YAML-based CMDB provider for Rex</p> <h2>DESCRIPTION</h2>
<p>This module collects and merges data from a set of YAML files to provide configuration management database for Rex.</p> <h2>SYNOPSIS</h2>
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
 };</code></pre><h2>CONFIGURATION AND ENVIRONMENT</h2> <h3>path</h3>
<p>The path used to look for CMDB files. It supports various use cases depending on the type of data passed to it.</p>
<ul> <li>Scalar  <pre> set cmdb =&gt; {
   type =&gt; 'YAML',
   path =&gt; 'path/to/cmdb',
 };
    </pre> <p>If a scalar is used, it tries to look up a few files under the given path:</p>  <pre> path/to/cmdb/{environment}/{hostname}.yml
 path/to/cmdb/{environment}/default.yml
 path/to/cmdb/{hostname}.yml
 path/to/cmdb/default.yml
    </pre> </li> <li>Array reference  <pre> set cmdb =&gt; {
   type =&gt; 'YAML',
   path =&gt; [ 'cmdb/{hostname}.yml', 'cmdb/default.yml', ],
 };
    </pre> <p>If an array reference is used, it tries to look up the mentioned files in the given order.</p> </li> <li>Code reference  <pre> set cmdb =&gt; {
   type =&gt; 'YAML',
   path =&gt; sub {
     my ( $provider, $item, $server ) = @_;
     my @files = ( &quot;$server.yml&quot;, &quot;$item.yml&quot; );
     return @files;
   },
 };
    </pre> <p>If a code reference is passed, it should return a list of files that would be looked up in the same order. The code reference gets the CMDB provider instance, the item, and the server as parameters.</p> </li>
</ul>
<p>When the 0.51 feature flag or later is used, the default value of the &quot;path&quot; option is:</p>

<pre> [qw(
   cmdb/{operatingsystem}/{hostname}.yml
   cmdb/{operatingsystem}/default.yml
   cmdb/{environment}/{hostname}.yml
   cmdb/{environment}/default.yml
   cmdb/{hostname}.yml
   cmdb/default.yml
 )]
</pre>
<p>The path specification supports macros enclosed within curly braces, which are dynamically expanded during runtime. By default, the valid macros are Rex::Hardware variables, &quot;{server}&quot; for the server name of the current connection, and &quot;{environment}&quot; for the current environment.</p>
<p>Please note that the default environment is, well, &quot;default&quot;.</p>
<p>You can define additional CMDB paths via the &quot;-O&quot; command line option by using a semicolon-separated list of &quot;cmdb_path=$path&quot; key-value pairs:</p>

<pre> rex -O 'cmdb_path=cmdb/{domain}.yml;cmdb_path=cmdb/{domain}/{hostname}.yml;' taskname
</pre>
<p>Those additional paths will be prepended to the current list of CMDB paths (so the last one specified will get on top, and thus checked first).</p> <h3>merge_behavior</h3>
<p>This CMDB provider looks up the specified files in order, and returns the requested data. If multiple files specify the same data for a given item, then the first instance of the data will be returned by default.</p>
<p>Rex uses Hash::Merge internally to merge the data found on different levels of the CMDB hierarchy. Any merge strategy supported by that module can be specified to override the default one. For example one of the built-in strategies:</p>

<pre> set cmdb =&gt; {
   type           =&gt; 'YAML',
   path           =&gt; 'cmdb',
   merge_behavior =&gt; 'LEFT_PRECEDENT',
 };
</pre>
<p>Or even custom ones:</p>

<pre> set cmdb =&gt; {
   type           =&gt; 'YAML',
   path           =&gt; 'cmdb',
   merge_behavior =&gt; {
     SCALAR =&gt; sub {},
     ARRAY  =&gt; sub {},
     HASH   =&gt; sub {},
 };
</pre>
<p>For the full list of options, please see the documentation of Hash::Merge.</p>
