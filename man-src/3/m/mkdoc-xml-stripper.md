---
title: "MKDoc::XML::Stripper(3)"
name: "mkdoc-xml-stripper"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mkdoc-xml-stripper/"
description: "MKDoc::XML::Stripper – Remove unwanted XML / XHTML tags and attributes"
---

<p>MKDoc::XML::Stripper – Remove unwanted XML / XHTML tags and attributes</p> <h2>SYNOPSIS</h2>
<pre><code>  use MKDoc::XML::Stripper;
  my $stripper = new MKDoc::XML::Stripper;
  $stripper-&gt;allow (qw /p class id/);
  my $ugly = '&lt;p class="para" style="color:red"&gt;Hello, &lt;strong&gt;World&lt;/strong&gt;!&lt;/p&gt;';
  my $neat = $stripper-&gt;process_data ($ugly);
  print $neat;</code></pre><p>Should print:</p><pre><code>  &lt;p class="para"&gt;Hello, World!&lt;/p&gt;</code></pre><h2>SUMMARY</h2>
<p>MKDoc::XML::Stripper is a class which lets you specify a set of tags and attributes which you want to allow, and then cheekily strip any XML of unwanted tags and attributes.</p>
<p>In MKDoc, this is used so that editors use structural XHTML rather than presentational tags, i.e. strip anything which looks like a &lt;font&gt; tag, a 'style' attribute or other tags which would break separation of structure from content.</p> <h2>DISCLAIMER</h2>
<p><b>This module does low level XML manipulation. It will somehow parse even broken XML</b> <b>and try to do something with it. Do not use it unless you know what you're doing.</b></p> <h2>API</h2> <h3>my $stripper = MKDoc::XML::Stripper-&gt;<b>new()</b></h3>
<p>Instantiates a new MKDoc::XML::Stripper object.</p> <h3>$stripper-&gt;load_def ($def_name);</h3>
<p>Loads a definition located somewhere in @INC under MKDoc/XML/Stripper.</p>
<p>Available definitions are:</p>
<dl> 
<dt>xhtml10frameset</dt> 
 
<dt>xhtml10strict</dt> 
 
<dt>xhtml10transitional</dt> 
 
<dt>mkdoc16 - MKDoc 1.6. XHTML structural markup</dt> 

</dl>
<p>You can also load your own definition file, for instance:</p>

<pre>  $stripper-&gt;load_def ('my_def.txt');
</pre>
<p>Definitions are simple text files as follows:</p>

<pre>  # allow p with 'class' and id
  p class
  p id
  # allow more stuff
  td class
  td id
  td style  
  # etc...
</pre> <h3>$stripper-&gt;allow ($tag, @attributes)</h3>
<p>Allows &quot;&lt;$tag&gt;&quot; to appear in the stripped XML. Additionally, allows @attributes to appear as attributes of &lt;$tag&gt;, so for instance:</p>

<pre>  $stripper-&gt;allow ('p', 'class', 'id');
</pre>
<p>Will allow the following:</p>

<pre>  &lt;p&gt;
  &lt;p class=&quot;foo&quot;&gt;
  &lt;p id=&quot;bar&quot;&gt;
  &lt;p class=&quot;foo&quot; id=&quot;bar&quot;&gt;
</pre>
<p>However any extra attributes will be stripped, i.e.</p>

<pre>  &lt;p class=&quot;foo&quot; id=&quot;bar&quot; style=&quot;font-color: red&quot;&gt;
</pre>
<p>Will be rewritten as</p>

<pre>  &lt;p class=&quot;foo&quot; id=&quot;bar&quot;&gt;
</pre> <h3>$stripper-&gt;disallow ($tag)</h3>
<p>Explicitly disallows a tag and all its associated attributes. By default everything is disallowed.</p> <h3>$stripper-&gt;process_data ($some_xml);</h3>
<p>Strips $some_xml according to the rules that were given with the <b>allow()</b> and <b>disallow()</b> methods and returns the result. Does not modify $some_xml in place.</p> <h3>$stripper-&gt;process_file ('/an/xml/file.xml');</h3>
<p>Strips '/an/xml/file.xml' according to the rules that were given with the <b>allow()</b> and <b>disallow()</b> methods and returns the result. Does not modify '/an/xml/file.xml' in place.</p> <h2>NOTES</h2>
<p>MKDoc::XML::Stripper does not really parse the XML file you're giving to it nor does it care if the XML is well-formed or not. It uses MKDoc::XML::Tokenizer to turn the XML / XHTML file into a series of MKDoc::XML::Token objects and strictly operates on a list of tokens.</p>
<p>For this same reason MKDoc::XML::Stripper does not support namespaces.</p> <h2>AUTHOR</h2>
<p>Copyright 2003 - MKDoc Holdings Ltd.</p>
<p>Author: Jean-Michel Hiver</p>
<p>This module is free software and is distributed under the same license as Perl itself. Use it at your own risk.</p> <h2>SEE ALSO</h2>
<p>MKDoc::XML::Tokenizer MKDoc::XML::Token</p>
