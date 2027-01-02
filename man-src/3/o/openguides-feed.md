---
title: "OpenGuides::Feed(3)"
name: "openguides-feed"
section: "3"
letter: "o"
url: "/docs/linux/man/3-openguides-feed/"
description: "OpenGuides::Feed – generate data feeds for OpenGuides in various formats."
---

<dl> 
<dt><b>set_feed_name_and_url_params</b> Overrides the default feed name and default feed http equivalent url. Useful on custom feeds, where the defaults are incorrect.</dt> 
<dd> <pre>   $feed-&gt;set_feed_name_and_url(&quot;Search Results&quot;, &quot;search=pub&quot;);
   $feed-&gt;build_mini_feed_for_nodes(&quot;rss&quot;, @search_results);
    </pre> </dd> 
<dt><b>make_feed</b></dt> 
<dd>Produce one of the standard feeds, in the requested format. <p>my $feed_contents = feeds-&gt;make_feed( <br/> feed_type =&gt; 'rss', <br/> feed_listing =&gt; 'recent_changes' <br/> );</p> <p>Passes additional arguments through to the underlying Wiki::Toolkit::Feed</p> </dd> 
<dt><b>build_feed_for_nodes</b></dt> 
<dd>For the given feed type, build a feed from the supplied list of nodes. Will figure out the feed timestamp from the newest node, and output a <br/> last modified header based on this. <p>my @nodes = $wiki-&gt;<b>fetch_me_nodes_I_like()</b>; my $feed_contents = $feed-&gt;build_feed_for_nodes(&quot;rss&quot;, @nodes);</p> </dd> 
<dt><b>build_mini_feed_for_nodes</b></dt> 
<dd>For the given feed type, build a mini feed (name and distance) from the <br/> supplied list of nodes. Will figure out the feed timestamp from the newest node, and output a <br/> last modified header based on this. <p>my @nodes = $wiki-&gt;<b>search_near_here()</b>; my $feed_contents = $feed-&gt;build_mini_feed_for_nodes(&quot;rss&quot;, @nodes);</p> </dd> 
<dt><b>render_feed_for_nodes</b></dt> 
<dd>Normally internal method to perform the appropriate building of a feed based on a list of nodes.</dd> 
<dt><b>default_content_type</b></dt> 
<dd>For the given feed type, return the default content type for that feed. <p>my $content_type = $feed-&gt;default_content_type(&quot;rss&quot;);</p> </dd> 
<dt><b>fetch_maker</b></dt> 
<dd>For the given feed type, identify and return the maker routine for feeds of that type. <p>my $maker = $feed-&gt;fetch_maker(&quot;rss&quot;); my $feed_contents = maker-&gt;node_all_versions(%options);</p> <p>Will always return something of type Wiki::Toolkit::Feed::Listing</p> </dd>
</dl> <h2>NAME</h2>
<p>OpenGuides::Feed - generate data feeds for OpenGuides in various formats.</p> <h2>DESCRIPTION</h2>
<p>Produces RSS 1.0 and Atom 1.0 feeds for OpenGuides. Distributed and installed as part of the OpenGuides project, not intended for independent installation. This documentation is probably only useful to OpenGuides developers.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Wiki::Toolkit;
    use OpenGuides::Config;
    use OpenGuides::Feed;
    my $wiki = Wiki::Toolkit-&gt;new( ... );
    my $config = OpenGuides::Config-&gt;new( file =&gt; "wiki.conf" );
    my $feed = OpenGuides::Feed-&gt;new( wiki       =&gt; $wiki,
                                      config     =&gt; $config,
                                      og_version =&gt; '1.0', );
    # Ten most recent changes in RSS format.
    my %args = ( items     =&gt; 10,
                 feed_type =&gt; 'rss',
                 also_return_timestamp =&gt; 1 );
    my ($feed_output,$feed_timestamp) = $feed-&gt;make_feed( %args );
    print "Content-Type: application/rdf+xml\n";
    print "Last-Modified: " . $feed_timestamp . "\n\n";
    print $feed_output;</code></pre><h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd> <pre>    my $feed = OpenGuides::Feed-&gt;new( wiki       =&gt; $wiki,
                                      config     =&gt; $config,
                                      og_version =&gt; '1.0', );
    </pre> <p>&quot;wiki&quot; must be a Wiki::Toolkit object and &quot;config&quot; must be an OpenGuides::Config object. Both of these arguments are mandatory. &quot;og_version&quot; is an optional argument specifying the version of OpenGuides for inclusion in the feed.</p> </dd> 
<dt><b>rss_maker</b></dt> 
<dd>Returns a raw Wiki::Toolkit::Feed::RSS object created with the values you invoked this module with.</dd> 
<dt><b>atom_maker</b></dt> 
<dd>Returns a raw Wiki::Toolkit::Feed::Atom object created with the values you invoked this module with.</dd> 
<dt><b>make_feed</b></dt> 
<dd> <pre>    # Ten most recent changes in RSS format.
    my %args = ( items     =&gt; 10,
                 feed_type =&gt; 'rss',
                 also_return_timestamp =&gt; 1 );
    my ($feed_output,$feed_timestamp) = $rdf_writer-&gt;make_feed( %args );
    print &quot;Content-Type: application/rdf+xml\n&quot;;
    print &quot;Last-Modified: &quot; . $feed_timestamp . &quot;\n\n&quot;;
    print $feed_output;
    print $rdf_writer-&gt;make_feed( %args );
    # All the changes made by bob in the past week, ignoring minor edits, in Atom.
    $args{days}               = 7;
    $args{ignore_minor_edits  = 1;
    $args{filter_on_metadata} =&gt; { username =&gt; &quot;bob&quot; };
    $args{also_return_timestamp} =&gt; 1;
    my ($feed_output,$feed_timestamp) = $rdf_writer-&gt;make_feed( %args );
    print &quot;Content-Type: application/atom+xml\n&quot;;
    print &quot;Last-Modified: &quot; . $feed_timestamp . &quot;\n\n&quot;;
    print $feed_output;
    </pre> </dd> 
<dt><b>feed_timestamp</b></dt> 
<dd>Instead of calling this, you should instead pass in the 'also_return_timestamp' option. You will then get back the feed timestamp, along with the feed output. <p>This method will be removed in future, and currently will only return meaningful values if your arguments relate to recent changes.</p>  <pre>    print &quot;Last-Modified: &quot; . $feed-&gt;feed_timestamp( %args ) . &quot;\n\n&quot;;
    </pre> <p>Returns the timestamp of something in POSIX::strftime style (&quot;Tue, 29 Feb 2000 12:34:56 GMT&quot;). Takes the same arguments as <b>make_recentchanges_rss()</b>. You will most likely need this to print a Last-Modified HTTP header so user-agents can determine whether they need to reload the feed or not.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li>Wiki::Toolkit, Wiki::Toolkit::Feed::RSS and Wiki::Toolkit::Feed::Atom</li> <li>&lt;http://openguides.org/&gt;</li>
</ul> <h2>AUTHOR</h2>
<p>The OpenGuides Project (openguides-dev@lists.openguides.org)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2012 The OpenGuides Project. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>CREDITS</h2>
<p>Written by Earle Martin, based on the original OpenGuides::RDF by Kake Pugh.</p>
