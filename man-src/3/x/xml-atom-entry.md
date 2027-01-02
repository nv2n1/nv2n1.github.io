---
title: "XML::Atom::Entry(3)"
name: "xml-atom-entry"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-atom-entry/"
description: "XML::Atom::Entry – Atom entry"
---

<p>XML::Atom::Entry – Atom entry</p> <h2>SYNOPSIS</h2>
<pre><code>    use XML::Atom::Entry;
    my $entry = XML::Atom::Entry-&gt;new;
    $entry-&gt;title('My Post');
    $entry-&gt;content('The content of my post.');
    my $xml = $entry-&gt;as_xml;
    my $dc = XML::Atom::Namespace-&gt;new(dc =&gt; 'http://purl.org/dc/elements/1.1/');
    $entry-&gt;set($dc, 'subject', 'Food &amp; Drink');</code></pre><h2>USAGE</h2> <h3>XML::Atom::Entry-&gt;new([ $stream ])</h3>
<p>Creates a new entry object, and if <i></i><i>$stream</i><i></i> is supplied, fills it with the data specified by <i></i><i>$stream</i><i></i>.</p>
<p>Automatically handles autodiscovery if <i></i><i>$stream</i><i></i> is a URI (see below).</p>
<p>Returns the new <i>XML::Atom::Entry</i> object. On failure, returns &quot;undef&quot;.</p>
<p><i></i><i>$stream</i><i></i> can be any one of the following:</p>
<ul> <li>Reference to a scalar <p>This is treated as the XML body of the entry.</p> </li> <li>Scalar <p>This is treated as the name of a file containing the entry XML.</p> </li> <li>Filehandle <p>This is treated as an open filehandle from which the entry XML can be read.</p> </li>
</ul> <h3>$entry-&gt;content([ $content ])</h3>
<p>Returns the content of the entry. If <i></i><i>$content</i><i></i> is given, sets the content of the entry. Automatically handles all necessary escaping.</p> <h3>$entry-&gt;author([ $author ])</h3>
<p>Returns an <i>XML::Atom::Person</i> object representing the author of the entry, or &quot;undef&quot; if there is no author information present.</p>
<p>If <i></i><i>$author</i><i></i> is supplied, it should be an <i>XML::Atom::Person</i> object representing the author. For example:</p>

<pre>    my $author = XML::Atom::Person-&gt;new;
    $author-&gt;name('Foo Bar');
    $author-&gt;email('foo@bar.com');
    $entry-&gt;author($author);
</pre> <h3>$entry-&gt;link</h3>
<p>If called in scalar context, returns an <i>XML::Atom::Link</i> object corresponding to the first <i>&lt;link&gt;</i> tag found in the entry.</p>
<p>If called in list context, returns a list of <i>XML::Atom::Link</i> objects corresponding to all of the <i>&lt;link&gt;</i> tags found in the entry.</p> <h3>$entry-&gt;add_link($link)</h3>
<p>Adds the link <i></i><i>$link</i><i></i>, which must be an <i>XML::Atom::Link</i> object, to the entry as a new <i>&lt;link&gt;</i> tag. For example:</p>

<pre>    my $link = XML::Atom::Link-&gt;new;
    $link-&gt;type('text/html');
    $link-&gt;rel('alternate');
    $link-&gt;href('http://www.example.com/2003/12/post.html');
    $entry-&gt;add_link($link);
</pre> <h3>$entry-&gt;get($ns, $element)</h3>
<p>Given an <i>XML::Atom::Namespace</i> element <i></i><i>$ns</i><i></i> and an element name <i></i><i>$element</i><i></i>, retrieves the value for the element in that namespace.</p>
<p>This is useful for retrieving the value of elements not in the main Atom namespace, like categories. For example:</p>

<pre>    my $dc = XML::Atom::Namespace-&gt;new(dc =&gt; 'http://purl.org/dc/elements/1.1/');
    my $subj = $entry-&gt;get($dc, 'subject');
</pre> <h3>$entry-&gt;getlist($ns, $element)</h3>
<p>Just like <i></i><i>$entry</i><i>-&gt;get</i>, but if there are multiple instances of the element <i></i><i>$element</i><i></i> in the namespace <i></i><i>$ns</i><i></i>, returns all of them. <i>get</i> will return only the first.</p> <h2>AUTHOR &amp; COPYRIGHT</h2>
<p>Please see the <i>XML::Atom</i> manpage for author, copyright, and license information.</p>
