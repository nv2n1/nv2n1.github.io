---
title: "Text::MicroMason::LineNumbers(3)"
name: "text-micromason-linenumbers"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-micromason-linenumbers/"
description: "Text::MicroMason::LineNumbers – Report errors at correct source code line numbers"
---

<p>Text::MicroMason::LineNumbers – Report errors at correct source code line numbers</p> <h2>DESCRIPTION</h2>
<p>This mixin class associates each token in a template with the line number on which it was found, and then inserts special comments in the generated Perl code that preserve that original source file and line number information.</p>
<p>This should facilitate debugging, by making it easier to match up run- time errors with the template code that produced them.</p>
<p>To turn this behavior on, just add &quot;-LineNumbers&quot; to your MicroMason creation call:</p>

<pre>  my $mason = Text::MicroMason-&gt;new( qw( -LineNumbers ) );
</pre> <h3>Public Methods</h3>
<p>These methods are called from within the normal flow of MicroMason functionality, and you do not need to invoke them directly.</p>
<dl> 
<dt><b>read()</b></dt> 
<dd>Clears the variables used to store the file name and first line of a template, so that they can be set by the methods below.</dd> 
<dt><b>read_file()</b></dt> 
<dd>Saves the source file name before invoking the standard behavior for this method.  <pre>  $mason-&gt;compile( file =&gt; $filename );
    </pre> </dd> 
<dt><b>read_handle()</b></dt> 
<dd>Saves the caller's file name before invoking the standard behavior for this method.  <pre>  $mason-&gt;compile( handle =&gt; $filename );
    </pre> </dd> 
<dt><b>read_text()</b></dt> 
<dd>Saves the caller's file name before invoking the standard behavior for this method.  <pre>  $mason-&gt;compile( text =&gt; $filename );
    </pre> </dd> 
<dt><b>read_inline()</b></dt> 
<dd>This is similar to read_text, except it adjusts the line numbering to reflect a template that's embdded as a literal text in the Perl code.  <pre>  $mason-&gt;compile( inline =&gt; q{
          My template text goes here.
  } );
    </pre> </dd> 
<dt><b>lex()</b></dt> 
<dd>Identical to the <b>lex()</b> method provided by the Base class, except that it also inserts a stream of line-number-setting comments into the to-be- compiled Perl code that attempt to re-synchronize the</dd> 
<dt><b>assembler_rules()</b></dt> 
<dd>Maps the &quot;line_num&quot; token to a perl line number comment.</dd>
</dl> <h3>Private Methods</h3>
<dl> 
<dt><b>_get_external_caller()</b></dt> 
<dd>Returns the source file and line number of the first item in the function call stack that is not a Text::MicroMason package.</dd>
</dl> <h2>SEE ALSO</h2>
<p>For an overview of this templating framework, see Text::MicroMason.</p>
<p>This is a mixin class intended for use with Text::MicroMason::Base.</p>
<p>For distribution, installation, support, copyright and license information, see Text::MicroMason::Docs::ReadMe.</p>
