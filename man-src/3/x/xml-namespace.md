---
title: "XML::Namespace(3)"
name: "xml-namespace"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-namespace/"
description: "XML::Namespace – Simple support for XML Namespaces"
---

<p>XML::Namespace – Simple support for XML Namespaces</p> <h2>SYNOPSIS</h2>
<pre><code> Example 1: using XML::Namespace objects
    use XML::Namespace;
    my $xsd = XML::Namespace-&gt;new('http://www.w3.org/2001/XMLSchema#');
    # explicit access via the uri() method
    print $xsd-&gt;uri();           # http://www.w3.org/2001/XMLSchema#
    print $xsd-&gt;uri('integer');  # http://www.w3.org/2001/XMLSchema#integer
    # implicit access through AUTOLOAD method
    print $xsd-&gt;integer;         # http://www.w3.org/2001/XMLSchema#integer
 Example 2: importing XML::Namespace objects
    use XML::Namespace
        xsd =&gt; 'http://www.w3.org/2001/XMLSchema#',
        rdf =&gt; 'http://www.w3.org/1999/02/22-rdf-syntax-ns#';
    # xsd and rdf are imported subroutines that return
    # XML::Namespace objects which can be used as above
    print xsd-&gt;uri('integer');   # http://www.w3.org/2001/XMLSchema#integer
    print xsd-&gt;integer;          # http://www.w3.org/2001/XMLSchema#integer</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a simple object for representing XML Namespaces in Perl. It provides little more than some syntactic sugar for your Perl programs, saving you the bother of typing lots of long-winded URIs. It was inspired by the Class::RDF::NS module distributed as part of Class::RDF.</p> <h3>Using XML::Namespace Objects</h3>
<p>First load the XML::Namespace module.</p>

<pre>    use XML::Namespace;
</pre>
<p>Then create an XML::Namespace object.</p>

<pre>    my $xsd = XML::Namespace-&gt;new('http://www.w3.org/2001/XMLSchema#');
</pre>
<p>Then use the <b>uri()</b> method to return an absolute URI from a relative path.</p>

<pre>    print $xsd-&gt;uri('integer'); # http://www.w3.org/2001/XMLSchema#integer
</pre>
<p>Alternately, use the AUTOLOAD method to map method calls to the <b>uri()</b> method.</p>

<pre>    print $xsd-&gt;integer;        # http://www.w3.org/2001/XMLSchema#integer
</pre> <h3>Importing XML::Namespace Objects</h3>
<p>When you &quot;use&quot; the XML::Namespace module, you can specify a list of namespace definitions.</p>

<pre>    use XML::Namespace
        xsd =&gt; 'http://www.w3.org/2001/XMLSchema#',
        rdf =&gt; 'http://www.w3.org/1999/02/22-rdf-syntax-ns#';
</pre>
<p>This defines the &quot;xsd&quot; and &quot;rdf&quot; subroutines and exports them into the calling package. The subroutines simply return XML::Namespace objects initialised with the relevant namespace URIs.</p>

<pre>    print xsd-&gt;uri('integer');  # http://www.w3.org/2001/XMLSchema#integer
    print xsd-&gt;integer;         # http://www.w3.org/2001/XMLSchema#integer
</pre> <h3>Overloaded Stringification Method</h3>
<p>The XML::Namespace module overloads the stringification operator to return the namespace URI.</p>

<pre>    my $xsd = XML::Namespace-&gt;new('http://www.w3.org/2001/XMLSchema#');
    print $xsd;           # http://www.w3.org/2001/XMLSchema#
</pre> <h2>METHODS</h2> <h3>new($uri)</h3>
<p>Constructor method which creates a new XML::Namespace object. It expects a single argument denoting the URI that the namespace is to represent.</p>

<pre>    use XML::Namespace;
    my $xsd = XML::Namespace-&gt;new('http://www.w3.org/2001/XMLSchema#');
</pre> <h3>uri($path)</h3>
<p>When called without arguments, this method returns the URI of the namespace object, as defined by the argument passed to the <b>new()</b> constructor method.</p>

<pre>    $xsd-&gt;uri();          # http://www.w3.org/2001/XMLSchema#
</pre>
<p>An argument can be passed to indicate a path relative to the namespace URI. The method returns a simple concatenation of the namespace URI and the relative path argument.</p>

<pre>    $xsd-&gt;uri('integer'); # http://www.w3.org/2001/XMLSchema#integer
</pre> <h3>import($name,$uri,$name,$uri,...)</h3>
<p>This method is provided to work with the Exporter mechanism. It expects a list of &quot;($name, $uri)&quot; pairs as arguments. It creates XML::Namespace objects and accessor subroutines that are then exported to the caller's package.</p>
<p>Although not intended for manual invocation, there's nothing to stop you from doing it.</p>

<pre>    use XML::Namespace;
    XML::Namespace-&gt;import( xsd =&gt; 'http://www.w3.org/2001/XMLSchema#' );
    xsd()-&gt;integer;   # http://www.w3.org/2001/XMLSchema#integer
</pre>
<p>Note that the parentheses are required when accessing this subroutine.</p>

<pre>    xsd()-&gt;integer;     # Good 
    xsd-&gt;integer;       # Bad
</pre>
<p>Unlike those that are defined automatically by the Importer, Perl doesn't know anything about these subroutines at compile time. Without the parentheses, Perl will think you're trying to call the &quot;integer&quot; method on an unknown &quot;xsd&quot; package and you'll see an error like:</p>

<pre>    Can't locate object method &quot;integer&quot; via package &quot;xsd&quot;
</pre>
<p>That's why it's better to define your namespaces when you load the XML::Namespace module.</p>

<pre>    use XML::Namespace
        xsd =&gt; 'http://www.w3.org/2001/XMLSchema#';
    xsd-&gt;integer;       # Good
</pre> <h3>AUTOLOAD</h3>
<p>The module defines an AUTOLOAD method that maps all other method calls to the <b>uri()</b> method. Thus, the following return the same value.</p>

<pre>    $xsd-&gt;uri('integer'); # http://www.w3.org/2001/XMLSchema#integer
    $xsd-&gt;integer;        # http://www.w3.org/2001/XMLSchema#integer
</pre> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;mailto:abw@cpan.org&gt;</p> <h2>VERSION</h2>
<p>This is version 0.02 of XML::Namespace.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2005 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>The Class::RDF::NS module, distributed as part of Class::RDF, provided the inspiration for the module. XML::Namespace essentially does the same thing, albeit in a slightly different way. It's also available as a stand-alone module for use in places unrelated to RDF.</p>
<p>The XML::NamespaceFactory module also implements similar functionality to XML::Namespace, but instead uses the JClark notation (e.g. &quot;{http://foo.org/ns/}title&quot;).</p>
