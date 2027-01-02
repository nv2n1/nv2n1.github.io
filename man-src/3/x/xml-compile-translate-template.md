---
title: "XML::Compile::Translate::Template(3)"
name: "xml-compile-translate-template"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-compile-translate-template/"
description: "XML::Compile::Translate::Template – create an XML or PERL example"
---

<p>XML::Compile::Translate::Template – create an XML or PERL example</p> <h2>INHERITANCE</h2>
<pre> XML::Compile::Translate::Template
   is a XML::Compile::Translate
</pre> <h2>SYNOPSIS</h2>
<pre><code> my $schema = XML::Compile::Schema-&gt;new(...);
 print $schema-&gt;template(XML  =&gt; $type, ...);
 print $schema-&gt;template(PERL =&gt; $type, ...);
 # script as wrapper for this module
 schema2example -f XML ...</code></pre><h2>DESCRIPTION</h2>
<p>The translator understands schemas, but does not encode that into actions. This module interprets the parse results of the translator, and creates a kind of abstract syntax tree from it, which can be used for documentational purposes. Then, it implements to ways to represent that knowledge: as an XML or a Perl example of the data-structure which the schema describes.</p>
<p>Extends &quot;DESCRIPTION&quot; in XML::Compile::Translate.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in XML::Compile::Translate.</p> <h2>DETAILS</h2>
<p>Extends &quot;DETAILS&quot; in XML::Compile::Translate.</p> <h3>Translator options</h3>
<p>Extends &quot;Translator options&quot; in XML::Compile::Translate.</p> <h3>Processing Wildcards</h3>
<p>Wildcards are not (yet) supported.</p> <h3>Schema hooks</h3>
<p>Hooks are implemented since version 0.82. They can be used to improve the template output.</p>
<p><i>hooks executed before the template is generated</i></p>
<p>None defined yet.</p>
<p><i>hooks executed as replacement</i></p>
<p>The predefined hook &quot;COLLAPSE&quot; can be used to remove the extensive listing of some elements. Usually used with a type of which you know the structure or which is repeated often.</p>
<p><i>hooks for post-processing, after the data is collected</i></p>
<p>None defined yet.</p> <h3>Typemaps</h3>
<p>Typemaps are currently only available to improve the PERL output.</p>
<p><i>Typemaps for PERL template output</i></p>
<p>You can pass &amp;function_name to indicate that the code reference with variable name $function_name will be called. Mind the change of &quot;&amp;&quot; into &quot;$&quot;.</p>
<p>When $object_name is provided, then that object is an interface object, which will be called for the indicated type.</p>
<p>In case class name (any bareword will do) is specified, it is shown as a call to the toXML() instance method call from some data object of the specified class.</p>
<p><b>. Example: typemaps with template</b></p>

<pre>  $schemas-&gt;template(PERL =&gt; $some_type, typemap =&gt;
    { $type1 =&gt; '&amp;myfunc'   # $myfunc-&gt;('WRITER', ...)
    , $type2 =&gt; '$interf'   # $interf-&gt;($object, ...)
    , $type3 =&gt; 'My::Class'
    });
</pre> <h2>SEE ALSO</h2>
<p>This module is part of XML-Compile distribution version 1.64, built on October 21, 2024. Website: <i>http://perl.overmeer.net/xml-compile/</i></p> <h2>LICENSE</h2>
<p>Copyrights 2006-2024 by [Mark Overmeer &lt;markov@cpan.org&gt;]. For other contributors see ChangeLog.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See <i>http://dev.perl.org/licenses/</i></p>
