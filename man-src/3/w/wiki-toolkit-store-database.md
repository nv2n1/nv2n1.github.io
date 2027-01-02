---
title: "Wiki::Toolkit::Store::Database(3)"
name: "wiki-toolkit-store-database"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wiki-toolkit-store-database/"
description: "Wiki::Toolkit::Store::Database – parent class for database storage backends for Wiki::Toolkit"
---

<p>Wiki::Toolkit::Store::Database – parent class for database storage backends for Wiki::Toolkit</p> <h2>SYNOPSIS</h2>
<p>This is probably only useful for Wiki::Toolkit developers.</p><pre><code>  # See below for parameter details.
  my $store = Wiki::Toolkit::Store::MySQL-&gt;new( %config );</code></pre><h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd> <pre>  my $store = Wiki::Toolkit::Store::MySQL-&gt;new( dbname  =&gt; &quot;wiki&quot;,
                        dbuser  =&gt; &quot;wiki&quot;,
                        dbpass  =&gt; &quot;wiki&quot;,
                        dbhost  =&gt; &quot;db.example.com&quot;,
                        dbport  =&gt; 1234,
                        charset =&gt; &quot;iso-8859-1&quot; );
or
  my $store = Wiki::Toolkit::Store::MySQL-&gt;new( dbh =&gt; $dbh );
    </pre> <p>&quot;charset&quot; is optional, defaults to &quot;iso-8859-1&quot;, and does nothing unless you're using perl 5.8 or newer.</p> <p>If you do not provide an active database handle in &quot;dbh&quot;, then &quot;dbname&quot; is mandatory. &quot;dbpass&quot;, &quot;dbuser&quot;, &quot;dbhost&quot; and &quot;dbport&quot; are optional, but you'll want to supply them unless your database's connection method doesn't require them.</p> <p>If you do provide &quot;database&quot; then it must have the following parameters set; otherwise you should just provide the connection information and let us create our own handle:</p> </dd>
</dl> <ul> <li>&quot;RaiseError&quot; = 1</li> <li>&quot;PrintError&quot; = 0</li> <li>&quot;AutoCommit&quot; = 1</li>
</ul> 
<dl> 
<dt><b>retrieve_node</b></dt> 
<dd> <pre>  my $content = $store-&gt;retrieve_node($node);
  # Or get additional meta-data too.
  my %node = $store-&gt;retrieve_node(&quot;HomePage&quot;);
  print &quot;Current Version: &quot; . $node{version};
  # Maybe we stored some metadata too.
  my $categories = $node{metadata}{category};
  print &quot;Categories: &quot; . join(&quot;, &quot;, @$categories);
  print &quot;Postcode: $node{metadata}{postcode}[0]&quot;;
  # Or get an earlier version:
  my %node = $store-&gt;retrieve_node(name    =&gt; &quot;HomePage&quot;,
                         version =&gt; 2 );
  print $node{content};
    </pre> <p>In scalar context, returns the current (raw Wiki language) contents of the specified node. In list context, returns a hash containing the contents of the node plus additional data:</p> </dd>
</dl> <dl> 
<dt><b>last_modified</b></dt> 
 
<dt><b>version</b></dt> 
 
<dt><b>checksum</b></dt> 
 
<dt><b>metadata</b> - a reference to a hash containing any caller-supplied metadata sent along the last time the node was written</dt> 

</dl> <p>The node parameter is mandatory. The version parameter is optional and defaults to the newest version. If the node hasn't been created yet, it is considered to exist but be empty (this behaviour might change).</p>
<p><b>Note</b> on metadata - each hash value is returned as an array ref, even if that type of metadata only has one value.</p> <dl> 
<dt><b>node_exists</b></dt> 
<dd> <pre>  my $ok = $store-&gt;node_exists( &quot;Wombat Defenestration&quot; );
  # or ignore case - optional but recommended
  my $ok = $store-&gt;node_exists(
                                name        =&gt; &quot;monkey brains&quot;,
                                ignore_case =&gt; 1,
                              );
    </pre> <p>Returns true if the node has ever been created (even if it is currently empty), and false otherwise.</p> <p>By default, the case-sensitivity of &quot;node_exists&quot; depends on your database. If you supply a true value to the &quot;ignore_case&quot; parameter, then you can be sure of its being case-insensitive. This is recommended.</p> </dd> 
