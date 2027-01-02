---
title: "Text::MicroMason::TextTemplate(3)"
name: "text-micromason-texttemplate"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-micromason-texttemplate/"
description: "Text::MicroMason::TextTemplate – Alternate Syntax like Text::Template"
---

<p>Text::MicroMason::TextTemplate – Alternate Syntax like Text::Template</p> <h2>SYNOPSIS</h2>
<p>Instead of using this class directly, pass its name to be mixed in:</p><pre><code>  use Text::MicroMason;
  my $mason = Text::MicroMason::Base-&gt;new( -TextTemplate );</code></pre><p>Use the standard compile and execute methods to parse and evaluate templates:</p><pre><code>  print $mason-&gt;compile( text=&gt;$template )-&gt;( @%args );
  print $mason-&gt;execute( text=&gt;$template, @args );</code></pre><p>Text::Template provides a syntax to mix Perl into a text template:</p><pre><code>  { my $hour = (localtime)[2];
    my $daypart = ( $hour &gt; 11 ) ? 'afternoon' : 'morning'; 
  '' }
  Good { $daypart }, { $name }!</code></pre><h2>DESCRIPTION</h2>
<p>This mixin class overrides several methods to allow MicroMason to emulate the template syntax and some of the other features of Text::Template.</p> <h3>Compatibility with Text::Template</h3>
<p>This is not a drop-in replacement for Text::Template, as the Perl calling interface is quite different, but it should be able to process most existing templates without major changes.</p>
<p>This should allow current Text::Template users to take advantage of MicroMason's one-time compilation feature, which in theory could be faster than Text::Template's repeated evals for each expression. (No benchmarking yet.)</p>
<p>Contributed patches to more closely support the syntax of Text::Template documents would be welcomed by the author.</p> <h3>Template Syntax</h3>
<p>The following elements are recognized by the TextTemplate lexer:</p>
<ul> <li><i>literal_text</i> <p>Anything not specifically parsed by the below rule is interpreted as literal text.</p> </li> <li>{ <i>perl_expr</i> } <p>A Perl expression to be interpolated into the result.</p>  <pre>    Good { (localtime)[2]&gt;11 ? 'afternoon' : 'morning' }.
    </pre> <p>The block may span multiple lines and is scoped inside a &quot;do&quot; block, so it may contain multiple Perl statements and it need not end with a semicolon.</p>  <pre>    Good { my $h = (localtime)[2]; $h &gt; 11 ? 'afternoon' 
                                           : 'morning'  }.
    </pre> <p>To make a block silent, use an empty string as the final expression in the block.</p>  <pre>    { warn &quot;Interpreting template&quot;; '' }
    Hello there.
    </pre> <p>Although the blocks are not in the same a lexical scope, you can use local variables defined in one block in another:</p>  <pre>    { $phase = (localtime)[2]&gt;11 ? 'afternoon' : 'morning'; '' }
    Good { $phrase }.
    </pre> </li>
</ul> <h3>Argument Passing</h3>
<p>Like Text::Template, this package clobbers a target namespace to pass in template arguments as package variables. For example, if you pass in an argument list of &quot;foo =&gt; 23&quot;, it will set the variable $foo in your package.</p>
<p>The strict pragma is disabled to facilitate these variable references.</p>
<p>Internally, this module inherits this functionality from the PassVariables mixin. If you are using the TextTemplate mixin, do not also specify the PassVariables mixin or it will be included twice. For more information, see Text::MicroMason::PassVariables.</p> <h3>Supported Attributes</h3>
<dl> 
<dt>package</dt> 
<dd>Target package namespace.</dd>
</dl> <h3>Private Methods</h3>
<dl> 
<dt><b>prepare()</b></dt> 
<dd>If a package has not been specified, this method generates a new package namespace to use only for compilation of a single template.</dd> 
<dt><b>lex()</b></dt> 
<dd>Lexer for matched braces - produces only text and expr tokens. Uses Text::Balanced.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The interface being emulated is described in Text::Template.</p>
<p>For an overview of this templating framework, see Text::MicroMason.</p>
<p>This is a mixin class intended for use with Text::MicroMason::Base.</p>
<p>For distribution, installation, support, copyright and license information, see Text::MicroMason::Docs::ReadMe.</p>
