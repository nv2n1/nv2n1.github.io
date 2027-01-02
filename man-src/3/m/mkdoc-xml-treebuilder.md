---
title: "MKDoc::XML::TreeBuilder(3)"
name: "mkdoc-xml-treebuilder"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mkdoc-xml-treebuilder/"
description: "MKDoc::XML::TreeBuilder – Builds a parsed tree from XML data"
---

<p>MKDoc::XML::TreeBuilder – Builds a parsed tree from XML data</p> <h2>SYNOPSIS</h2>
<pre><code>  my @top_nodes = MKDoc::XML::TreeBuilder-&gt;process_data ($some_xml);</code></pre><h2>SUMMARY</h2>
<p>MKDoc::XML::TreeBuilder uses MKDoc::XML::Tokenizer to turn XML data into a parsed tree. Basically it smells like an XML parser, looks like an XML parser, and awfully overlaps with XML parsers.</p>
<p>But it's not an XML parser.</p>
<p>XML parsers are required to die if the XML data is not well formed. MKDoc::XML::TreeBuilder doesn't give a rip: it'll parse whatever as long as it's good enough for it to parse.</p>
<p>XML parsers expand entities. MKDoc::XML::TreeBuilder doesn't. At least not yet.</p>
<p>XML parsers generally support namespaces. MKDoc::XML::TreeBuilder doesn't - and probably won't.</p> <h2>DISCLAIMER</h2>
<p><b>This module does low level XML manipulation. It will somehow parse even broken XML</b> <b>and try to do something with it. Do not use it unless you know what you're doing.</b></p> <h2>API</h2> <h3>my @top_nodes = MKDoc::XML::Tokenizer-&gt;process_data ($some_xml);</h3>
<p>Returns all the top nodes of the $some_xml parsed tree.</p>
<p>Although the XML spec says that there can be only one top element in an XML file, you have to take two things into account:</p>
<p>1. Pseudo-elements such as XML declarations, processing instructions, and comments.</p>
<p>2. MKDoc::XML::TreeBuilder is not an XML parser, it's not its job to care about the XML specification, so having multiple top elements is just fine.</p> <h3>my $tokens = MKDoc::XML::Tokenizer-&gt;process_data ('/some/file.xml');</h3>
<p>Same as MKDoc::XML::TreeBuilder-&gt;process_data ($some_xml), except that it reads $some_xml from '/some/file.xml'.</p> <h2>Returned parsed tree - data structure</h2>
<p>I have tried to make MKDoc::XML::TreeBuilder look enormously like HTML::TreeBuilder. So most of this section is stolen and slightly adapted from the HTML::Element man page.</p>
<p>START PLAGIARISM HERE</p>
<p>It may occur to you to wonder what exactly a &quot;tree&quot; is, and how it's represented in memory. Consider this HTML document:</p>

<pre>  &lt;html lang='en-US'&gt;
    &lt;head&gt;
      &lt;title&gt;Stuff&lt;/title&gt;
      &lt;meta name='author' content='Jojo' /&gt;
    &lt;/head&gt;
    &lt;body&gt;
     &lt;h1&gt;I like potatoes!&lt;/h1&gt;
    &lt;/body&gt;
  &lt;/html&gt;
</pre>
<p>Building a syntax tree out of it makes a tree-structure in memory that could be diagrammed as:</p>

<pre>                     html (lang='en-US')
                      / \
                    /     \
                  /         \
                head        body
               /\               \
             /    \               \
           /        \               \
         title     meta              h1
          |       (name='author',     |
       &quot;Stuff&quot;    content='Jojo')    &quot;I like potatoes&quot;
</pre>
<p>This is the traditional way to diagram a tree, with the &quot;root&quot; at the top, and it's this kind of diagram that people have in mind when they say, for example, that &quot;the meta element is under the head element instead of under the body element&quot;. (The same is also said with &quot;inside&quot; instead of &quot;under&quot; -- the use of &quot;inside&quot; makes more sense when you're looking at the HTML source.)</p>
<p>Another way to represent the above tree is with indenting:</p>

<pre>  html (attributes: lang='en-US')
    head
      title
        &quot;Stuff&quot;
      meta (attributes: name='author' content='Jojo')
    body
      h1
        &quot;I like potatoes&quot;
</pre>
<p>Incidentally, diagramming with indenting works much better for very large trees, and is easier for a program to generate. The $tree-&gt;dump method uses indentation just that way.</p>
<p>However you diagram the tree, it's stored the same in memory -- it's a network of objects, each of which has attributes like so:</p>

<pre>  element #1:  _tag: 'html'
               _parent: none
               _content: [element #2, element #5]
               lang: 'en-US'
  element #2:  _tag: 'head'
               _parent: element #1
               _content: [element #3, element #4]
  element #3:  _tag: 'title'
               _parent: element #2
               _content: [text segment &quot;Stuff&quot;]
  element #4   _tag: 'meta'
               _parent: element #2
               _content: none
               name: author
               content: Jojo
  element #5   _tag: 'body'
               _parent: element #1
               _content: [element #6]
  element #6   _tag: 'h1'
               _parent: element #5
               _content: [text segment &quot;I like potatoes&quot;]
</pre>
<p>The &quot;treeness&quot; of the tree-structure that these elements comprise is not an aspect of any particular object, but is emergent from the relatedness attributes (_parent and _content) of these element-objects and from how you use them to get from element to element.</p>
<p>STOP PLAGIARISM HERE</p>
<p>This is pretty much the kind of data structure MKDoc::XML::TreeBuilder returns. More information on different nodes and their type is available in MKDoc::XML::Token.</p> <h2>NOTES</h2>
<p>Did I mention that MKDoc::XML::TreeBuilder is NOT an XML parser?</p> <h2>AUTHOR</h2>
<p>Copyright 2003 - MKDoc Holdings Ltd.</p>
<p>Author: Jean-Michel Hiver</p>
<p>This module is free software and is distributed under the same license as Perl itself. Use it at your own risk.</p> <h2>SEE ALSO</h2>
<p>MKDoc::XML::Token MKDoc::XML::Tokenizer</p>