<dt><b>verify_checksum</b></dt> 
<dd> <pre>  my $ok = $store-&gt;verify_checksum($node, $checksum);
    </pre> <p>Sees whether your checksum is current for the given node. Returns true if so, false if not.</p> <p><b>NOTE:</b> Be aware that when called directly and without locking, this might not be accurate, since there is a small window between the checking and the returning where the node might be changed, so <b>don't</b> rely on it for safe commits; use &quot;write_node&quot; for that. It can however be useful when previewing edits, for example.</p> </dd> 
<dt><b>list_backlinks</b></dt> 
<dd> <pre>  # List all nodes that link to the Home Page.
  my @links = $store-&gt;list_backlinks( node =&gt; &quot;Home Page&quot; );
    </pre> </dd> 
<dt><b>list_dangling_links</b></dt> 
<dd> <pre>  # List all nodes that have been linked to from other nodes but don't
  # yet exist.
  my @links = $store-&gt;list_dangling_links;
    </pre> <p>Each node is returned once only, regardless of how many other nodes link to it.</p> </dd> 
<dt><b>write_node_post_locking</b></dt> 
<dd> <pre>  $store-&gt;write_node_post_locking( node     =&gt; $node,
                                   content  =&gt; $content,
                                   links_to =&gt; \@links_to,
                                   metadata =&gt; \%metadata,
                                   requires_moderation =&gt; $requires_moderation,
                                   plugins  =&gt; \@plugins   )
      or handle_error();
    </pre> <p>Writes the specified content into the specified node, then calls &quot;post_write&quot; on all supplied plugins, with arguments &quot;node&quot;, &quot;version&quot;, &quot;content&quot;, &quot;metadata&quot;.</p> <p>Making sure that locking/unlocking/transactions happen is left up to you (or your chosen subclass). This method shouldn't really be used directly as it might overwrite someone else's changes. Croaks on error but otherwise returns the version number of the update just made. A return value of -1 indicates that the change was not applied. This may be because the plugins voted against the change, or because the content and metadata in the proposed new version were identical to the current version (a &quot;null&quot; change).</p> <p>Supplying a ref to an array of nodes that this ones links to is optional, but if you do supply it then this node will be returned when calling &quot;list_backlinks&quot; on the nodes in @links_to. <b>Note</b> that if you don't supply the ref then the store will assume that this node doesn't link to any others, and update itself accordingly.</p> <p>The metadata hashref is also optional, as is requires_moderation.</p> <p><b>Note</b> on the metadata hashref: Any data in here that you wish to access directly later must be a key-value pair in which the value is either a scalar or a reference to an array of scalars. For example:</p>  <pre>  $wiki-&gt;write_node( &quot;Calthorpe Arms&quot;, &quot;nice pub&quot;, $checksum,
                     { category =&gt; [ &quot;Pubs&quot;, &quot;Bloomsbury&quot; ],
                       postcode =&gt; &quot;WC1X 8JR&quot; } );
  # and later
  my @nodes = $wiki-&gt;list_nodes_by_metadata(
      metadata_type  =&gt; &quot;category&quot;,
      metadata_value =&gt; &quot;Pubs&quot;             );
    </pre> <p>For more advanced usage (passing data through to registered plugins) you may if you wish pass key-value pairs in which the value is a hashref or an array of hashrefs. The data in the hashrefs will not be stored as metadata; it will be checksummed and the checksum will be stored instead (as &quot;__metadatatypename__checksum&quot;). Such data can <i>only</i> be accessed via plugins.</p> </dd> 
<dt><b>rename_node</b></dt> 
<dd> <pre>  $store-&gt;rename_node(
                         old_name  =&gt; $node,
                         new_name  =&gt; $new_node,
                         wiki      =&gt; $wiki,
                         create_new_versions =&gt; $create_new_versions,
                       );
    </pre> <p>Renames a node, updating any references to it as required (assuming your chosen formatter supports rename, that is).</p> <p>Uses the internal_links table to identify the nodes that link to this one, and re-writes any wiki links in these to point to the new name.</p> </dd> 
