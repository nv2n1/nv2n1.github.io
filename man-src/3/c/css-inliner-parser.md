---
title: "CSS::Inliner::Parser(3)"
name: "css-inliner-parser"
section: "3"
letter: "c"
url: "/docs/linux/man/3-css-inliner-parser/"
description: "CSS::Inliner::Parser – Interface through which to read/write CSS files while respecting the cascade order"
---

<p>CSS::Inliner::Parser – Interface through which to read/write CSS files while respecting the cascade order</p>
<p>NOTE: This sub-module very seriously focuses on respecting cascade order. As such this module is not for you <br/> if you want to modified a stylesheet once it's read. If you are looking for that functionality you may <br/> want to look at the sister module, CSS::Simple</p> <h2>SYNOPSIS</h2>
<pre><code> use CSS::Inliner::Parser;
 my $css = new CSS::Inliner::Parser();
 $css-&gt;read({ filename =&gt; 'input.css' });
 #perform manipulations...
 $css-&gt;write({ filename =&gt; 'output.css' });</code></pre><h2>DESCRIPTION</h2>
<p>Class for reading and writing CSS. Unlike other CSS classes on CPAN this particular module focuses on respecting the order of selectors. This is very useful for things like... inlining CSS, or for similar &quot;strict&quot; CSS work.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new ([ OPTIONS ])</dt> 
<dd>Instantiates the CSS::Inliner::Parser object. Sets up class variables that are used during file parsing/processing. <p><b>warns_as_errors</b> (optional). Boolean value to indicate whether fatal errors should occur during parse failures.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>read_file( params )</dt> 
<dd>Opens and reads a CSS file, then subsequently performs the parsing of the CSS file necessary for later manipulation. <p>This method requires you to pass in a params hash that contains a filename argument. For example:</p> <p>$self-&gt;read_file({ filename =&gt; 'myfile.css' });</p> </dd> 
<dt>read( params )</dt> 
<dd>Reads css data and parses it. The intermediate data is stored in class variables. <p>Compound selectors (i.e. &quot;a, span&quot;) are split apart during parsing and stored separately, so the output of any given stylesheet may not match the output 100%, but the rules themselves should apply as expected.</p> <p>This method requires you to pass in a params hash that contains scalar css data. For example:</p> <p>$self-&gt;read({ css =&gt; $css });</p> </dd> 
<dt><b>write_file()</b></dt> 
<dd>Write the parsed and manipulated CSS out to a file parameter <p>This method requires you to pass in a params hash that contains a filename argument. For example:</p> <p>$self-&gt;write_file({ filename =&gt; 'myfile.css' });</p> </dd> 
<dt><b>write()</b></dt> 
<dd>Write the parsed and manipulated CSS out to a scalar and return it <p>This code makes some assumptions about the nature of the prelude and data portions of the stored css rules and possibly is insufficient.</p> </dd> 
<dt><b>content_warnings()</b></dt> 
<dd>Return back any warnings thrown while parsing a given block of css <p>Note: content warnings are initialized at read time. In order to receive back content feedback you must perform <b>read()</b> first.</p> </dd> 
<dt>get_rules( params )</dt> 
<dd>Get an array of rules representing the composition of the stylesheet. These rules are returned in the exact order that they were discovered. Both qualified and at rules are returned by this method. It is left to the caller to pull out the kinds of rules your application needs to accomplish your goals. <p>The structures returned match up with the fields set while adding the rules via the add_x_rule collection methods.</p> <p>Specifically at-rules will contain a type, prelude and block while qualified rules will contain a selector and declarations.</p> </dd> 
<dt>add_qualified_rule( params )</dt> 
<dd>Add a qualified CSS rule to the ruleset store. <p>The most common type of CSS rule is a qualified rule. This term became more prominent with the rise of CSS3, but is still relevant when handling earlier versions of the standard. These rules have a prelude consisting of a CSS selector, along with a data block consisting of various rule declarations.</p> <p>Adding a qualified rule is trivial, for example: $self-&gt;add_qualified_rule({ selector =&gt; 'p &gt; a', block =&gt; 'color: blue;' });</p> </dd> 
<dt>add_at_rule( params )</dt> 
<dd>Add an at-rule to the ruleset store. <p>The less common variants of CSS rules are know as at-rules. These rules implement various behaviours through various expressions containing a rule type, prelude and associated data block. The standard is evolving here, so it is not easy to enumerate such examples, but these rules always start with @.</p> <p>At rules are a little more complex, an example: $self-&gt;add_at_rule({ type =&gt; '@media', prelude =&gt; 'print', block =&gt; 'body { font-size: 10pt; }' });</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Kevin Kamel &lt;&quot;kamelkev@underprint.com&quot;&gt;</p> <h2>ATTRIBUTION</h2>
<p>This module is directly based off of Adam Kennedy's &lt;adamk@cpan.org&gt; CSS::Tiny module.</p>
<p>This particular version differs in terms of interface and the ultimate ordering of the CSS.</p> <h2>LICENSE</h2>
<p>This module is a derived version of Adam Kennedy's CSS::Tiny Module.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
