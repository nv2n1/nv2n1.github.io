---
title: "Wiki::Toolkit(3)"
name: "wiki-toolkit"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wiki-toolkit/"
description: "Wiki::Toolkit – A toolkit for building Wikis."
---

<p>Wiki::Toolkit – A toolkit for building Wikis.</p> <h2>DESCRIPTION</h2>
<p>Helps you develop Wikis quickly by taking care of the boring bits for you. You will still need to write some code - this isn't an instant Wiki.</p> <h2>SYNOPSIS</h2>
<pre><code>  # Set up a wiki object with an SQLite storage backend, and an
  # inverted index/DB_File search backend.  This store/search
  # combination can be used on systems with no access to an actual
  # database server.
  #
  # The database should already exist; it can be created using
  # the supplied wiki-toolkit-setupdb script.
  my $store     = Wiki::Toolkit::Store::SQLite-&gt;new(
      dbname =&gt; "/home/wiki/store.db" );
  my $indexdb   = Search::InvertedIndex::DB::DB_File_SplitHash-&gt;new(
      -map_name  =&gt; "/home/wiki/indexes.db",
      -lock_mode =&gt; "EX" );
  my $search    = Wiki::Toolkit::Search::SII-&gt;new(
      indexdb =&gt; $indexdb );
  my $wiki      = Wiki::Toolkit-&gt;new( store     =&gt; $store,
                                      search    =&gt; $search );
  # Do all the CGI stuff.
  my $q      = CGI-&gt;new;
  my $action = $q-&gt;param("action");
  my $node   = $q-&gt;param("node");
  if ($action eq 'display') {
      my $raw    = $wiki-&gt;retrieve_node($node);
      my $cooked = $wiki-&gt;format($raw);
      print_page(node    =&gt; $node,
                 content =&gt; $cooked);
  } elsif ($action eq 'preview') {
      my $submitted_content = $q-&gt;param("content");
      my $preview_html      = $wiki-&gt;format($submitted_content);
      print_editform(node    =&gt; $node,
                     content =&gt; $submitted_content,
                     preview =&gt; $preview_html);
  } elsif ($action eq 'commit') {
      my $submitted_content = $q-&gt;param("content");
      my $cksum = $q-&gt;param("checksum");
      my $written = $wiki-&gt;write_node($node, $submitted_content, $cksum);
      if ($written) {
          print_success($node);
      } else {
          handle_conflict($node, $submitted_content);
      }
  }</code></pre><h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd> <pre>  # Set up store, search and formatter objects.
  my $store     = Wiki::Toolkit::Store::SQLite-&gt;new(
      dbname =&gt; &quot;/home/wiki/store.db&quot; );
  my $indexdb   = Search::InvertedIndex::DB::DB_File_SplitHash-&gt;new(
      -map_name  =&gt; &quot;/home/wiki/indexes.db&quot;,
      -lock_mode =&gt; &quot;EX&quot; );
  my $search    = Wiki::Toolkit::Search::SII-&gt;new(
      indexdb =&gt; $indexdb );
  my $formatter = My::HomeMade::Formatter-&gt;new;
  my $wiki = Wiki::Toolkit-&gt;new(
      store     =&gt; $store,     # mandatory
      search    =&gt; $search,    # defaults to undef
      formatter =&gt; $formatter  # defaults to something suitable
  );
    </pre> <p>&quot;store&quot; must be an object of type &quot;Wiki::Toolkit::Store::*&quot; and &quot;search&quot; if supplied must be of type &quot;Wiki::Toolkit::Search::*&quot; (though this isn't checked yet - FIXME). If &quot;formatter&quot; isn't supplied, it defaults to an object of class Wiki::Toolkit::Formatter::Default.</p> <p>You can get a searchable Wiki up and running on a system without an actual database server by using the SQLite storage backend with the SII/DB_File search backend - cut and paste the lines above for a quick start, and see Wiki::Toolkit::Store::SQLite, Wiki::Toolkit::Search::SII, and Search::InvertedIndex::DB::DB_File_SplitHash when you want to learn the details.</p> <p>&quot;formatter&quot; can be any object that behaves in the right way; this essentially means that it needs to provide a &quot;format&quot; method which takes in raw text and returns the formatted version. See Wiki::Toolkit::Formatter::Default for a simple example. Note that you can create a suitable object from a sub very quickly by using Test::MockObject like so:</p>  <pre>  my $formatter = Test::MockObject-&gt;new();
  $formatter-&gt;mock( 'format', sub { my ($self, $raw) = @_;
                                    return uc( $raw );
                                  } );
    </pre> <p>I'm not sure whether to put this in the module or not - it'd let you just supply a sub instead of an object as the formatter, but it feels wrong to be using a Test::* module in actual code.</p> </dd> 
<dt><b>retrieve_node</b></dt> 
<dd> <pre>  my $content = $wiki-&gt;retrieve_node($node);
  # Or get additional data about the node as well.
  my %node = $wiki-&gt;retrieve_node(&quot;HomePage&quot;);
  print &quot;Current Version: &quot; . $node{version};
  # Maybe we stored some of our own custom metadata too.
  my $categories = $node{metadata}{category};
  print &quot;Categories: &quot; . join(&quot;, &quot;, @$categories);
  print &quot;Postcode: $node{metadata}{postcode}[0]&quot;;
  # Or get an earlier version:
  my %node = $wiki-&gt;retrieve_node( name    =&gt; &quot;HomePage&quot;,
                                   version =&gt; 2,
                                  );
  print $node{content};
    </pre> <p>In scalar context, returns the current (raw Wiki language) contents of the specified node. In list context, returns a hash containing the contents of the node plus additional data:</p> </dd>
</dl> <dl> 
<dt><b>last_modified</b></dt> 
 
<dt><b>version</b></dt> 
 
<dt><b>checksum</b></dt> 
 
<dt><b>metadata</b> - a reference to a hash containing any caller-supplied metadata sent along the last time the node was written</dt> 

</dl> <p>The &quot;node&quot; parameter is mandatory. The &quot;version&quot; parameter is optional and defaults to the newest version. If the node hasn't been created yet, it is considered to exist but be empty (this behaviour might change).</p>
<p><b>Note</b> on metadata - each hash value is returned as an array ref, even if that type of metadata only has one value.</p> <dl> 
<dt><b>moderate_node</b></dt> 
<dd> <pre>  my $ok = $wiki-&gt;moderate_node(name =&gt; $node, version =&gt; $version);
    </pre> <p>Marks the given version of the node as moderated. If this is the highest moderated version, then update the node's contents to hold this version.</p> </dd> 
<dt><b>set_node_moderation</b></dt> 
<dd> <pre>  my $ok = $wiki-&gt;set_node_moderation(name =&gt; $node, required =&gt; $required);
    </pre> <p>Sets if a node requires moderation or not. (Moderation is required when $required is true).</p> <p>When moderation is required, new versions of a node will sit about until they're tagged as moderated, when they will become the new node.</p> </dd> 
<dt><b>rename_node</b></dt> 
<dd> <pre>  my $ok = $wiki-&gt;rename_node(old_name =&gt; $old_name, new_name =&gt; $new_name, create_new_versions =&gt; $create_new_versions );
    </pre> <p>Renames a node, updating any references to it as required.</p> <p>Uses the internal_links table to identify the nodes that link to this one, and re-writes any wiki links in these to point to the new name. If required, it can mark these updates to other pages as a new version.</p> </dd> 
<dt><b>verify_checksum</b></dt> 
<dd> <pre>  my $ok = $wiki-&gt;verify_checksum($node, $checksum);
    </pre> <p>Sees whether your checksum is current for the given node. Returns true if so, false if not.</p> <p><b>NOTE:</b> Be aware that when called directly and without locking, this might not be accurate, since there is a small window between the checking and the returning where the node might be changed, so <b>don't</b> rely on it for safe commits; use &quot;write_node&quot; for that. It can however be useful when previewing edits, for example.</p> </dd> 
<dt><b>list_backlinks</b></dt> 
<dd> <pre>  # List all nodes that link to the Home Page.
  my @links = $wiki-&gt;list_backlinks( node =&gt; &quot;Home Page&quot; );
    </pre> </dd> 
<dt><b>list_dangling_links</b></dt> 
<dd> <pre>  # List all nodes that have been linked to from other nodes but don't
  # yet exist.
  my @links = $wiki-&gt;list_dangling_links;
    </pre> <p>Each node is returned once only, regardless of how many other nodes link to it.</p> </dd> 
<dt><b>list_all_nodes</b></dt> 
<dd> <pre>  my @nodes = $wiki-&gt;list_all_nodes;
    </pre> <p>Returns a list containing the name of every existing node. The list won't be in any kind of order; do any sorting in your calling script.</p> </dd> 
<dt><b>list_nodes_by_metadata</b></dt> 
<dd> <pre>  # All documentation nodes.
  my @nodes = $wiki-&gt;list_nodes_by_metadata(
      metadata_type  =&gt; &quot;category&quot;,
      metadata_value =&gt; &quot;documentation&quot;,
      ignore_case    =&gt; 1,   # optional but recommended (see below)
  );
  # All pubs in Hammersmith.
  my @pubs = $wiki-&gt;list_nodes_by_metadata(
      metadata_type  =&gt; &quot;category&quot;,
      metadata_value =&gt; &quot;Pub&quot;,
  );
  my @hsm  = $wiki-&gt;list_nodes_by_metadata(
      metadata_type  =&gt; &quot;category&quot;,
      metadata_value  =&gt; &quot;Hammersmith&quot;,
  );
  my @results = my_l33t_method_for_ANDing_arrays( \@pubs, \@hsm );
    </pre> <p>Returns a list containing the name of every node whose caller-supplied metadata matches the criteria given in the parameters.</p> <p>By default, the case-sensitivity of both &quot;metadata_type&quot; and &quot;metadata_value&quot; depends on your database - if it will return rows with an attribute value of &quot;Pubs&quot; when you asked for &quot;pubs&quot;, or not. If you supply a true value to the &quot;ignore_case&quot; parameter, then you can be sure of its being case-insensitive. This is recommended.</p> <p>If you don't supply any criteria then you'll get an empty list.</p> <p>This is a really really really simple way of finding things; if you want to be more complicated then you'll need to call the method multiple times and combine the results yourself, or write a plugin.</p> </dd> 
<dt><b>list_nodes_by_missing_metadata</b> Returns nodes where either the metadata doesn't exist, or is blank</dt> 
<dd>Unlike <b>list_nodes_by_metadata()</b>, the metadata value is optional (the metadata type is required).  <pre>  # All nodes missing documentation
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
<dt><b>list_recent_changes</b></dt> 
<dd>This is documented in Wiki::Toolkit::Store::Database; see there for parameters and return values. All parameters are passed through directly to the store object, so, for example,  <pre>  my @nodes = $wiki-&gt;list_recent_changes( days =&gt; 7 );
    </pre> <p>does exactly the same thing as</p>  <pre>  my @nodes = $wiki-&gt;store-&gt;list_recent_changes( days =&gt; 7 );
    </pre> </dd> 
<dt><b>list_unmoderated_nodes</b></dt> 
<dd> <pre>  my @nodes = $wiki-&gt;list_unmoderated_nodes();
  my @nodes = $wiki-&gt;list_unmoderated_nodes(
                                                only_where_latest =&gt; 1
                                            );
  $nodes[0]-&gt;{'name'}              # The name of the node
  $nodes[0]-&gt;{'node_id'}           # The id of the node
  $nodes[0]-&gt;{'version'}           # The version in need of moderation
  $nodes[0]-&gt;{'moderated_version'} # The newest moderated version
  Fetches details of all the node versions that require moderation (id,
   name, version, and latest moderated version).
  If only_where_latest is set, then only the latest version of nodes where 
   the latest version needs moderating are returned.
  Otherwise, all node versions (including old ones, and possibly multiple
   per node) are returned.
    </pre> </dd> 
<dt><b>list_node_all_versions</b></dt> 
<dd> <pre>  my @versions = $wiki-&gt;list_node_all_versions(&quot;HomePage&quot;);
  my @versions = $wiki-&gt;list_node_all_versions(
                                                name =&gt; 'HomePage',
                                                with_content =&gt; 1,
                                                with_metadata =&gt; 0
                 );
    </pre> <p>Returns all the versions of a node, optionally including the content and metadata, as an array of hashes (newest versions first).</p> </dd> 
<dt><b>list_last_version_before</b> List the last version of every node before a given date. If no version existed before that date, will return undef for version. Returns a hash of id, name, version and date</dt> 
<dd> <pre>    my @nv = $wiki-&gt;list_last_version_before('2007-01-02 10:34:11')
    foreach my $data (@nv) {
        
    }
    </pre> </dd> 
<dt><b>node_exists</b></dt> 
<dd> <pre>  my $ok = $wiki-&gt;node_exists( &quot;Wombat Defenestration&quot; );
  # or ignore case - optional but recommended
  my $ok = $wiki-&gt;node_exists(
                               name        =&gt; &quot;monkey brains&quot;,
                               ignore_case =&gt; 1,
                             );
    </pre> <p>Returns true if the node has ever been created (even if it is currently empty), and false otherwise.</p> <p>By default, the case-sensitivity of &quot;node_exists&quot; depends on your store backend. If you supply a true value to the &quot;ignore_case&quot; parameter, then you can be sure of its being case-insensitive. This is recommended.</p> </dd> 
<dt><b>node_required_moderation</b></dt> 
<dd> <pre>  my $needs = $wiki-&gt;node_required_moderation( &quot;Wombat Defenestration&quot; );
    </pre> <p>Returns true if the node exists and requires moderation, and false otherwise.</p> </dd> 
<dt><b>delete_node</b></dt> 
<dd> <pre>  $wiki-&gt;delete_node( name =&gt; &quot;Home Page&quot;, version =&gt; 15 );
    </pre> <p>&quot;version&quot; is optional. If it is supplied then only that version of the node will be deleted. Otherwise the node and all its history will be completely deleted.</p> <p>Doesn't do any locking though - to fix? You probably don't want to let anyone except Wiki admins call this. You may not want to use it at all.</p> <p>Croaks on error, silently does nothing if the node or version doesn't exist, returns true if no error.</p> </dd> 
<dt><b>search_nodes</b></dt> 
<dd> <pre>  # Find all the nodes which contain the word 'expert'.
  my %results = $wiki-&gt;search_nodes('expert');
    </pre> <p>Returns a (possibly empty) hash whose keys are the node names and whose values are the scores in some kind of relevance-scoring system I haven't entirely come up with yet. For OR searches, this could initially be the number of terms that appear in the node, perhaps.</p> <p>Defaults to AND searches (if $and_or is not supplied, or is anything other than &quot;OR&quot; or &quot;or&quot;).</p> <p>Searches are case-insensitive.</p> <p>Croaks if you haven't defined a search backend.</p> </dd> 
<dt><b>supports_phrase_searches</b></dt> 
<dd> <pre>  if ( $wiki-&gt;supports_phrase_searches ) {
      return $wiki-&gt;search_nodes( '&quot;fox in socks&quot;' );
  }
    </pre> <p>Returns true if your chosen search backend supports phrase searching, and false otherwise.</p> </dd> 
<dt><b>supports_fuzzy_searches</b></dt> 
<dd> <pre>  if ( $wiki-&gt;supports_fuzzy_searches ) {
      return $wiki-&gt;fuzzy_title_match( 'Kings Cross, St Pancreas' );
  }
    </pre> <p>Returns true if your chosen search backend supports fuzzy title searching, and false otherwise.</p> </dd> 
<dt><b>fuzzy_title_match</b></dt> 
<dd><b>NOTE:</b> This section of the documentation assumes you are using a search engine which supports fuzzy matching. (See above.) The Wiki::Toolkit::Search::DBIxFTS backend in particular does not.  <pre>  $wiki-&gt;write_node( &quot;King's Cross St Pancras&quot;, &quot;A station.&quot; );
  my %matches = $wiki-&gt;fuzzy_title_match( &quot;Kings Cross St. Pancras&quot; );
    </pre> <p>Returns a (possibly empty) hash whose keys are the node names and whose values are the scores in some kind of relevance-scoring system I haven't entirely come up with yet.</p> <p>Note that even if an exact match is found, any other similar enough matches will also be returned. However, any exact match is guaranteed to have the highest relevance score.</p> <p>The matching is done against &quot;canonicalised&quot; forms of the search string and the node titles in the database: stripping vowels, repeated letters and non-word characters, and lowercasing.</p> <p>Croaks if you haven't defined a search backend.</p> </dd> 
<dt><b>register_plugin</b></dt> 
<dd> <pre>  my $plugin = Wiki::Toolkit::Plugin::Foo-&gt;new;
  $wiki-&gt;register_plugin( plugin =&gt; $plugin );
    </pre> <p>Registers the plugin with the wiki as one that needs to be informed when we write a node.</p> <p>If the plugin &quot;isa&quot; Wiki::Toolkit::Plugin, calls the methods set up by that parent class to let it know about the backend store, search and formatter objects.</p> <p>Finally, calls the plugin class's &quot;on_register&quot; method, which should be used to check tables are set up etc. Note that because of the order these things are done in, &quot;on_register&quot; for Wiki::Toolkit::Plugin subclasses can use the &quot;datastore&quot;, &quot;indexer&quot; and &quot;formatter&quot; methods as it needs to.</p> </dd> 
<dt><b>get_registered_plugins</b></dt> 
<dd> <pre>  my @plugins = $wiki-&gt;get_registered_plugins;
    </pre> <p>Returns an array of plugin objects.</p> </dd> 
<dt><b>write_node</b></dt> 
<dd> <pre>  my $written = $wiki-&gt;write_node($node, $content, $checksum, \%metadata, $requires_moderation);
  if ($written) {
      display_node($node);
  } else {
      handle_conflict();
  }
    </pre> <p>Writes the specified content into the specified node in the backend storage; and indexes/reindexes the node in the search indexes (if a search is set up); calls &quot;post_write&quot; on any registered plugins.</p> <p>Note that you can blank out a node without deleting it by passing the empty string as $content, if you want to.</p> <p>If you expect the node to already exist, you must supply a checksum, and the node is write-locked until either your checksum has been proved old, or your checksum has been accepted and your change committed. If no checksum is supplied, and the node is found to already exist and be nonempty, a conflict will be raised.</p> <p>The first two parameters are mandatory, the others optional. If you want to supply metadata but have no checksum (for a newly-created node), supply a checksum of &quot;undef&quot;.</p> <p>The final parameter, $requires_moderation (which defaults to false), is ignored except on new nodes. For existing nodes, use $wiki-&gt;toggle_node_moderation to change the node moderation flag.</p> <p>Returns the version of the updated node on success, 0 on conflict, croaks on error.</p> <p><b>Note</b> on the metadata hashref: Any data in here that you wish to access directly later must be a key-value pair in which the value is either a scalar or a reference to an array of scalars. For example:</p>  <pre>  $wiki-&gt;write_node( &quot;Calthorpe Arms&quot;, &quot;nice pub&quot;, $checksum,
                     { category =&gt; [ &quot;Pubs&quot;, &quot;Bloomsbury&quot; ],
                       postcode =&gt; &quot;WC1X 8JR&quot; } );
  # and later
  my @nodes = $wiki-&gt;list_nodes_by_metadata(
      metadata_type  =&gt; &quot;category&quot;,
      metadata_value =&gt; &quot;Pubs&quot;             );
    </pre> <p>For more advanced usage (passing data through to registered plugins) you may if you wish pass key-value pairs in which the value is a hashref or an array of hashrefs. The data in the hashrefs will not be stored as metadata; it will be checksummed and the checksum will be stored instead. Such data can <i>only</i> be accessed via plugins.</p> </dd> 
<dt><b>format</b></dt> 
<dd> <pre>  my $cooked = $wiki-&gt;format($raw, $metadata);
    </pre> <p>Passed straight through to your chosen formatter object. You do not <i>have</i> to supply the $metadata hashref, but if your formatter allows node metadata to affect the rendering of the node then you will want to.</p> </dd> 
<dt><b>store</b></dt> 
<dd> <pre>  my $store  = $wiki-&gt;store;
  my $dbname = eval { $wiki-&gt;store-&gt;dbname; }
    or warn &quot;Not a DB backend&quot;;
    </pre> <p>Returns the storage backend object.</p> </dd> 
<dt><b>search_obj</b></dt> 
<dd> <pre>  my $search_obj = $wiki-&gt;search_obj;
    </pre> <p>Returns the search backend object.</p> </dd> 
<dt><b>formatter</b></dt> 
<dd> <pre>  my $formatter = $wiki-&gt;formatter;
    </pre> <p>Returns the formatter backend object.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>For a very quick Wiki startup without any of that icky programming stuff, see Tom Insam's Wiki::Toolkit::Kwiki, an instant wiki based on Wiki::Toolkit.</p>
<p>Or for the specialised application of a wiki about a city, see the OpenGuides distribution.</p>
<p>Wiki::Toolkit allows you to use different formatting modules. Text::WikiFormat might be useful for anyone wanting to write a custom formatter. Existing formatters include:</p>
<ul> <li>Wiki::Toolkit::Formatter::Default (in this distro)</li> <li>Wiki::Toolkit::Formatter::Pod</li> <li>Wiki::Toolkit::Formatter::UseMod</li>
</ul>
<p>There's currently a choice of three storage backends - all database-backed.</p>
<ul> <li>Wiki::Toolkit::Store::MySQL (in this distro)</li> <li>Wiki::Toolkit::Store::Pg (in this distro)</li> <li>Wiki::Toolkit::Store::SQLite (in this distro)</li> <li>Wiki::Toolkit::Store::Database (parent class for the above - in this distro)</li>
</ul>
<p>A search backend is optional:</p>
<ul> <li>Wiki::Toolkit::Search::DBIxFTS (in this distro, uses DBIx::FullTextSearch)</li> <li>Wiki::Toolkit::Search::SII (in this distro, uses Search::InvertedIndex)</li>
</ul>
<p>Standalone plugins can also be written - currently they should only read from the backend storage, but write access guidelines are coming soon. Plugins written so far and available from CPAN:</p>
<ul> <li>Wiki::Toolkit::Plugin::GeoCache</li> <li>Wiki::Toolkit::Plugin::Categoriser</li> <li>Wiki::Toolkit::Plugin::Locator::UK</li> <li>Wiki::Toolkit::Plugin::RSS::ModWiki</li>
</ul>
<p>If writing a plugin you might want an easy way to run tests for it on all possible backends:</p>
<dl> 
<dt>•</dt> 
<dd>Wiki::Toolkit::TestConfig::Utilities (in this distro)</dd>
</dl>
<p>Other ways to implement Wikis in Perl include:</p>
<ul> <li>CGI::Kwiki (an instant wiki)</li> <li>CGI::pWiki</li> <li>AxKit::XSP::Wiki</li> <li>Apache::MiniWiki</li> <li>UseModWiki &lt;http://usemod.com&gt;</li> <li>Chiq Chaq &lt;http://chiqchaq.sourceforge.net/&gt;</li>
</ul> <h2>AUTHOR</h2>
<p>Kake Pugh (kake@earth.li) and the Wiki::Toolkit team (including Nick Burch and Dominic Hargreaves)</p> <h2>SUPPORT</h2>
<p>Questions should go to cgi-wiki-dev@earth.li.</p> <h2>COPYRIGHT</h2>
<pre>     Copyright (C) 2002-2004 Kake Pugh.  All Rights Reserved.
     Copyright (C) 2006-2013 the Wiki::Toolkit team. All Rights Reserved.
</pre>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>FEEDBACK</h2>
<p>The developer web site and bug tracker is at <br/> http://www.wiki-toolkit.org/ - please file bugs there as appropriate.</p>
<p>You could also subscribe to the dev list at <br/> http://www.earth.li/cgi-bin/mailman/listinfo/cgi-wiki-dev</p> <h2>BUGS</h2>
<p>Bugs are documented at &lt;https://github.com/OpenGuides/Wiki-Toolkit/issues&gt;</p> <h2>CREDITS</h2>
<p>Various London.pm types helped out with code review, encouragement, JFDI, style advice, code snippets, module recommendations, and so on; far too many to name individually, but particularly Richard Clamp, Tony Fisher, Mark Fowler, and Chris Ball.</p>
<p>blair christensen sent patches and gave me some good ideas. chromatic continues to patiently apply my patches to Text::WikiFormat and help me get it working in just the way I need. Paul Makepeace helped me add support for connecting to non-local databases. Shevek has been prodding me a lot lately. The OpenGuides team keep me well-supplied with encouragement and bug reports.</p>
<p>Nick Burch has been leading the way with development leading up to the release under the Wiki::Toolkit name.</p> <h2>GRATUITOUS PLUG</h2>
<p>I'm only obsessed with Wikis because of the Open Guide to London -- &lt;http://openguides.org/london/&gt;</p>
