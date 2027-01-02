---
title: "XML::Feed(3)"
name: "xml-feed"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-feed/"
description: "XML::Feed – Syndication feed parser and auto-discovery"
---

<p>XML::Feed – Syndication feed parser and auto-discovery</p> <h2>SYNOPSIS</h2>
<pre><code>    use XML::Feed;
    my $feed = XML::Feed-&gt;parse(URI-&gt;new('http://example.com/atom.xml'))
        or die XML::Feed-&gt;errstr;
    print $feed-&gt;title, "\n";
    for my $entry ($feed-&gt;entries) {
    }
    ## Find all of the syndication feeds on a given page, using
    ## auto-discovery.
    my @feeds = XML::Feed-&gt;find_feeds('http://example.com/');</code></pre><h2>DESCRIPTION</h2>
<p><i>XML::Feed</i> is a syndication feed parser for both RSS and Atom feeds. It also implements feed auto-discovery for finding feeds, given a URI.</p>
<p><i>XML::Feed</i> supports the following syndication feed formats:</p>
<ul> <li>RSS 0.91</li> <li>RSS 1.0</li> <li>RSS 2.0</li> <li>Atom</li>
</ul>
<p>The goal of <i>XML::Feed</i> is to provide a unified API for parsing and using the various syndication formats. The different flavors of RSS and Atom handle data in different ways: date handling; summaries and content; escaping and quoting; etc. This module attempts to remove those differences by providing a wrapper around the formats and the classes implementing those formats (XML::RSS and XML::Atom::Feed). For example, dates are handled differently in each of the above formats. To provide a unified API for date handling, <i>XML::Feed</i> converts all date formats transparently into DateTime objects, which it then returns to the caller.</p> <h2>USAGE</h2> <h3>XML::Feed-&gt;new($format)</h3> <h3>XML::Feed-&gt;new($format, \%args)</h3>
<p>Creates a new empty <i>XML::Feed</i> object using the format <i>$format</i><i></i>.</p>

<pre>    $feed = XML::Feed-&gt;new('Atom');
    $feed = XML::Feed-&gt;new('RSS');
    $feed = XML::Feed-&gt;new('RSS', version =&gt; '0.91');
</pre>
<p>An optional hashref of arguments can be provided as the last parameter:</p>

<pre>    my $ua = LWP::UserAgent-&gt;new;
    $ua-&gt;timeout(30);
    $feed = XML::Feed-&gt;new('Atom', { useragent =&gt; $ua });
</pre>
<p>Currently supported arguments:</p>
<dl> 
<dt>•</dt> 
<dd>useragent <p>An LWP::UserAgent object (or subclass) to use for fetching feeds via URI. If not provided, a default UserAgent will be created when needed.</p> </dd>
</dl> <h3>XML::Feed-&gt;parse($stream)</h3> <h3>XML::Feed-&gt;parse($stream, \%args)</h3> <h3>XML::Feed-&gt;parse($stream, $format)</h3> <h3>XML::Feed-&gt;parse($stream, $format, \%args)</h3>
<p>Parses a syndication feed identified by <i>$stream</i><i></i> and returns an <i>XML::Feed</i> object. <i></i><i>$stream</i><i></i> can be any one of the following:</p>
<ul> <li>Scalar reference <p>A reference to string containing the XML body of the feed.</p> </li> <li>Filehandle <p>An open filehandle from which the feed XML will be read.</p> </li> <li>File name <p>The name of a file containing the feed XML.</p> </li> <li>URI object <p>A URI from which the feed XML will be retrieved.</p> </li>
</ul>
<p><i>$format</i><i></i> allows you to override format guessing.</p>
<p>An optional hashref of arguments can be provided as the last parameter:</p>

<pre>    my $ua = LWP::UserAgent-&gt;new;
    $ua-&gt;timeout(30);
    $feed = XML::Feed-&gt;parse('https://example.com/feed', { useragent =&gt; $ua });
