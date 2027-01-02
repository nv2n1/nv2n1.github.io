---
title: "XML::Feed::Entry(3)"
name: "xml-feed-entry"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-feed-entry/"
description: "XML::Feed::Entry – Entry/item in a syndication feed"
---

<p>XML::Feed::Entry – Entry/item in a syndication feed</p> <h2>SYNOPSIS</h2>
<pre><code>    ## $feed is an XML::Feed object.
    for my $entry ($feed-&gt;entries) {
        print $entry-&gt;title, "\n", $entry-&gt;summary, "\n\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p><i>XML::Feed::Entry</i> represents an entry/item in an XML::Feed syndication feed.</p> <h2>USAGE</h2> <h3>XML::Feed::Entry-&gt;new($format)</h3>
<p>Creates a new <i>XML::Feed::Entry</i> object in the format <i>$format</i><i></i>, which should be either <i>RSS</i> or <i>Atom</i>.</p> <h3>$entry-&gt;convert($format)</h3>
<p>Converts the <i>XML::Feed::Entry</i> object into the <i>$format</i><i></i> format, and returns the new object.</p> <h3>$entry-&gt;title([ $title ])</h3>
<p>The title of the entry.</p> <h3>$entry-&gt;base([ $base ])</h3>
<p>The url base of the entry.</p> <h3>$entry-&gt;link([ $uri ])</h3>
<p>The permalink of the entry, in most cases, except in cases where it points instead to an offsite URI referenced in the entry.</p> <h3>$entry-&gt;content([ $content ])</h3>
<p>An XML::Feed::Content object representing the full entry body, or as much as is available in the feed.</p>
<p>In RSS feeds, this method will look first for &lt;http://purl.org/rss/1.0/modules/content/#encoded&gt; and &lt;http://www.w3.org/1999/xhtml#body&gt; elements, then fall back to a <i>&lt;description&gt;</i> element.</p> <h3>$entry-&gt;summary([ $summary ])</h3>
<p>An XML::Feed::Content object representing a short summary of the entry. Possibly.</p>
<p>Since RSS feeds do not have the idea of a summary separate from the entry body, this may not always be what you want. If the entry contains both a <i>&lt;description&gt;</i> element <b>and</b> another element typically used for the full content of the entry--either <i>http://www.w3.org/1999/xhtml/body</i> or &lt;http://purl.org/rss/1.0/modules/content/#encoded&gt;--we treat that as the summary. Otherwise, we assume that there isn't a summary, and return an XML::Feed::Content object with an empty string in the <i>body</i>.</p> <h3>$entry-&gt;category([ $category ])</h3>
<p>The category in which the entry was posted.</p>
<p>Returns a list of categories if called in array context or the first category if called in scalar context.</p>
<p><b>WARNING</b> It's possible this API might change to have an <i>add_category</i> instead.</p> <h3>$entry-&gt;tags([ $tag ])</h3>
<p>A synonym (alias) for <i>category</i>;</p> <h3>$entry-&gt;author([ $author ])</h3>
<p>The name or email address of the person who posted the entry.</p> <h3>$entry-&gt;id([ $id ])</h3>
<p>The unique ID of the entry.</p> <h3>$entry-&gt;issued([ $issued ])</h3>
<p>A <i>DateTime</i> object representing the date and time at which the entry was posted.</p>
<p>If present, <i>$issued</i><i></i> should be a <i>DateTime</i> object.</p> <h3>$entry-&gt;modified([ $modified ])</h3>
<p>A <i>DateTime</i> object representing the last-modified date of the entry.</p>
<p>If present, <i>$modified</i><i></i> should be a <i>DateTime</i> object.</p> <h3>$entry-&gt;wrap</h3>
<p>Take an entry in its native format and turn it into an <i>XML::Feed::Entry</i> object.</p> <h3>$entry-&gt;unwrap</h3>
<p>Take an <i>XML::Feed::Entry</i> object and turn it into its native format.</p> <h2>AUTHOR &amp; COPYRIGHT</h2>
<p>Please see the <i>XML::Feed</i> manpage for author, copyright, and license information.</p>
