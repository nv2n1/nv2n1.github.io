---
title: "Text::MicroMason::Embperl(3)"
name: "text-micromason-embperl"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-micromason-embperl/"
description: "Text::MicroMason::Embperl – Alternate Syntax like Embperl Templates"
---

<p>Text::MicroMason::Embperl – Alternate Syntax like Embperl Templates</p> <h2>SYNOPSIS</h2>
<p>Instead of using this class directly, pass its name to be mixed in:</p><pre><code>    use Text::MicroMason;
    my $mason = Text::MicroMason::Base-&gt;new( -Embperl );</code></pre><p>Use the standard compile and execute methods to parse and evaluate templates:</p><pre><code>  print $mason-&gt;compile( text=&gt;$template )-&gt;( @%args );
  print $mason-&gt;execute( text=&gt;$template, @args );</code></pre><p>Embperl syntax provides several ways to mix Perl into a text template:</p><pre><code>    [- my $name = $ARGS{name}; -]
    [$ if $name eq 'Dave' $]
      I'm sorry [+ $name +], I'm afraid I can't do that right now.
    [$ else $]
      [- 
        my $hour = (localtime)[2];
        my $daypart = ( $hour &gt; 11 ) ? 'afternoon' : 'morning'; 
      -]
      Good [+ $daypart +], [+ $name +]!
    [$ endif $]</code></pre><h2>DESCRIPTION</h2>
<p>This subclass replaces MicroMason's normal lexer with one that supports a syntax similar to Embperl.</p> <h3>Compatibility with Embperl</h3>
<p>Embperl is a full-featured application server toolkit with many fatures, of which only the templating functionality is emulated.</p>
<p>This is not a drop-in replacement for Embperl, as the implementation is quite different, but it should be able to process some existing templates without major changes.</p>
<p>The following features of EmbPerl syntax are supported:</p>
<dl> 
<dt>•</dt> 
<dd>Square-bracket markup tags</dd>
</dl>
<p>The following syntax features of are <b>not</b> supported:</p>
<dl> 
<dt>•</dt> 
<dd>Dynamic HTML tags</dd>
</dl> <h3>Template Syntax</h3>
<p>The following elements are recognized by the Embperl lexer:</p>
<ul> <li>[- perl statements -] <p>Arbitrary Perl code to be executed at this point in the template.</p> </li> <li>[+ perl expression +] <p>A Perl expression to be evaluated and included in the output.</p> </li> <li>[! perl statements !] <p>Arbitrary Perl code to be executed once when the template is compiled.</p> </li> <li>[$ <i>name</i> ... $] <p>Supported command names are: if, elsif, else, endif, foreach, endforeach, while, endwhile, do, until, var.</p> </li>
</ul> <h3>Private Methods</h3>
<dl> 
<dt>lex_token</dt> 
<dd> <pre>  ( $type, $value ) = $mason-&gt;lex_token();
    </pre> <p>Lexer for [. ... .] tags.</p> <p>Attempts to parse a token from the template text stored in the global $_ and returns a token type and value. Returns an empty list if unable to parse further due to an error.</p> </dd> 
<dt><b>assembler_rules()</b></dt> 
<dd>Adds mappings from command names used in [$ ... $] tokens to the equivalent Perl syntax.  <pre>  %syntax_rules = $mason-&gt;assembler_rules();
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>For an overview of this templating framework, see Text::MicroMason.</p>
<p>This is a mixin class intended for use with Text::MicroMason::Base.</p>
<p>For distribution, installation, support, copyright and license information, see Text::MicroMason::Docs::ReadMe.</p>