</pre>
<p>Currently supported arguments:</p>
<dl> 
<dt>•</dt> 
<dd>useragent <p>An LWP::UserAgent object (or subclass) to use for fetching feeds via URI. If not provided, a default UserAgent will be created when needed.</p> </dd>
</dl> <h3>XML::Feed-&gt;get_file($filename)</h3>
<p>Gets a feed from a file.</p>
<p><i>CML::Feed-&gt;get_fh($fh)</i></p>
<p>Gets a feed from pre-opened filehandle.</p> <h3>XML::Feed-&gt;get_uri($uri)</h3>
<p>Gets a feed from a URI.</p> <h3>XML::Feed-&gt;find_feeds($uri)</h3>
<p>Given a URI <i>$uri</i><i></i>, use auto-discovery to find all of the feeds linked from that page (using <i>&lt;link&gt;</i> tags).</p>
<p>Returns a list of feed URIs.</p> <h3>XML::Feed-&gt;identify_format(\$xml)</h3>
<p>Given the xml of a feed return what format it is in, with &quot;Atom&quot; or &quot;RSS&quot; for all versions of RSS. Note that you pass in a scalar ref to the xml string.</p> <h3>$feed-&gt;convert($format)</h3>
<p>Converts the <i>XML::Feed</i> object into the <i>$format</i><i></i> format, and returns the new object.</p> <h3>$feed-&gt;splice($other_feed)</h3>
<p>Splices in all of the entries from the feed <i>$other_feed</i><i></i> into <i></i><i>$feed</i><i></i>, skipping posts that are already in <i></i><i>$feed</i><i></i>.</p> <h3>$feed-&gt;format</h3>
<p>Returns the format of the feed (&quot;Atom&quot;, or some version of &quot;RSS&quot;).</p> <h3>$feed-&gt;title([ $title ])</h3>
<p>The title of the feed/channel.</p> <h3>$feed-&gt;base([ $base ])</h3>
<p>The url base of the feed/channel.</p> <h3>$feed-&gt;link([ $uri ])</h3>
<p>The permalink of the feed/channel.</p> <h3>$feed-&gt;tagline([ $tagline ])</h3>
<p>The description or tagline of the feed/channel.</p> <h3>$feed-&gt;description([ $description ])</h3>
<p>Alias for <i>$feed</i><i>-&gt;tagline</i>.</p> <h3>$feed-&gt;author([ $author ])</h3>
<p>The author of the feed/channel.</p> <h3>$feed-&gt;language([ $language ])</h3>
<p>The language of the feed.</p> <h3>$feed-&gt;copyright([ $copyright ])</h3>
<p>The copyright notice of the feed.</p> <h3>$feed-&gt;modified([ $modified ])</h3>
<p>A <i>DateTime</i> object representing the last-modified date of the feed.</p>
<p>If present, <i>$modified</i><i></i> should be a <i>DateTime</i> object.</p> <h3>$feed-&gt;generator([ $generator ])</h3>
<p>The generator of the feed.</p> <h3>$feed-&gt;self_link ([ $uri ])</h3>
<p>The Atom Self-link of the feed:</p>
<p>&lt;http://validator.w3.org/feed/docs/warning/MissingAtomSelfLink.html&gt;</p>
<p>A string.</p> <h3>$feed-&gt;entries</h3>
<p>A list of the entries/items in the feed. Returns an array containing XML::Feed::Entry objects.</p> <h3>$feed-&gt;items</h3>
<p>A synonym (alias) for &quot;$feed-&gt;entries&quot;.</p> <h3>$feed-&gt;add_entry($entry)</h3>
<p>Adds an entry to the feed. <i>$entry</i><i></i> should be an XML::Feed::Entry object in the correct format for the feed.</p> <h3>$feed-&gt;as_xml</h3>
<p>Returns an XML representation of the feed, in the format determined by the current format of the <i>$feed</i><i></i> object.</p> <h3>$feed-&gt;useragent([ $ua ])</h3>
<p>Get or set the LWP::UserAgent object used for fetching feeds.</p>
<p>If called without arguments, returns the current UserAgent object, creating a default one if it doesn't exist.</p>
<p>If called with an LWP::UserAgent object (or subclass), sets it as the UserAgent for this feed.</p>

<pre>    my $ua = LWP::UserAgent-&gt;new;
    $ua-&gt;timeout(30);
    $feed-&gt;useragent($ua);
    
    # Later, retrieve it
    my $current_ua = $feed-&gt;useragent;
