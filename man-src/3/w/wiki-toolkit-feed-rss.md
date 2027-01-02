---
title: "Wiki::Toolkit::Feed::RSS(3)"
name: "wiki-toolkit-feed-rss"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wiki-toolkit-feed-rss/"
description: "Wiki::Toolkit::Feed::RSS – This is an alternative access to the recent changes of a Wiki::Toolkit wiki."
---

<pre>  Wiki::Toolkit::Feed::RSS - Output RecentChanges RSS for Wiki::Toolkit.
</pre> <h2>DESCRIPTION</h2>
<p>This is an alternative access to the recent changes of a Wiki::Toolkit wiki. It outputs RSS as described by the ModWiki proposal at &lt;http://www.usemod.com/cgi-bin/mb.pl?ModWiki&gt;</p> <h2>SYNOPSIS</h2>
<pre><code>  use Wiki::Toolkit;
  use Wiki::Toolkit::Feed::RSS;
  my $wiki = CGI::Wiki-&gt;new( ... );  # See perldoc Wiki::Toolkit
  # Set up the RSS feeder with the mandatory arguments - see
  # C&lt;new()&gt; below for more, optional, arguments.
  my $rss = Wiki::Toolkit::Feed::RSS-&gt;new(
    wiki                =&gt; $wiki,
    site_name           =&gt; 'My Wiki',
    site_url            =&gt; 'http://example.com/',
    make_node_url       =&gt; sub
                           {
                             my ($node_name, $version) = @_;
                             return 'http://example.com/?id=' . uri_escape($node_name) . ';version=' . uri_escape($version);
                           },
    html_equiv_link     =&gt; 'http://example.com/?RecentChanges',
    encoding            =&gt; 'UTF-8'
  );
  print "Content-type: application/xml\n\n";
  print $rss-&gt;recent_changes;</code></pre><h2>METHODS</h2> <h3>&quot;new()&quot;</h3>
<pre>  my $rss = Wiki::Toolkit::Feed::RSS-&gt;new(
    # Mandatory arguments:
    wiki                 =&gt; $wiki,
    site_name            =&gt; 'My Wiki',
    site_url             =&gt; 'http://example.com/',
    make_node_url        =&gt; sub
                            {
                              my ($node_name, $version) = @_;
                              return 'http://example.com/?id=' . uri_escape($node_name) . ';version=' . uri_escape($version);
                            },
    html_equiv_link  =&gt; 'http://example.com/?RecentChanges',
    # Optional arguments:
    site_description     =&gt; 'My wiki about my stuff',
    interwiki_identifier =&gt; 'MyWiki',
    make_diff_url        =&gt; sub
                            {
                              my $node_name = shift;
                              return 'http://example.com/?diff=' . uri_escape($node_name)
                            },
    make_history_url     =&gt; sub
                            {
                              my $node_name = shift;
                              return 'http://example.com/?hist=' . uri_escape($node_name)
                            },
    software_name        =&gt; $your_software_name,     # e.g. &quot;CGI::Wiki&quot;
    software_version     =&gt; $your_software_version,  # e.g. &quot;0.73&quot;
    software_homepage    =&gt; $your_software_homepage, # e.g. &quot;http://search.cpan.org/dist/Wiki-Toolkit/&quot;
  );