<dt><b>moderate_node</b></dt> 
<dd> <pre>  $store-&gt;moderate_node(
                         name    =&gt; $node,
                         version =&gt; $version
                       );
    </pre> <p>Marks the given version of the node as moderated. If this is the highest moderated version, then update the node's contents to hold this version.</p> </dd> 
<dt><b>set_node_moderation</b></dt> 
<dd> <pre>  $store-&gt;set_node_moderation(
                         name     =&gt; $node,
                         required =&gt; $required
                       );
    </pre> <p>Sets if new node versions will require moderation or not</p> </dd> 
<dt><b>delete_node</b></dt> 
<dd> <pre>  $store-&gt;delete_node(
                       name    =&gt; $node,
                       version =&gt; $version,
                       wiki    =&gt; $wiki
                     );
    </pre> <p>&quot;version&quot; is optional. If it is supplied then only that version of the node will be deleted. Otherwise the node and all its history will be completely deleted.</p> <p>&quot;wiki&quot; is also optional, but if you care about updating the backlinks you want to include it.</p> <p>Again, doesn't do any locking. You probably don't want to let anyone except Wiki admins call this. You may not want to use it at all.</p> <p>Croaks on error, silently does nothing if the node or version doesn't exist, returns true if no error.</p> </dd> 
<dt><b>list_recent_changes</b></dt> 
<dd> <pre>  # Nodes changed in last 7 days - each node listed only once.
  my @nodes = $store-&gt;list_recent_changes( days =&gt; 7 );
  # Nodes added in the last 7 days.
  my @nodes = $store-&gt;list_recent_changes(
                                           days     =&gt; 7,
                                           new_only =&gt; 1,
                                         );
  # All changes in last 7 days - nodes changed more than once will
  # be listed more than once.
  my @nodes = $store-&gt;list_recent_changes(
                                           days =&gt; 7,
                                           include_all_changes =&gt; 1,
                                         );
  # Nodes changed between 1 and 7 days ago.
  my @nodes = $store-&gt;list_recent_changes( between_days =&gt; [ 1, 7 ] );
  # Nodes changed since a given time.
  my @nodes = $store-&gt;list_recent_changes( since =&gt; 1036235131 );
  # Most recent change and its details.
  my @nodes = $store-&gt;list_recent_changes( last_n_changes =&gt; 1 );
  print &quot;Node:          $nodes[0]{name}&quot;;
  print &quot;Last modified: $nodes[0]{last_modified}&quot;;
  print &quot;Comment:       $nodes[0]{metadata}{comment}&quot;;
  # Last 5 restaurant nodes edited.
  my @nodes = $store-&gt;list_recent_changes(
      last_n_changes =&gt; 5,
      metadata_is    =&gt; { category =&gt; &quot;Restaurants&quot; }
  );
  # Last 5 nodes edited by Kake.
  my @nodes = $store-&gt;list_recent_changes(
      last_n_changes =&gt; 5,
      metadata_was   =&gt; { username =&gt; &quot;Kake&quot; }
  );
  # All minor edits made by Earle in the last week.
  my @nodes = $store-&gt;list_recent_changes(
      days           =&gt; 7,
      metadata_was   =&gt; { username  =&gt; &quot;Earle&quot;,
                          edit_type =&gt; &quot;Minor tidying.&quot; }
  );
  # Last 10 changes that weren't minor edits.
  my @nodes = $store-&gt;list_recent_changes(
      last_n_changes =&gt; 10,
      metadata_wasnt  =&gt; { edit_type =&gt; &quot;Minor tidying&quot; }
  );
    </pre> <p>You <i>must</i> supply one of the following constraints: &quot;days&quot; (integer), &quot;since&quot; (epoch), &quot;last_n_changes&quot; (integer).</p> <p>You <i>may</i> also supply moderation =&gt; 1 if you only want to see versions that are moderated.</p> <p>Another optional parameter is &quot;new_only&quot;, which if set to 1 will only return newly added nodes.</p> <p>You <i>may</i> also supply <i>either</i> &quot;metadata_is&quot; (and optionally &quot;metadata_isnt&quot;), <i>or</i> &quot;metadata_was&quot; (and optionally &quot;metadata_wasnt&quot;). Each of these should be a ref to a hash with scalar keys and values. If the hash has more than one entry, then only changes satisfying <i>all</i> criteria will be returned when using &quot;metadata_is&quot; or &quot;metadata_was&quot;, but all changes which fail to satisfy any one of the criteria will be returned when using &quot;metadata_isnt&quot; or &quot;metadata_is&quot;.</p> <p>&quot;metadata_is&quot; and &quot;metadata_isnt&quot; look only at the metadata that the node <i>currently</i> has. &quot;metadata_was&quot; and &quot;metadata_wasnt&quot; take into account the metadata of previous versions of a node. Don't mix &quot;is&quot; with &quot;was&quot; - there's no check for this, but the results are undefined.</p> <p>Returns results as an array, in reverse chronological order. Each element of the array is a reference to a hash with the following entries:</p> </dd>
