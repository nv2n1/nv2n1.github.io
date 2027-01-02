---
title: "Text::MicroMason::PLP(3)"
name: "text-micromason-plp"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-micromason-plp/"
description: "Text::MicroMason::PLP – Alternate Syntax like PLP Templates"
---

<p>Text::MicroMason::PLP – Alternate Syntax like PLP Templates</p> <h2>SYNOPSIS</h2>
<p>Instead of using this class directly, pass its name to be mixed in:</p><pre><code>    use Text::MicroMason;
    my $mason = Text::MicroMason::Base-&gt;new( -PLP );</code></pre><p>Use the standard compile and execute methods to parse and evaluate templates:</p><pre><code>  print $mason-&gt;compile( text=&gt;$template )-&gt;( @%args );
  print $mason-&gt;execute( text=&gt;$template, @args );</code></pre><p>The PLP syntax provides another way to mix Perl into a text template:</p><pre><code>    &lt;: my $name = $ARGS{name};
      if ( $name eq 'Dave' ) {  :&gt;
      I'm sorry &lt;:= $name :&gt;, I'm afraid I can't do that right now.
    &lt;: } else { 
        my $hour = (localtime)[2];
        my $daypart = ( $hour &gt; 11 ) ? 'afternoon' : 'morning'; 
      :&gt;
      Good &lt;:= $daypart :&gt;, &lt;:= $name :&gt;!
    &lt;: } :&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This subclass replaces MicroMason's normal lexer with one that supports a syntax similar to that provided by the PLP module.</p> <h3>Compatibility with PLP</h3>
<p>PLP is a web-oriented system with many fatures, of which only the templating functionality is emulated.</p>
<p>This is not a drop-in replacement for PLP, as the implementation is quite different, but it should be able to process some existing templates without major changes.</p>
<p>The following features of EmbPerl syntax are supported:</p>
<dl> 
<dt>•</dt> 
<dd>Basic markup tags</dd>
</dl>
<p>The following syntax features of are <b>not</b> supported:</p>
<ul> <li>Emulation of functions defined in PLP::Functions is incomplete.</li> <li>Web server interface with tied</li>
</ul> <h3>Template Syntax</h3>
<p>The following elements are recognized by the PLP lexer:</p>
<ul> <li>&lt;: perl statements :&gt; <p>Arbitrary Perl code to be executed at this point in the template.</p> </li> <li>&lt;:= perl expression :&gt; <p>A Perl expression to be evaluated and included in the output.</p> </li> <li>&lt;( file, arguments )&gt; <p>Includes an external template file.</p> </li>
</ul> <h3>Private Methods</h3>
<dl> 
<dt>lex_token</dt> 
<dd> <pre>  ( $type, $value ) = $mason-&gt;lex_token();
    </pre> <p>Lexer for &lt;: ... :&gt; and &lt;( ... )&gt; tags.</p> <p>Attempts to parse a token from the template text stored in the global $_ and returns a token type and value. Returns an empty list if unable to parse further due to an error.</p> </dd> 
<dt>assemble</dt> 
<dd>Performs compile-time file includes for any include tokens found by lex_token.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The interface being emulated is described in PLP.</p>
<p>For an overview of this templating framework, see Text::MicroMason.</p>
<p>This is a mixin class intended for use with Text::MicroMason::Base.</p>
<p>For distribution, installation, support, copyright and license information, see Text::MicroMason::Docs::ReadMe.</p>