</pre>
<p>&quot;wiki&quot; must be a Wiki::Toolkit object. &quot;make_node_url&quot;, and &quot;make_diff_url&quot; and &quot;make_history_url&quot;, if supplied, must be coderefs.</p>
<p>The mandatory arguments are:</p>
<ul> <li>wiki</li> <li>site_name</li> <li>site_url</li> <li>make_node_url</li> <li>html_equiv_link or recent_changes_link</li>
</ul>
<p>The three optional arguments</p>
<ul> <li>software_name</li> <li>software_version</li> <li>software_homepage</li>
</ul>
<p>are used to generate DOAP (Description Of A Project - see &lt;http://usefulinc.com/doap&gt;) metadata for the feed to show what generated it.</p>
<p>The optional argument</p>
<dl> 
<dt>•</dt> 
<dd>encoding</dd>
</dl>
<p>will be used to specify the character encoding in the feed. If not set, will default to the wiki store's encoding.</p> <h3>&quot;recent_changes()&quot;</h3>
<pre>  $wiki-&gt;write_node(
                     'About This Wiki',
                     'blah blah blah',
                         $checksum,
                         {
                           comment  =&gt; 'Stub page, please update!',
                           username =&gt; 'Fred',
                         }
  );
  print &quot;Content-type: application/xml\n\n&quot;;
  print $rss-&gt;recent_changes;
  # Or get something other than the default of the latest 15 changes.
  print $rss-&gt;recent_changes( items =&gt; 50 );
  print $rss-&gt;recent_changes( days =&gt; 7 );
  # Or ignore minor edits.
  print $rss-&gt;recent_changes( ignore_minor_edits =&gt; 1 );
  # Personalise your feed further - consider only changes
  # made by Fred to pages about bookshops.
  print $rss-&gt;recent_changes(
             filter_on_metadata =&gt; {
                         username =&gt; 'Fred',
                         category =&gt; 'Bookshops',
                       },
              );
</pre>
<p>If using &quot;filter_on_metadata&quot;, note that only changes satisfying <i>all</i> criteria will be returned.</p>
<p><b>Note:</b> Many of the fields emitted by the RSS generator are taken from the node metadata. The form of this metadata is <i>not</i> mandated by Wiki::Toolkit. Your wiki application should make sure to store some or all of the following metadata when calling &quot;write_node&quot;:</p>
<dl> 
<dt><b>comment</b> - a brief comment summarising the edit that has just been made; will be used in the RDF description for this item. Defaults to the empty string.</dt> 
 
<dt><b>username</b> - an identifier for the person who made the edit; will be used as the Dublin Core contributor for this item, and also in the RDF description. Defaults to the empty string.</dt> 
 
<dt><b>host</b> - the hostname or IP address of the computer used to make the edit; if no username is supplied then this will be used as the Dublin Core contributor for this item. Defaults to the empty string.</dt> 
 
<dt><b>major_change</b> - true if the edit was a major edit and false if it was a minor edit; used for the importance of the item. Defaults to true (ie if &quot;major_change&quot; was not defined or was explicitly stored as &quot;undef&quot;).</dt> 

</dl> <h3>&quot;feed_timestamp()&quot;</h3>
<pre>  print $rss-&gt;feed_timestamp();
</pre>
<p>Returns the timestamp of the feed in POSIX::strftime style (&quot;Tue, 29 Feb 2000 12:34:56 GMT&quot;), which is equivalent to the timestamp of the most recent item in the feed. Takes the same arguments as <b>recent_changes()</b>. You will most likely need this to print a Last-Modified HTTP header so user-agents can determine whether they need to reload the feed or not.</p> <h3>&quot;generate_node_list_feed&quot;</h3>
<p>Generate and return an RSS feed for a list of nodes</p> <h3>&quot;generate_node_name_distance_feed&quot;</h3>
<p>Generate a very cut down rss feed, based just on the nodes, their locations (if given), and their distance from a reference location (if given).</p>
<p>Typically used on search feeds.</p> <h3>&quot;feed_timestamp&quot;</h3>
<p>Generate the timestamp for the RSS, based on the newest node (if available). Will return a timestamp for now if no node dates are available</p> <h3>&quot;parse_feed_timestamp&quot;</h3>
<p>Take a feed_timestamp and return a Time::Piece object.</p> <h2>SEE ALSO</h2>
<ul> <li>Wiki::Toolkit</li> <li>&lt;http://web.resource.org/rss/1.0/spec&gt;</li> <li>&lt;http://www.usemod.com/cgi-bin/mb.pl?ModWiki&gt;</li>
</ul> <h2>MAINTAINER</h2>
<p>The Wiki::Toolkit project. Originally by Kake Pugh &lt;kake@earth.li&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2003-4 Kake Pugh. Copyright 2005 Earle Martin. Copyright 2006-2009 the Wiki::Toolkit team</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>THANKS</h2>
<p>The members of the Semantic Web Interest Group channel on irc.freenode.net, #swig, were very useful in the development of this module.</p>
