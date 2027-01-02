---
title: "XML::Atom::Feed(3)"
name: "xml-atom-feed"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-atom-feed/"
description: "XML::Atom::Feed – Atom feed"
---

<p>XML::Atom::Feed – Atom feed</p> <h2>SYNOPSIS</h2>
<pre><code>    use XML::Atom::Feed;
    use XML::Atom::Entry;
    my $feed = XML::Atom::Feed-&gt;new;
    $feed-&gt;title('My Weblog');
    $feed-&gt;id('tag:example.com,2006:feed-id');
    my $entry = XML::Atom::Entry-&gt;new;
    $entry-&gt;title('First Post');
    $entry-&gt;id('tag:example.com,2006:entry-id');
    $entry-&gt;content('Post Body');
    $feed-&gt;add_entry($entry);
    $feed-&gt;add_entry($entry, { mode =&gt; 'insert' });
    my @entries = $feed-&gt;entries;
    my $xml = $feed-&gt;as_xml;
    ## Get a list of the &lt;link rel="..." /&gt; tags in the feed.
    my $links = $feed-&gt;link;
    ## Find all of the Atom feeds on a given page, using auto-discovery.
    my @uris = XML::Atom::Feed-&gt;find_feeds('http://www.example.com/');
    ## Use auto-discovery to load the first Atom feed on a given page.
    my $feed = XML::Atom::Feed-&gt;new(URI-&gt;new('http://www.example.com/'));</code></pre><h2>USAGE</h2> <h3>XML::Atom::Feed-&gt;new([ $stream ])</h3>
<p>Creates a new feed object, and if <i></i><i>$stream</i><i></i> is supplied, fills it with the data specified by <i></i><i>$stream</i><i></i>.</p>
<p>Automatically handles autodiscovery if <i></i><i>$stream</i><i></i> is a URI (see below).</p>
<p>Returns the new <i>XML::Atom::Feed</i> object. On failure, returns &quot;undef&quot;.</p>
<p><i></i><i>$stream</i><i></i> can be any one of the following:</p>
<ul> <li>Reference to a scalar <p>This is treated as the XML body of the feed.</p> </li> <li>Scalar <p>This is treated as the name of a file containing the feed XML.</p> </li> <li>Filehandle <p>This is treated as an open filehandle from which the feed XML can be read.</p> </li> <li>URI object <p>This is treated as a URI, and the feed XML will be retrieved from the URI.</p> <p>If the content type returned from fetching the content at URI is <i>text/html</i>, this method will automatically try to perform auto-discovery by looking for a <i>&lt;link&gt;</i> tag describing the feed URL. If such a URL is found, the feed XML will be automatically retrieved.</p> <p>If the URI is already of a feed, no auto-discovery is necessary, and the feed XML will be retrieved and parsed as normal.</p> </li>
</ul> <h3>XML::Atom::Feed-&gt;find_feeds($uri)</h3>
<p>Given a URI <i></i><i>$uri</i><i></i>, use auto-discovery to find all of the Atom feeds linked from that page (using <i>&lt;link&gt;</i> tags).</p>
<p>Returns a list of feed URIs.</p> <h3>$feed-&gt;link</h3>
<p>If called in scalar context, returns an <i>XML::Atom::Link</i> object corresponding to the first <i>&lt;link&gt;</i> tag found in the feed.</p>
<p>If called in list context, returns a list of <i>XML::Atom::Link</i> objects corresponding to all of the <i>&lt;link&gt;</i> tags found in the feed.</p> <h3>$feed-&gt;add_link($link)</h3>
<p>Adds the link <i></i><i>$link</i><i></i>, which must be an <i>XML::Atom::Link</i> object, to the feed as a new <i>&lt;link&gt;</i> tag. For example:</p>

<pre>    my $link = XML::Atom::Link-&gt;new;
    $link-&gt;type('text/html');
    $link-&gt;rel('alternate');
    $link-&gt;href('http://www.example.com/');
    $feed-&gt;add_link($link);
</pre> <h3>$feed-&gt;add_entry($entry)</h3>
<p>Adds the entry <i></i><i>$entry</i><i></i>, which must be an <i>XML::Atom::Entry</i> object, to the feed. If you want to add an entry before existent entries, you can pass optional hash reference containing &quot;mode&quot; value set to &quot;insert&quot;.</p>

<pre>  $feed-&gt;add_entry($entry, { mode =&gt; 'insert' });
</pre> <h3>$feed-&gt;entries</h3>
<p>Returns list of XML::Atom::Entry objects contained in the feed.</p> <h3>$feed-&gt;language</h3>
<p>Returns the language of the feed, from <i>xml:lang</i>.</p> <h3>$feed-&gt;author([ $author ])</h3>
<p>Returns an <i>XML::Atom::Person</i> object representing the author of the entry, or &quot;undef&quot; if there is no author information present.</p>
<p>If <i></i><i>$author</i><i></i> is supplied, it should be an <i>XML::Atom::Person</i> object representing the author. For example:</p>

<pre>    my $author = XML::Atom::Person-&gt;new;
    $author-&gt;name('Foo Bar');
    $author-&gt;email('foo@bar.com');
    $feed-&gt;author($author);
</pre> <h3>$feed-&gt;id([ $id ])</h3>
<p>Returns an id for the feed. If <i></i><i>$id</i><i></i> is supplied, set the id. When generating the new feed, it is your responsibility to generate unique ID for the feed and set to XML::Atom::Feed object. You can use <i>http</i> permalink, <i>tag</i> URI scheme or <i>urn:uuid</i> for handy.</p> <h2>UNICODE FLAGS</h2>
<p>By default, XML::Atom takes off all the Unicode flag from the feed content. For example,</p>

<pre>  my $title = $feed-&gt;title;
</pre>
<p>the variable $title contains UTF-8 bytes without Unicode flag set, even if the feed title contains some multibyte characters.</p>
<p>If you don't like this behaviour and wants to handle everything as Unicode characters (rather than UTF-8 bytes), set $XML::Atom::ForceUnicode flag to 1.</p>

<pre>  $XML::Atom::ForceUnicode = 1;
</pre>
<p>then all the data returned from XML::Atom::Feed object and XML::Atom::Entry object etc., will have Unicode flag set.</p>
<p>The only exception will be &quot;$entry-&gt;content-&gt;body&quot;, if content type is not text/* (e.g. image/gif). In that case, the content body is still binary data, without Unicode flag set.</p> <h2>CREATING ATOM 1.0 FEEDS</h2>
<p>By default, XML::Atom::Feed and other classes (Entry, Link and Content) will create entities using Atom 0.3 namespaces. In order to create 1.0 feed and entry elements, you can set <i>Version</i> as a parameter, like:</p>

<pre>  $feed = XML::Atom::Feed-&gt;new(Version =&gt; 1.0);
  $entry = XML::Atom::Entry-&gt;new(Version =&gt; 1.0);
</pre>
<p>Setting those Version to every element would be sometimes painful. In that case, you can override the default version number by setting $XML::Atom::DefaultVersion global variable to &quot;1.0&quot;.</p>

<pre>  use XML::Atom;
  $XML::Atom::DefaultVersion = &quot;1.0&quot;;
  my $feed = XML::Atom::Feed-&gt;new;
  $feed-&gt;title(&quot;blah&quot;);
  my $entry = XML::Atom::Entry-&gt;new;
  $feed-&gt;add_entry($entry);
  $feed-&gt;version; # 1.0
</pre> <h2>AUTHOR &amp; COPYRIGHT</h2>
<p>Please see the <i>XML::Atom</i> manpage for author, copyright, and license information.</p>
