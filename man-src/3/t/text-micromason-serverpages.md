---
title: "Text::MicroMason::ServerPages(3)"
name: "text-micromason-serverpages"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-micromason-serverpages/"
description: "Text::MicroMason::ServerPages – Alternate Syntax like ASP/JSP Templates"
---

<p>Text::MicroMason::ServerPages – Alternate Syntax like ASP/JSP Templates</p> <h2>SYNOPSIS</h2>
<p>Instead of using this class directly, pass its name to be mixed in:</p><pre><code>    use Text::MicroMason;
    my $mason = Text::MicroMason::Base-&gt;new( -ServerPages );</code></pre><p>Use the standard compile and execute methods to parse and evaluate templates:</p><pre><code>  print $mason-&gt;compile( text=&gt;$template )-&gt;( @%args );
  print $mason-&gt;execute( text=&gt;$template, @args );</code></pre><p>Server Pages syntax provides another way to mix Perl into a text template:</p><pre><code>    &lt;% my $name = $ARGS{name};
      if ( $name eq 'Dave' ) {  %&gt;
      I'm sorry &lt;%= $name %&gt;, I'm afraid I can't do that right now.
    &lt;% } else { 
        my $hour = (localtime)[2];
        my $daypart = ( $hour &gt; 11 ) ? 'afternoon' : 'morning'; 
      %&gt;
      Good &lt;%= $daypart %&gt;, &lt;%= $name %&gt;!
    &lt;% } %&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This subclass replaces MicroMason's normal lexer with one that supports a syntax similar to Active Server Pages and Java Server Pages.</p> <h3>Compatibility with Apache::ASP</h3>
<p>Apache::ASP is a full-featured application server toolkit with many fatures, of which only the templating functionality is emulated.</p>
<p>This is not a drop-in replacement for Apache::ASP, as the implementation is quite different, but it should be able to process some existing templates without major changes.</p>
<p>The following features of EmbPerl syntax are supported:</p>
<dl> 
<dt>•</dt> 
<dd>Angle-bracket markup tags</dd>
</dl>
<p>The following syntax features of are <b>not</b> supported:</p>
<ul> <li>Dynamic XML/XSL processing.</li> <li>Web server objects such as $Session, $Request, $Response, and $Application.</li> <li>Application events such as Application_OnStart, Script_OnStart, and other gloga.asa features.</li>
</ul> <h3>Template Syntax</h3>
<p>The following elements are recognized by the ServerPages lexer:</p>
<ul> <li>&lt;% perl statements %&gt; <p>Arbitrary Perl code to be executed at this point in the template.</p> </li> <li>&lt;%= perl expression %&gt; <p>A Perl expression to be evaluated and included in the output.</p> </li> <li>&lt;%&amp; file, arguments %&gt; <p>Includes an external template file.</p> </li> <li>&lt;%-- comment --%&gt; <p>Documentation or inactive code to be skipped over silently. Can also be used to quickly comment out part of a template.</p> </li> <li>&lt;%<i>name</i>&gt; ... &lt;/%<i>name</i>&gt; <p>Supported block names are: 'perl', 'args', 'once', 'init', 'cleanup', and 'doc'.</p> </li>
</ul> <h3>Private Methods</h3>
<dl> 
<dt>lex_token</dt> 
<dd> <pre>  ( $type, $value ) = $mason-&gt;lex_token();
    </pre> <p>Lexer for &lt;% ... %&gt; tags.</p> <p>Attempts to parse a token from the template text stored in the global $_ and returns a token type and value. Returns an empty list if unable to parse further due to an error.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>For an overview of this templating framework, see Text::MicroMason.</p>
<p>This is a mixin class intended for use with Text::MicroMason::Base.</p>
<p>For distribution, installation, support, copyright and license information, see Text::MicroMason::Docs::ReadMe.</p>
