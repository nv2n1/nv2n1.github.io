---
title: "Wiki::Toolkit::Extending(3)"
name: "wiki-toolkit-extending"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wiki-toolkit-extending/"
description: "Extending.pod – How to extend Wiki::Toolkit with your own plugins."
---

<p>Extending.pod – How to extend Wiki::Toolkit with your own plugins.</p> <h2>LIMITATIONS</h2>
<p>The extension mechanism is currently only defined for database-backed setups, but since nobody has written any other kind of backend I think we're fine for now.</p> <h2>THE SIMPLEST WAY</h2>
<p>You can extend Wiki::Toolkit in a fairly simplified way without the use of plugins, by supplying a hash of metadata when you write a node. For example:</p>

<pre>  $wiki-&gt;write_node( $node, $content, $checksum,
                     { postcode =&gt; $postcode }   );
</pre>
<p>and on node retrieval you'll get it back again:</p>

<pre>  my %node = $wiki-&gt;retrieve_node( $node );
  my $postcode = $node{metadata}{postcode}[0];
</pre>
<p>You can supply more than one value for each type of metadata:</p>

<pre>  $wiki-&gt;write_node( $node, $content, $checksum,
      { postcode =&gt; &quot;W6 9PL&quot;,
        category =&gt; [ &quot;Thai Food&quot;, &quot;Restaurant&quot;, &quot;Hammersmith&quot; ] } );
</pre>
<p>And get back a list of nodes which have a given value for a given metadata type:</p>

<pre>  my @nodes = $wiki-&gt;list_nodes_by_metadata(
      metadata_type  =&gt; &quot;category&quot;,
      metadata_value =&gt; &quot;Hammersmith&quot; );
</pre>
<p>For anything more complicated you will need to write a plugin.</p> <h2>PLUGIN BASE CLASS</h2>
<p>Plugins should inherit from &quot;Wiki::Toolkit::Plugin&quot;. This base class provides the following methods to give access to a &quot;Wiki::Toolkit&quot; object's backends:</p>
<ul> <li>&quot;datastore&quot; - returns the store object</li> <li>&quot;indexer&quot; - returns the search object</li> <li>&quot;formatter&quot; - returns the formatter object</li>
</ul>
<p>If you want these methods to return anything useful then call</p>

<pre>  $wiki-&gt;register_plugin( plugin =&gt; $plugin);
</pre>
<p>before calling say</p>

<pre>  my %node_data = $plugin-&gt;datastore-&gt;retrieve_node( &quot;Foo&quot; );
</pre> <h2>CALLING API</h2>
<pre>  my $plugin = Wiki::Toolkit::Plugin::Foo-&gt;new( ...any required args... );
  $wiki-&gt;register_plugin( plugin =&gt; $plugin );
  $wiki-&gt;write_node( &quot;Test Node&quot; ,&quot;Test&quot;, $checksum,
                     { foo_data =&gt; { a =&gt; &quot;apple&quot;,
                                     b =&gt; &quot;banana&quot; }
                     } );
  my $bee = $plugin-&gt;get_word( node =&gt; &quot;Test Node&quot;, letter =&gt; &quot;b&quot; );
</pre>
<p>or</p>

<pre>  my $plugin = OpenGuides::London::Underground-&gt;new;
  $wiki-&gt;register_plugin( plugin =&gt; $plugin );
  $wiki-&gt;write_node( &quot;Hammersmith Station&quot;, &quot;a station&quot;, $checksum,
                     { tube_data =&gt; [
                         { line =&gt; &quot;Piccadilly&quot;,
                           direction =&gt; &quot;Eastbound&quot;,
                           next_station =&gt; &quot;Baron's Court Station&quot;
                         },
                         { line =&gt; &quot;Piccadilly&quot;,
                           direction =&gt; &quot;Westbound&quot;,
                           next_station =&gt; &quot;Acton Town Station&quot;
                         }
                                    ]
                      }
                    );
  # Put more data in, then
  my @route = $plugin-&gt;find_route( from =&gt; &quot;Holborn Station&quot;,
                                   to   =&gt; &quot;Acton Town Station&quot; );
</pre> <h2>STORE ACCESS</h2>
<p>A plugin named Wiki::Toolkit::Plugin::Foo may access the backend database directly like so:</p>
<ul> <li>Read-only access to any table</li> <li>Read-write access to any table whose name begins with &quot;p_&quot; . $Wiki::Toolkit::Plugin::Foo::plugin_key . &quot;_&quot; <p>$Wiki::Toolkit::Plugin::Foo::plugin_key should be different from the keys of all other plugins. No, I haven't set anything up to ensure this.</p> </li>
</ul> <h2>REQUIREMENTS FOR PLUGIN AUTHORS</h2>
<p>Either be database-agnostic, or state clearly in your docs which databases you support, and handle errors nicely. Be aware that non-database backends may exist in the future.</p>
<p>Be aware of whether you need to check for locks explicitly in different databases (see code of Wiki::Toolkit::Store::* to find out).</p> <h2>REQUIRED METHODS</h2>
<dl> 
<dt><b>on_register</b></dt> 
<dd>Check that any tables you require are set up, and set them up if not.</dd>
</dl> <h2>OPTIONAL METHODS</h2>
<dl> 
<dt><b>post_write</b></dt> 
<dd>This will be called every time a node is written, with the arguments like so:  <pre>  $plugin-&gt;post_write( node     =&gt; $node_name,
                       version  =&gt; $version_number,
                       content  =&gt; $content,
                       metadata =&gt; \%user_defined_metadata );
    </pre> <p>This will happen after the node data is all written, but before any lock is released.</p> <p>We could probably reimplement the searches as plugins like this if we want to, but this will require writing extra backends for Search::InvertedIndex so it can work within the same database.</p> <p>The user-defined metadata will already have been stored in the backend but it is available here for you to do what you will with it.</p> <p>Its return value should be true on success and false on error.</p> </dd> 
<dt><b>post_read</b></dt> 
<dd><b>THIS IS NOT YET IMPLEMENTED.</b> <p>This will be called every time a node is read, with the arguments like so:</p>  <pre>  $plugin-&gt;post_read( node     =&gt; $node_name,
                      version  =&gt; $version_number,
                      content  =&gt; $content,
                      metadata =&gt; \%user_defined_metadata );
    </pre> <p>It cannot affect the data returned to the caller. It should be used for its side-effects, for example tracking the number of times a given node is accessed.</p> <p>Its return value should be true on success and false on error.</p> </dd>
</dl> <h2>PLUGIN CONFLICTS</h2>
<p>What if we have more than one plugin registered? What if we change the mechanism to allow the plugins to change the data stored in the database/returned to the caller?</p>
