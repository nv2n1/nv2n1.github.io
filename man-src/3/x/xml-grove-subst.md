---
title: "XML::Grove::Subst(3)"
name: "xml-grove-subst"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-grove-subst/"
description: "XML::Grove::Subst – substitute values into a template"
---

<p>XML::Grove::Subst – substitute values into a template</p> <h2>SYNOPSIS</h2>
<pre><code> use XML::Grove::Subst;
 # Using subst method on XML::Grove::Document or XML::Grove::Element:
 $new_grove = $source_grove-&gt;subst( ARGS );
 $new_grove = $source_grove-&gt;subst_hash( ARG );
 # Using an XML::Grove::Subst instance:
 $subster = XML::Grove::Subst-&gt;new();
 $new_grove = $subster-&gt;subst( $source_grove, ARGS );
 $new_grove = $subster-&gt;subst_hash( $source_grove, ARG );</code></pre><h2>DESCRIPTION</h2>
<p>&quot;XML::Grove::Subst&quot; implements XML templates. &quot;XML::Grove::Subst&quot; traverses through a source grove replacing all elements with names `&quot;SUB:XXX&quot;' or `&quot;SUB:key&quot;' with their corresponding values from ARGS (a list) or ARG (a hash), repsectively.</p> <h2>METHODS</h2>
<dl> 
<dt>$grove_obj-&gt;subst( <i>ARGS</i> ) =item $subster-&gt;subst( $grove_obj, <i>ARGS</i> )</dt> 
<dd>Search for `&quot;SUB:<i>XXX</i>&quot;' elements, where <i>XXX</i> is an array index, and replace the element with the value from <i>ARGS</i>, a list of values. The return value is a new grove with the substitutions applied.</dd> 
<dt>$grove_obj-&gt;subst_hash( <i>ARG</i> ) =item $subster-&gt;subst_hash( $grove_obj, <i>ARG</i> )</dt> 
<dd>Search for `&quot;SUB:key&quot;' elements and replace the element with the value from <i>ARG</i>, a hash of values. The hash key is taken from the `&quot;key&quot;' attribute of the `&quot;SUB:key&quot;' element, for example, `&quot;&lt;SUB:key key='foo'&gt;&quot;'. The return value is a new grove with the substitutions applied.</dd>
</dl> <h2>EXAMPLE</h2>
<p>The following template, in a file `&quot;template.xml&quot;', could be used for a simple parts database conversion to HTML:</p>

<pre>    &lt;html&gt;
      &lt;head&gt;
        &lt;title&gt;&lt;SUB:key key='Name'&gt;&lt;/title&gt;
      &lt;/head&gt;
      &lt;body&gt;
        &lt;h1&gt;&lt;SUB:key key='Name'&gt;&lt;/title&gt;
        &lt;p&gt;Information for part number &lt;SUB:key key='Number'&gt;:&lt;/p&gt;
        &lt;SUB:key key='Description'&gt;
      &lt;/body&gt;
    &lt;/html&gt;
</pre>
<p>To use this template you would first parse it and convert it to a grove, and then use `&quot;subst_hash()&quot;' every time you needed a new page:</p>

<pre>    use XML::Parser::PerlSAX;
    use XML::Grove;
    use XML::Grove::Builder;
    use XML::Grove::Subst;
    use XML::Grove::PerlSAX;
    use XML::Handler::XMLWriter;
    # Load the template
    $b = XML::Grove::Builder-&gt;new();
    $p = XML::Parser::PerlSAX-&gt;new( Handler = $b );
    $source_grove = $p-&gt;parse( Source =&gt; { SystemId =&gt; 'template.xml' } );
    # Apply the substitutions
    $new_grove = $source_grove-&gt;subst_hash( { Name =&gt; 'Acme DCX-2000 Filter',
                                              Number =&gt; 'N4728',
                                              Description =&gt; 'The Best' } );
    # Write the new grove to standard output
    $w = XML::Handler::XMLWriter-&gt;new();
    $wp = XML::Grove::PerlSAX-&gt;new( Handler =&gt; $w );
    $wp-&gt;parse( Source =&gt; { Grove =&gt; $new_grove } );
</pre> <h2>AUTHOR</h2>
<p>Ken MacLeod, ken@bitsko.slc.ut.us</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>XML::Grove</b>(3)</p>
<p>Extensible Markup Language (XML) &lt;http://www.w3c.org/XML&gt;</p>
