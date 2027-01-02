---
title: "MKDoc::XML::Tagger(3)"
name: "mkdoc-xml-tagger"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mkdoc-xml-tagger/"
description: "MKDoc::XML::Tagger – Adds XML markup to XML / XHTML content."
---

<p>MKDoc::XML::Tagger – Adds XML markup to XML / XHTML content.</p> <h2>SYNOPSIS</h2>
<pre><code>  use MKDoc::XML::Tagger;
  print MKDoc::XML::Tagger-&gt;process_data (
      "&lt;p&gt;Hello, World!&lt;/p&gt;",
      { _expr =&gt; 'World', _tag =&gt; 'strong', class =&gt; 'superFort' }
  );</code></pre><p>Should print:</p><pre><code>  &lt;p&gt;Hello, &lt;strong class="superFort"&gt;World&lt;/strong&gt;!&lt;/p&gt;</code></pre><h2>SUMMARY</h2>
<p>MKDoc::XML::Tagger is a class which lets you specify a set of tag and attributes associated with expressions which you want to mark up. This module will then stuff any XML you send out with the extra expressions.</p>
<p>For example, let's say that you have a document which has the term 'Microsoft Windows' several times in it. You could wish to surround any instance of the term with a &lt;trademark&gt; tag. MKDoc::XML::Tagger lets you do exactly that.</p>
<p>In MKDoc, this is used so that editors can enter hyperlinks separately from the content. It allows them to enter content without having to worry about the annoying &lt;a href=&quot;...&quot;&gt; syntax. It also has the added benefit from preventing bad information architecture such as the 'click here' syndrome.</p>
<p>We also have plans to use it for automatically linking glossary words, abbreviation tags, etc.</p>
<p>MKDoc::XML::Tagger is also probably a very good tool if you are building some kind of Wiki system in which you want expressions to be automagically hyperlinked.</p> <h2>DISCLAIMER</h2>
<p><b>This module does low level XML manipulation. It will somehow parse even broken XML</b> <b>and try to do something with it. Do not use it unless you know what you're doing.</b></p> <h2>API</h2>
<p>The API is very simple.</p> <h3>my $result = MKDoc::XML::Tagger-&gt;process_data ($xml, @expressions);</h3>
<p>Tags $xml with the @expressions list.</p>
<p>Each element of @expressions is a hash reference looking like this:</p>

<pre>  {
      _expr      =&gt; 'Some Expression',
      _tag       =&gt; 'foo',
      attribute1 =&gt; 'bar'
      attribute2 =&gt; 'baz'
  }
</pre>
<p>Which will try to turn anything which looks like:</p>

<pre>  Some Expression
  sOmE ExPrEssIoN
  (etcetera)
</pre>
<p>Into:</p>

<pre>  &lt;foo attr1=&quot;bar&quot; attr2=&quot;baz&quot;&gt;Some Expression&lt;/foo&gt;
  &lt;foo attr1=&quot;bar&quot; attr2=&quot;baz&quot;&gt;sOmE ExPrEssIoN&lt;/foo&gt;
  &lt;foo attr1=&quot;bar&quot; attr2=&quot;baz&quot;&gt;(etcetera)&lt;/foo&gt;
</pre>
<p>You can have multiple expressions, in which case longest expressions are processed first.</p> <h3>my $result = MKDoc::XML::Tagger-&gt;process_file ('some/file.xml', @expressions);</h3>
<p>Same as <b>process_data()</b>, except it takes its data from 'some/file.xml'.</p> <h2>NOTES</h2>
<p>MKDoc::XML::Tagger does not really parse the XML file you're giving to it nor does it care if the XML is well-formed or not. It uses MKDoc::XML::Tokenizer to turn the XML / XHTML file into a series of MKDoc::XML::Token objects and strictly operates on a list of tokens.</p>
<p>For this same reason MKDoc::XML::Tagger does not support namespaces.</p> <h2>AUTHOR</h2>
<p>Copyright 2003 - MKDoc Holdings Ltd.</p>
<p>Author: Jean-Michel Hiver</p>
<p>This module is free software and is distributed under the same license as Perl itself. Use it at your own risk.</p> <h2>SEE ALSO</h2>
<p>MKDoc::XML::Tokenizer MKDoc::XML::Token</p>