</dl> <ul> <li><b>name</b>: the name of the node</li> <li><b>version</b>: the version number of the node</li> <li><b>last_modified</b>: timestamp showing when this version was written</li> <li><b>metadata</b>: a ref to a hash containing any metadata attached to this version of the node</li>
</ul> <p>Unless you supply &quot;include_all_changes&quot;, &quot;metadata_was&quot; or &quot;metadata_wasnt&quot;, each node will only be returned once regardless of how many times it has been changed recently.</p>
<p>By default, the case-sensitivity of both &quot;metadata_type&quot; and &quot;metadata_value&quot; depends on your database - if it will return rows with an attribute value of &quot;Pubs&quot; when you asked for &quot;pubs&quot;, or not. If you supply a true value to the &quot;ignore_case&quot; parameter, then you can be sure of its being case-insensitive. This is recommended.</p> <dl> 
<dt><b>list_all_nodes</b></dt> 
<dd> <pre>  my @nodes = $store-&gt;list_all_nodes();
  print &quot;First node is $nodes[0]\n&quot;;
  my @nodes = $store-&gt;list_all_nodes( with_details=&gt; 1 );
  print &quot;First node is &quot;.$nodes[0]-&gt;{'name'}.&quot; at version &quot;.$nodes[0]-&gt;{'version'}.&quot;\n&quot;;
    </pre> <p>Returns a list containing the name of every existing node. The list won't be in any kind of order; do any sorting in your calling script.</p> <p>Optionally also returns the id, version and moderation flag.</p> </dd> 
<dt><b>list_node_all_versions</b></dt> 
<dd> <pre>  my @all_versions = $store-&gt;list_node_all_versions(
      name =&gt; 'HomePage',
      with_content =&gt; 1,
      with_metadata =&gt; 0
  );
    </pre> <p>Returns all the versions of a node, optionally including the content and metadata, as an array of hashes (newest versions first).</p> </dd> 
<dt><b>list_nodes_by_metadata</b></dt> 
<dd> <pre>  # All documentation nodes.
  my @nodes = $store-&gt;list_nodes_by_metadata(
      metadata_type  =&gt; &quot;category&quot;,
      metadata_value =&gt; &quot;documentation&quot;,
      ignore_case    =&gt; 1,   # optional but recommended (see below)
  );
  # All pubs in Hammersmith.
  my @pubs = $store-&gt;list_nodes_by_metadata(
      metadata_type  =&gt; &quot;category&quot;,
      metadata_value =&gt; &quot;Pub&quot;,
  );
  my @hsm  = $store-&gt;list_nodes_by_metadata(
      metadata_type  =&gt; &quot;category&quot;,
      metadata_value  =&gt; &quot;Hammersmith&quot;,
  );
  my @results = my_l33t_method_for_ANDing_arrays( \@pubs, \@hsm );
    </pre> <p>Returns a list containing the name of every node whose caller-supplied metadata matches the criteria given in the parameters.</p> <p>By default, the case-sensitivity of both &quot;metadata_type&quot; and &quot;metadata_value&quot; depends on your database - if it will return rows with an attribute value of &quot;Pubs&quot; when you asked for &quot;pubs&quot;, or not. If you supply a true value to the &quot;ignore_case&quot; parameter, then you can be sure of its being case-insensitive. This is recommended.</p> <p>If you don't supply any criteria then you'll get an empty list.</p> <p>This is a really really really simple way of finding things; if you want to be more complicated then you'll need to call the method multiple times and combine the results yourself, or write a plugin.</p> </dd> 
