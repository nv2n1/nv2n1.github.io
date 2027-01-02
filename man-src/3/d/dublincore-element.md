---
title: "DublinCore::Element(3)"
name: "dublincore-element"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dublincore-element/"
description: "DublinCore::Element – Class for representing a Dublin Core element"
---

<p>DublinCore::Element – Class for representing a Dublin Core element</p> <h2>SYNOPSIS</h2>
<pre><code>    my $element = DublinCore::Element-&gt;new( \%info );
    print "content:   ", $element-&gt;content(), "\n";
    print "qualifier: ", $element-&gt;qualifier(), "\n";
    print "language:  ", $element-&gt;language(), "\n";
    print "scheme:    ", $element-&gt;scheme(), "\n";</code></pre><h2>DESCRIPTION</h2>
<p>DublinCore::Record methods such as <b>element()</b>, <b>elements()</b>, <b>title()</b>, etc return DublinCore::Element objects as their result. These can be queried further to extract an elements content, qualifier, language, and schema. For a definition of these attributes please see RFC 2731 and &lt;http://www.dublincore.org&gt;.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>The constructor. Take a hashref of input arguments.</p> <h3><b>content()</b></h3>
<p>Gets and sets the content of the element.</p>

<pre>    ## extract the element
    my $title = $record-&gt;element( 'title' );
    print $title-&gt;content();
    ## or you can chain them together
    print $record-&gt;element( 'title' )-&gt;content();
</pre> <h3><b>qualifier()</b></h3>
<p>Gets and sets the qualifier used by the element.</p> <h3><b>language()</b></h3>
<p>Gets and sets the language of the content in element.</p> <h3><b>scheme()</b></h3>
<p>Gets and sets the scheme used by the element.</p> <h3><b>name()</b></h3>
<p>Gets and sets the element name (title, creator, date, etc).</p> <h3><b>is_empty()</b></h3>
<p>Gets and sets the &quot;empty&quot; status of an element. This is useful when using DublinCore::Record's <b>element()</b> method.</p>
<p>To see if the record has an creator elements:</p>

<pre>    if( $record-&gt;element( 'creator' )-&gt;is_empty ) {
        # no creators
    }
</pre> <h3><b>set()</b></h3>
<p>This function overrides the default <b>set()</b> behavior in order to remove the is_empty flag.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>DublinCore::Record</dd>
</dl> <h2>AUTHOR</h2>
<ul> <li>Ed Summers &lt;ehs@pobox.com&gt;</li> <li>Brian Cassidy &lt;bricas@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2007 by Ed Summers, Brian Cassidy</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
