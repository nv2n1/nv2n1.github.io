---
title: "Text::MicroMason::CatchErrors(3)"
name: "text-micromason-catcherrors"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-micromason-catcherrors/"
description: "Text::MicroMason::CatchErrors – Add Exception Catching for Templates"
---

<p>Text::MicroMason::CatchErrors – Add Exception Catching for Templates</p> <h2>SYNOPSIS</h2>
<p>Instead of using this class directly, pass its name to be mixed in:</p><pre><code>    use Text::MicroMason;
    my $mason = Text::MicroMason-&gt;new( -CatchErrors );</code></pre><p>Use the standard compile and execute methods to parse and evaluate templates:</p><pre><code>  print scalar $mason-&gt;compile( text=&gt;$template )-&gt;( @%args );
  print scalar $mason-&gt;execute( text=&gt;$template, @args );</code></pre><p>Result is undef on exception, plus an error message if in list context:</p><pre><code>  ($coderef, $error) = $mason-&gt;compile( text=&gt;$template );
  ($result,  $error) = $mason-&gt;execute( text=&gt;$template, 'name'=&gt;'Dave' );</code></pre><h2>DESCRIPTION</h2>
<p>This package adds exception catching to MicroMason, allowing you to check an error variable rather than wrapping every call in an eval.</p>
<p>Both compilation and run-time errors in your template are handled as fatal exceptions. The base MicroMason class will <b>croak()</b> if you attempt to compile or execute a template which contains a incorrect fragment of Perl syntax. Similarly, if the Perl code in your template causes <b>die()</b> or <b>croak()</b> to be called, this will interrupt your program unless caught by an eval block.</p>
<p>This class provides that error catching behavior for the compile and execute methods.</p>
<p>In a scalar context they return the result of the call, or undef if it failed; in a list context they return the results of the call (undef if it failed) followed by the error message (undef if it succeeded).</p> <h3>Public Methods</h3>
<dl> 
<dt><b>compile()</b></dt> 
<dd> <pre>  $code_ref = $mason-&gt;compile( text =&gt; $template, %options );
  ($coderef, $error) = $mason-&gt;compile( text=&gt;$template, %options );
    </pre> <p>Uses an eval block to provide an exception catching wrapper for the compile method.</p> </dd> 
<dt><b>execute()</b></dt> 
<dd> <pre>  $result = $mason-&gt;execute( text =&gt; $template, @arguments );
  ($result,  $error) = $mason-&gt;execute( text=&gt;$template, 'name'=&gt;'Dave' );
    </pre> <p>Uses an eval block to provide an exception catching wrapper for the execute method.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>For an overview of this templating framework, see Text::MicroMason.</p>
<p>This is a mixin class intended for use with Text::MicroMason::Base.</p>
<p>For distribution, installation, support, copyright and license information, see Text::MicroMason::Docs::ReadMe.</p>
