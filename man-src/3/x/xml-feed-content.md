---
title: "XML::Feed::Content(3)"
name: "xml-feed-content"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-feed-content/"
description: "XML::Feed::Content – Wrapper for content objects"
---

<p>XML::Feed::Content – Wrapper for content objects</p> <h2>SYNOPSIS</h2>
<pre><code>    my $content = $entry-&gt;content;
    print $content-&gt;body;</code></pre><h2>DESCRIPTION</h2>
<p><i>XML::Feed::Content</i> represents a content object in an <i>XML::Feed::Entry</i> entry in a syndication feed. This could be a <i>&lt;description&gt;</i> element in an RSS feed, a <i>&lt;content&gt;</i> element in an Atom feed, etc. In other words, any element where knowing both the actual data and the <b>type</b> of data is useful.</p> <h2>USAGE</h2> <h3>wrap</h3>
<p>Take params and turn them into a <i>XML::Feed::Content</i> object.</p> <h3>new</h3>
<p>A synonym for <i>wrap</i>.</p> <h3>$content-&gt;body</h3>
<p>The actual data.</p> <h3>$content-&gt;type</h3>
<p>The MIME type of the content in <i>body</i>.</p>
<p>This is really only useful in Atom feeds, because RSS feeds do not specify the type of content included in an entry. In RSS feeds, generally the MIME type defaults to <i>text/html</i>.</p> <h3>$content-&gt;base</h3>
<p>The url base of the content.</p> <h2>AUTHOR &amp; COPYRIGHT</h2>
<p>Please see the <i>XML::Feed</i> manpage for author, copyright, and license information.</p>