</pre> <h3>$feed-&gt;first_link ([ $uri ])</h3>
<p>The Atom First-link for feed paging and archiving (RFC 5005).</p>
<p>&lt;http://tools.ietf.org/html/rfc5005&gt;</p> <h3>$feed-&gt;last_link ([ $uri ])</h3>
<p>The Atom Last-link for feed paging and archiving.</p> <h3>$feed-&gt;next_link ([ $uri ])</h3>
<p>The Atom Next-link for feed paging and archiving.</p> <h3>$feed-&gt;previous_link ([ $uri ])</h3>
<p>The Atom Previous-link for feed paging and archiving.</p> <h3>$feed-&gt;current_link ([ $uri ])</h3>
<p>The Atom Current-link for feed paging and archiving.</p> <h3>$feed-&gt;next_archive_link ([ $uri ])</h3>
<p>The Atom Next-link for feed paging and archiving.</p> <h3>$feed-&gt;prev_archive_link ([ $uri ])</h3>
<p>The Atom Prev-Archive-link for feed paging and archiving.</p> <h2>PACKAGE VARIABLES</h2>
<dl> 
<dt>$XML::Feed::Format::RSS::PREFERRED_PARSER</dt> 
<dd>If you want to use another RSS parser class than XML::RSS (default), you can change the class by setting $PREFERRED_PARSER variable in the XML::Feed::Format::RSS package.  <pre>    $XML::Feed::Format::RSS::PREFERRED_PARSER = &quot;XML::RSS::LibXML&quot;;
    </pre> <p><b>Note:</b> this will only work for parsing feeds, not creating feeds.</p> <p><b>Note:</b> Only &quot;XML::RSS::LibXML&quot; version 0.3004 is known to work at the moment.</p> </dd> 
<dt>$XML::Feed::MULTIPLE_ENCLOSURES</dt> 
<dd>Although the RSS specification states that there can be at most one enclosure per item some feeds break this rule. <p>If this variable is set then &quot;XML::Feed&quot; captures all of them and makes them available as a list.</p> <p>Otherwise it returns the last enclosure parsed.</p> <p><b>Note:</b> &quot;XML::RSS&quot; version 1.44 is needed for this to work.</p> </dd>
</dl> <h2>VALID FEEDS</h2>
<p>For reference, this cgi script will create valid, albeit nonsensical feeds (according to &quot;http://feedvalidator.org&quot; anyway) for Atom 1.0 and RSS 0.90, 0.91, 1.0 and 2.0.</p>

<pre>    #!perl -w
    use strict;
    use CGI;
    use CGI::Carp qw(fatalsToBrowser);
    use DateTime;
    use XML::Feed;
    my $cgi  = CGI-&gt;new;
    my @args = ( $cgi-&gt;param('format') // &quot;Atom&quot; );
    push @args, ( version =&gt; $cgi-&gt;param('version') ) if $cgi-&gt;param('version');
    my $feed = XML::Feed-&gt;new(@args);
    $feed-&gt;id(&quot;http://&quot;.time.rand().&quot;/&quot;);
    $feed-&gt;title('Test Feed');
    $feed-&gt;link($cgi-&gt;url);
    $feed-&gt;self_link($cgi-&gt;url( -query =&gt; 1, -full =&gt; 1, -rewrite =&gt; 1) );
    $feed-&gt;modified(DateTime-&gt;now);
    my $entry = XML::Feed::Entry-&gt;new();
    $entry-&gt;id(&quot;http://&quot;.time.rand().&quot;/&quot;);
    $entry-&gt;link(&quot;http://example.com&quot;);
    $entry-&gt;title(&quot;Test entry&quot;);
    $entry-&gt;summary(&quot;Test summary&quot;);
    $entry-&gt;content(&quot;Foo&quot;);
    $entry-&gt;modified(DateTime-&gt;now);
    $entry-&gt;author('test@example.com (Testy McTesterson)');
    $feed-&gt;add_entry($entry);
    my $mime = (&quot;Atom&quot; eq $feed-&gt;format) ? &quot;application/atom+xml&quot; : &quot;application/rss+xml&quot;;
    print $cgi-&gt;header($mime);
    print $feed-&gt;as_xml;
</pre> <h2>LICENSE</h2>
<p><i>XML::Feed</i> is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR &amp; COPYRIGHT</h2>
<p>Except where otherwise noted, <i>XML::Feed</i> is Copyright 2004-2008 Six Apart. All rights reserved.</p> <h2>SUPPORT</h2>
<p>For support contact the XML::Feed mailing list - xml-feed@perlhacks.com.</p> <h2>SOURCE CODE</h2>
<p>The latest version of <i>XML::Feed</i> can be found at</p>

<pre>    http://github.com/davorg/XML-Feed
</pre>
