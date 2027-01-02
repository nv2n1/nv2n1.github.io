---
title: "DublinCore::Record(3)"
name: "dublincore-record"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dublincore-record/"
description: "DublinCore::Record – Container for Dublin Core metadata elements"
---

<p>DublinCore::Record – Container for Dublin Core metadata elements</p> <h2>SYNOPSIS</h2>
<pre><code>    use DublinCore::Record;
    
    my $record = DublinCore::Record-&gt;new();
    
    # later ...
    # print the title
    print $record-&gt;element( 'title' )-&gt;content;
    ## list context will retrieve all of a particular element 
    foreach my $element ( $record-&gt;element( 'Creator' ) ) {
        print "creator: ", $element-&gt;content(), "\n";
    }
    ## qualified dublin core
    my $creation = $record-&gt;element( 'Date.created' )-&gt;content();</code></pre><h2>DESCRIPTION</h2>
<p>DublinCore::Record is an abstract class for manipulating DublinCore metadata. The Dublin Core is a small set of metadata elements for describing information resources. For more information on embedding DublinCore in HTML see RFC 2731 &lt;http://www.ietf.org/rfc/rfc2731&gt; or &lt;http://www.dublincore.org/documents/dces/&gt;</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>The constructor. Takes no arguments.</p>

<pre>    $record = DublinCore::Record-&gt;new();
</pre> <h3>add( @elements )</h3>
<p>Adds valid DublinCore::Element objects to the record.</p> <h3>remove( @elements )</h3>
<p>Removes valid DublinCore::Element object from the record.</p> <h3><b>element()</b></h3>
<p>This method will return a relevant DublinCore::Element object. When called in a scalar context <b>element()</b> will return the first relevant element found, and when called in a list context it will return all the relevant elements (since Dublin Core elements are repeatable).</p>

<pre>    ## retrieve first title element
    my $element = $record-&gt;element( 'Title' );
    my $title = $element-&gt;content();
    
    ## shorthand object chaining to extract element content
    my $title = $record-&gt;element( 'Title' )-&gt;content();
    
    ## retrieve all creator elements
    @creators = $record-&gt;element( 'Creator' );
</pre>
<p>You can also retrieve qualified elements in a similar fashion.</p>

<pre>    my $date = $record-&gt;element( 'Date.created' )-&gt;content();
</pre>
<p>In order to fascilitate chaining <b>element()</b> will return an empty DublinCore::Element object when the requested element does not exist. You can check if you're getting an empty empty back by using the <b>is_empty()</b> method.</p>

<pre>    if( $record-&gt;element( 'title' )-&gt;is_empty ) {
        # no title
    }
</pre> <h3><b>elements()</b></h3>
<p>Returns all the Dublin Core elements found as DublinCore::Element objects which you can then manipulate further.</p>

<pre>    foreach my $element ( $record-&gt;elements() ) {
        print &quot;name=&quot;, $element-&gt;name(), &quot;\n&quot;;
        print &quot;content=&quot;, $element-&gt;content(), &quot;\n&quot;;
    }
</pre> <h3><b>title()</b></h3>
<p>Returns a DublinCore::Element object for the title element. You can then retrieve content, qualifier, scheme, lang attributes like so.</p>

<pre>    my $title = $record-&gt;title();
    print &quot;content:   &quot;, $title-&gt;content(), &quot;\n&quot;;
    print &quot;qualifier: &quot;, $title-&gt;qualifier(), &quot;\n&quot;;
    print &quot;scheme:    &quot;, $title-&gt;scheme(), &quot;\n&quot;;
    print &quot;language:  &quot;, $title-&gt;language(), &quot;\n&quot;;
</pre>
<p>Since there can be multiple instances of a particular element type (title, creator, subject, etc) you can retrieve multiple title elements by calling <b>title()</b> in a list context.</p>

<pre>    my @titles = $record-&gt;title();
    foreach my $title ( @titles ) {
        print &quot;title: &quot;, $title-&gt;content(), &quot;\n&quot;;
    }
</pre> <h3><b>creator()</b></h3>
<p>Retrieve creator information in the same manner as <b>title()</b>.</p> <h3><b>subject()</b></h3>
<p>Retrieve subject information in the same manner as <b>title()</b>.</p> <h3><b>description()</b></h3>
<p>Retrieve description information in the same manner as <b>title()</b>.</p> <h3><b>publisher()</b></h3>
<p>Retrieve publisher information in the same manner as <b>title()</b>.</p> <h3><b>contributor()</b></h3>
<p>Retrieve contributor information in the same manner as <b>title()</b>.</p> <h3><b>date()</b></h3>
<p>Retrieve date information in the same manner as <b>title()</b>.</p> <h3><b>type()</b></h3>
<p>Retrieve type information in the same manner as <b>title()</b>.</p> <h3><b>format()</b></h3>
<p>Retrieve format information in the same manner as <b>title()</b>.</p> <h3><b>identifier()</b></h3>
<p>Retrieve identifier information in the same manner as <b>title()</b>.</p> <h3><b>source()</b></h3>
<p>Retrieve source information in the same manner as <b>title()</b>.</p> <h3><b>language()</b></h3>
<p>Retrieve language information in the same manner as <b>title()</b>.</p> <h3><b>relation()</b></h3>
<p>Retrieve relation information in the same manner as <b>title()</b>.</p> <h3><b>coverage()</b></h3>
<p>Retrieve coverage information in the same manner as <b>title()</b>.</p> <h3><b>rights()</b></h3>
<p>Retrieve rights information in the same manner as <b>title()</b>.</p> <h2>SEE ALSO</h2>
<ul> <li>DublinCore::Element</li> <li>Dublin Core &lt;http://www.dublincore.org/&gt;</li> <li>RFC 2731 &lt;http://www.ietf.org/rfc/rfc2731&gt;</li> <li>perl4lib &lt;http://www.rice.edu/perl4lib&gt;</li>
</ul> <h2>AUTHOR</h2>
<ul> <li>Ed Summers &lt;ehs@pobox.com&gt;</li> <li>Brian Cassidy &lt;bricas@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2007 by Ed Summers, Brian Cassidy</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
