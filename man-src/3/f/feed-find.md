---
title: "Feed::Find(3)"
name: "feed-find"
section: "3"
letter: "f"
url: "/docs/linux/man/3-feed-find/"
description: "Feed::Find – Syndication feed auto-discovery"
---

<p>Feed::Find – Syndication feed auto-discovery</p> <h2>SYNOPSIS</h2>
<pre><code>    use Feed::Find;
    my @feeds = Feed::Find-&gt;find('http://example.com/');</code></pre><h2>DESCRIPTION</h2>
<p><i>Feed::Find</i> implements feed auto-discovery for finding syndication feeds, given a URI. It (currently) passes all of the auto-discovery tests at <i>http://diveintomark.org/tests/client/autodiscovery/</i>.</p>
<p><i>Feed::Find</i> will discover the following feed formats:</p>
<ul> <li>RSS 0.91</li> <li>RSS 1.0</li> <li>RSS 2.0</li> <li>Atom</li>
</ul> <h2>USAGE</h2> <h3>Feed::Find-&gt;find($uri)</h3>
<p>Given a URI <i></i><i>$uri</i><i></i>, use a variety of techniques to find the feeds associated with that page. If <i></i><i>$uri</i><i></i> itself points to a feed (i.e., if the <i>Content-Type</i> of the response is a recognized feed type), returns <i></i><i>$uri</i><i></i>.</p>
<p>Returns a list of feed URIs.</p>
<p>The following techniques are used:</p>
<dl> 
<dt>1. <i>&lt;link&gt;</i> tag auto-discovery</dt> 
<dd>If the page contains any <i>&lt;link&gt;</i> tags in the <i>&lt;head&gt;</i> section, these tags are examined for recognized feed content types. The following content types are treated as feeds: <i>application/x.atom+xml</i>, <i>application/atom+xml</i>, <i>application/xml</i>, <i>text/xml</i>, <i>application/rss+xml</i>, and <i>application/rdf+xml</i>.</dd> 
<dt>2. Scanning <i>&lt;a&gt;</i> tags</dt> 
<dd>If the page does not contain any known <i>&lt;link&gt;</i> tags, the page is then scanned for <i>&lt;a&gt;</i> tags for links to URIs with certain file extensions. The following extensions are treated as feeds: <i>.rss</i>, <i>.xml</i>, and <i>.rdf</i>. <p>Note that this technique is employed <b>only</b> if the first technique returns no results.</p> </dd>
</dl> <h3>Feed::Find-&gt;find_in_html(\$html [, $base_uri ])</h3>
<p>Given a reference to a string <i></i><i>$html</i><i></i> containing an HTML page, uses the same techniques as described above in <i>find</i> to find the feeds associated with that page.</p>
<p>If you know the URI of the page, you should provide it in <i></i><i>$base_uri</i><i></i>, so that relative links can be properly made absolute. <i>Feed::Find</i> will attempt to determine the correct base URI, but unless that URI is specified in the HTML itself (in a &quot;&lt;meta&gt;&quot; tag), you'll need to supply it yourself.</p>
<p>Returns a list of feed URIs.</p> <h2>LICENSE</h2>
<p><i>Feed::Find</i> is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR &amp; COPYRIGHT</h2>
<p>Except where otherwise noted, <i>Feed::Find</i> is Copyright 2004 Benjamin Trott, ben+cpan@stupidfool.org. All rights reserved.</p>
