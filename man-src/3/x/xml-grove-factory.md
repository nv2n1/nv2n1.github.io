---
title: "XML::Grove::Factory(3)"
name: "xml-grove-factory"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-grove-factory/"
description: "XML::Grove::Factory – simplify creation of XML::Grove objects"
---

<p>XML::Grove::Factory – simplify creation of XML::Grove objects</p> <h2>SYNOPSIS</h2>
<pre><code> use XML::Grove::Factory;
 ### An object that creates Grove objects directly
 my $gf = XML::Grove::Factory-&gt;grove_factory;
 $grove = $gf-&gt;document( CONTENTS );
 $element = $gf-&gt;element( $name, { ATTRIBUTES }, CONTENTS );
 $pi = $gf-&gt;pi( $target, $data );
 $comment = $gf-&gt;comment( $data );
 ### An object that creates elements by method name
 my $ef = XML::Grove::Factory-&gt;element_factory();
 $element = $ef-&gt;NAME( { ATTRIBUTES }, CONTENTS);
 ### Similar to `element_factory', but creates functions in the
 ### current package
 XML::Grove::Factory-&gt;element_functions( PREFIX, ELEMENTS );
 $element = NAME( { ATTRIBUTES }, CONTENTS );</code></pre><h2>DESCRIPTION</h2>
<p>&quot;XML::Grove::Factory&quot; provides objects or defines functions that let you simply and quickly create the most commonly used XML::Grove objects. &quot;XML::Grove::Factory&quot; supports three types of object creation. The first type is to create raw XML::Grove objects. The second type creates XML elements by element name. The third type is like the second, but defines local functions for you to call instead of using an object, which might save typing in some cases.</p>
<p>The three types of factories can be mixed. For example, you can use local functions for all element names that don't conflict with your own sub names or contain special characters, and then use a `&quot;grove_factory()&quot;' object for those elements that do conflict.</p>
<p>In the examples that follow, each example is creating an XML instance similar to the following, assuming it's pretty printed:</p>

<pre>    &lt;?xml version=&quot;1.0&quot;?&gt;
    &lt;HTML&gt;
      &lt;HEAD&gt;
        &lt;TITLE&gt;Some Title&lt;/TITLE&gt;
      &lt;/HEAD&gt;
      &lt;BODY bgcolor=&quot;#FFFFFF&quot;&gt;
        &lt;P&gt;A paragraph.&lt;/P&gt;
      &lt;/BODY&gt;
    &lt;/HTML&gt;
</pre> <h2>GROVE FACTORY</h2>
<dl> 
<dt>$gf = XML::Grove::Factory-&gt;<b>grove_factory()</b></dt> 
<dd>Creates a new grove factory object that creates raw XML::Grove objects.</dd> 
<dt>$gf-&gt;document( <i>CONTENTS</i> );</dt> 
<dd>Creates an XML::Grove::Document object. <i>CONTENTS</i> may contain processing instructions, strings containing only whitespace characters, and a single element object (but note that there is no checking). Strings are converted to XML::Grove::Characters objects.</dd> 
<dt>$gf-&gt;element($name, <i>CONTENTS</i>);</dt> 
 
<dt>$gf-&gt;element($name, { <i>ATTRIBUTES</i> }, <i>CONTENTS</i>);</dt> 
<dd>Creates an XML::Grove::Element object with the name `$name'. If the argument following `$name' is an anonymous hash, <i>ATTRIBUTES</i>, then they will be copied to the elements attributes. <i>CONTENTS</i> will be stored in the element's content (note that there is no validity checking). Strings in <i>CONTENTS</i> are converted to XML::Grove::Characters objects.</dd> 
<dt>$gf-&gt;pi( <i>TARGET</i>, <i>DATA</i>)</dt> 
 