<dt><b>list_nodes_by_missing_metadata</b> Returns nodes where either the metadata doesn't exist, or is blank</dt> 
<dd>Unlike <b>list_nodes_by_metadata()</b>, the metadata value is optional.  <pre>  # All nodes missing documentation
  my @nodes = $store-&gt;list_nodes_by_missing_metadata(
      metadata_type  =&gt; &quot;category&quot;,
      metadata_value =&gt; &quot;documentation&quot;,
      ignore_case    =&gt; 1,   # optional but recommended (see below)
  );
  # All nodes which don't have a latitude defined
  my @nodes = $store-&gt;list_nodes_by_missing_metadata(
      metadata_type  =&gt; &quot;latitude&quot;
  );
    </pre> </dd> 
<dt><b>_get_list_by_metadata_sql</b></dt> 
<dd>Return the SQL to do a match by metadata. Should expect the metadata type as the first SQL parameter, and the metadata value as the second. <p>If possible, should take account of $args{ignore_case}</p> </dd> 
<dt><b>_get_list_by_missing_metadata_sql</b></dt> 
<dd>Return the SQL to do a match by missing metadata. Should expect the metadata type as the first SQL parameter. <p>If possible, should take account of $args{ignore_case}</p> </dd> 
<dt><b>list_unmoderated_nodes</b></dt> 
<dd> <pre>  my @nodes = $wiki-&gt;list_unmoderated_nodes();
  my @nodes = $wiki-&gt;list_unmoderated_nodes(
                                                only_where_latest =&gt; 1
                                            );
  $nodes[0]-&gt;{'name'}              # The name of the node
  $nodes[0]-&gt;{'node_id'}           # The id of the node
  $nodes[0]-&gt;{'version'}           # The version in need of moderation
  $nodes[0]-&gt;{'moderated_version'} # The newest moderated version
  With only_where_latest set, return the id, name and version of all the
   nodes where the most recent version needs moderation.
  Otherwise, returns the id, name and version of all node versions that need
   to be moderated.
    </pre> </dd> 
<dt><b>list_last_version_before</b></dt> 
<dd> <pre>    List the last version of every node before a given date.
    If no version existed before that date, will return undef for version.
    Returns a hash of id, name, version and date
    my @nv = $wiki-&gt;list_last_version_before('2007-01-02 10:34:11')
    foreach my $data (@nv) {
        
    }
    </pre> </dd> 
<dt><b>list_metadata_by_type</b></dt> 
<dd> <pre>    List all the currently defined values of the given type of metadata.
    Will only return data from the latest moderated version of each node
    # List all of the different metadata values with the type 'category'
    my @categories = $wiki-&gt;list_metadata_by_type('category');
    </pre> </dd> 
<dt><b>list_metadata_names</b></dt> 
<dd> <pre>    List all the currently defined kinds of metadata, eg Locale, Postcode
    Will only return data from the latest moderated version of each node
    # List all of the different kinds of metadata
    my @metadata_types = $wiki-&gt;list_metadata_names()
    </pre> </dd> 
<dt><b>schema_current</b></dt> 
<dd> <pre>  my ($code_version, $db_version) = $store-&gt;schema_current;
  if ($code_version == $db_version)
      # Do stuff
  } else {
      # Bail
  }
    </pre> </dd> 
<dt><b>dbh</b></dt> 
<dd> <pre>  my $dbh = $store-&gt;dbh;
    </pre> <p>Returns the database handle belonging to this storage backend instance.</p> </dd> 
<dt><b>dbname</b></dt> 
<dd> <pre>  my $dbname = $store-&gt;dbname;
    </pre> <p>Returns the name of the database used for backend storage.</p> </dd> 
<dt><b>dbuser</b></dt> 
<dd> <pre>  my $dbuser = $store-&gt;dbuser;
    </pre> <p>Returns the username used to connect to the database used for backend storage.</p> </dd> 
<dt><b>dbpass</b></dt> 
<dd> <pre>  my $dbpass = $store-&gt;dbpass;
    </pre> <p>Returns the password used to connect to the database used for backend storage.</p> </dd> 
<dt><b>dbhost</b></dt> 
<dd> <pre>  my $dbhost = $store-&gt;dbhost;
    </pre> <p>Returns the optional host used to connect to the database used for backend storage.</p> </dd>
</dl>
