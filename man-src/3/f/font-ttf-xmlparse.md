---
title: "Font::TTF::XMLparse(3)"
name: "font-ttf-xmlparse"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-ttf-xmlparse/"
description: "Font::TTF::XMLparse – provides support for XML parsing. Requires Expat module XML::Parser::Expat"
---

<p>Font::TTF::XMLparse – provides support for XML parsing. Requires Expat module XML::Parser::Expat</p> <h2>SYNOPSIS</h2>
<pre><code>    use Font::TTF::Font;
    use Font::TTF::XMLparse;
    $f = Font::TTF::Font-&gt;new;
    read_xml($f, $ARGV[0]);
    $f-&gt;out($ARGV[1]);</code></pre><h2>DESCRIPTION</h2>
<p>This module contains the support routines for parsing XML and generating the Truetype font structures as a result. The module has been separated from the rest of the package in order to reduce the dependency that this would bring, of the whole package on XML::Parser. This way, people without the XML::Parser can still use the rest of the package.</p>
<p>The package interacts with another package through the use of a context containing and element 'receiver' which is an object which can possibly receive one of the following messages:</p>
<dl> 
<dt>XML_start</dt> 
<dd>This message is called when an open tag occurs. It is called with the context, tag name and the attributes. The return value has no meaning.</dd> 
<dt>XML_end</dt> 
<dd>This messages is called when a close tag occurs. It is called with the context, tag name and attributes (held over from when the tag was opened). There are 3 possible return values from such a message:</dd>
</dl> <dl> 
<dt>undef</dt> 
<dd>This is the default return value indicating that default processing should occur in which either the current element on the tree, or the text of this element should be stored in the parent object.</dd> 
<dt>$context</dt> 
<dd>This magic value marks that the element should be deleted from the parent. Nothing is stored in the parent. (This rather than '' is used to allow 0 returns.)</dd> 
<dt>anything</dt> 
<dd>Anything else is taken as the element content to be stored in the parent.</dd>
</dl> <p>In addition, the context hash passed to these messages contains the following keys:</p>
<dl> 
<dt>xml</dt> 
<dd>This is the expat xml object. The context is also available as $context-&gt;{'xml'}{' mycontext'}. But that is a long winded way of not saying much!</dd> 
<dt>font</dt> 
<dd>This is the base object that was passed in for XML parsing.</dd> 
<dt>receiver</dt> 
<dd>This holds the current receiver of parsing events. It may be set in associated application to adjust which objects should receive messages when. It is also stored in the parsing stack to ensure that where an object changes it during XML_start, that that same object that received XML_start will receive the corresponding XML_end</dd> 
<dt>stack</dt> 
<dd>This is the parsing stack, used internally to hold the current receiver and attributes for each element open, as a complete hierarchy back to the root element.</dd> 
<dt>tree</dt> 
<dd>This element contains the storage tree corresponding to the parent of each element in the stack. The default action is to push undef onto this stack during XML_start and then to resolve this, either in the associated application (by changing $context-&gt;{'tree'}[-1]) or during XML_end of a child element, by which time we know whether we are dealing with an array or a hash or what.</dd> 
<dt>text</dt> 
<dd>Character processing is to insert all the characters into the text element of the context for available use later.</dd>
</dl>   <h2>AUTHOR</h2>
<p>Martin Hosken &lt;http://scripts.sil.org/FontUtils&gt;.</p> <h2>LICENSING</h2>
<p>Copyright (c) 1998-2016, SIL International (http://www.sil.org)</p>
<p>This module is released under the terms of the Artistic License 2.0. For details, see the full text of the license in the file LICENSE.</p>
