---
title: "XML::Feed::Enclosure(3)"
name: "xml-feed-enclosure"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-feed-enclosure/"
description: "XML::Feed::Enclosure – Wrapper for enclosure objects"
---

<p>XML::Feed::Enclosure – Wrapper for enclosure objects</p> <h2>SYNOPSIS</h2>
<pre><code>    my ($enclosure) = $entry-&gt;enclosure;
    print $enclosure-&gt;type;</code></pre><h2>DESCRIPTION</h2>
<p><i>XML::Feed::Enclosure</i> represents a content object in an <i>XML::Feed::Entry</i> entry in a syndication feed.</p> <h2>USAGE</h2> <h3>wrap</h3>
<p>Take params and turn them into a <i>XML::Feed::Enclosure</i> object.</p> <h3>new</h3>
<p>A synonym for <i>wrap</i>.</p> <h3>$enclosure-&gt;url</h3>
<p>The url of the object.</p> <h3>$enclosure-&gt;type</h3>
<p>The MIME type of the item referred to in <i>url</i>.</p> <h3>$enclosure-&gt;length</h3>
<p>The length of object referred to in <i>url</i></p> <h2>AUTHOR &amp; COPYRIGHT</h2>
<p>Please see the <i>XML::Feed</i> manpage for author, copyright, and license information.</p>