<dt>$gf-&gt;pi( <i>DATA</i> )</dt> 
<dd>Create an XML::Grove::PI object with <i>TARGET</i> and <i>DATA</i>.</dd> 
<dt>$gf-&gt;comment( <i>DATA</i> )</dt> 
<dd>Create an XML::Grove::Comment object with <i>DATA</i>.</dd>
</dl> <h3>GROVE FACTORY EXAMPLE</h3>
<pre> use XML::Grove::Factory;
 $gf = XML::Grove::Factory-&gt;grove_factory;
 $element = 
   $gf-&gt;element('HTML',
     $gf-&gt;element('HEAD',
       $gf-&gt;element('TITLE', 'Some Title')),
     $gf-&gt;element('BODY', { bgcolor =&gt; '#FFFFFF' },
       $gf-&gt;element('P', 'A paragraph.')));
</pre> <h2>ELEMENT FACTORY</h2>
<dl> 
<dt>$ef = XML::Grove::Factory-&gt;<b>element_factory()</b></dt> 
<dd>Creates a new element factory object for creating elements. `&quot;element_factory()&quot;' objects work by creating an element for any name used to call the object.</dd> 
<dt>$ef-&gt;<i>NAME</i>( <i>CONTENTS</i> )</dt> 
 
<dt>$ef-&gt;<i>NAME</i>( { <i>ATTRIBUTES</i> }, <i>CONTENTS</i>)</dt> 
<dd>Creates an XML::Grove::Element object with the given <i>NAME</i>, <i>ATTRIBUTES</i>, and <i>CONTENTS</i>. The hash containing <i>ATTRIBUTES</i> is optional if this element doesn't need attributes. Strings in <i>CONTENTS</i> are converted to XML::Grove::Characters objects.</dd>
</dl> <h3>ELEMENT FACTORY EXAMPLE</h3>
<pre> use XML::Grove::Factory;
 $ef = XML::Grove::Factory-&gt;element_factory();
 $element =
   $ef-&gt;HTML(
     $ef-&gt;HEAD(
       $ef-&gt;TITLE('Some Title')),
     $ef-&gt;BODY({ bgcolor =&gt; '#FFFFFF' },
       $ef-&gt;P('A paragraph.')));
</pre> <h2>ELEMENT FUNCTIONS</h2>
<dl> 
<dt>XML::Grove::Factory-&gt;element_functions (PREFIX, ELEMENTS)</dt> 
<dd>Creates functions in the current package for creating elements with the names provided in the list <i>ELEMENTS</i>. <i>PREFIX</i> will be prepended to every function name, or <i>PREFIX</i> can be an empty string ('') if you're confident that there won't be any conflicts with functions in your package.</dd> 
<dt><i>NAME</i>( <i>CONTENTS</i> )</dt> 
 
<dt><i>NAME</i>( { <i>ATTRIBUTES</i> }, <i>CONTENTS</i> )</dt> 
 
<dt><i>PREFIX</i><i>NAME</i>( <i>CONTENTS</i> )</dt> 
 
<dt><i>PREFIX</i><i>NAME</i>( { <i>ATTRIBUTES</i> }, <i>CONTENTS</i> )</dt> 
<dd>Functions created for `&quot;<i>NAME</i>&quot;' or `&quot;<i>PREFIX</i><i>NAME</i>&quot;' can be called to create XML::Grove::Element objects with the given <i>NAME</i>, <i>ATTRIBUTES</i>, and <i>CONTENT</i>. The hash containing <i>ATTRIBUTES</i> is optional if this element doesn't need attributes. Strings in <i>CONTENT</i> are converted to XML::Grove::Characters objects.</dd>
</dl> <h3>ELEMENT FACTORY EXAMPLE</h3>
<pre> use XML::Grove::Factory;
 XML::Grove::Factory-&gt;element_functions('', qw{ HTML HEAD TITLE BODY P });
 $element =
   HTML(
     HEAD(
       TITLE('Some Title')),
     BODY({ bgcolor =&gt; '#FFFFFF' },
       P('A paragraph.')));
</pre> <h2>AUTHOR</h2>
<p>Ken MacLeod, ken@bitsko.slc.ut.us</p>
<p>Inspired by the HTML::AsSubs module by Gisle Aas.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>XML::Grove</b>(3).</p>
<p>Extensible Markup Language (XML) &lt;http://www.w3c.org/XML&gt;</p>
