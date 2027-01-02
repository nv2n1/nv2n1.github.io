---
title: "Text::MicroMason::AllowGlobals(3)"
name: "text-micromason-allowglobals"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-micromason-allowglobals/"
description: "Text::MicroMason::AllowGlobals – Share package vars between templates"
---

<p>Text::MicroMason::AllowGlobals – Share package vars between templates</p> <h2>SYNOPSIS</h2>
<p>Instead of using this class directly, pass its name to be mixed in:</p><pre><code>    use Text::MicroMason;
    my $mason = Text::MicroMason-&gt;new( -AllowGlobals );</code></pre><p>Share package variables:</p><pre><code>    $mason-&gt;set_globals( '$name' =&gt; 'Bob' );</code></pre><p>Use the standard compile and execute methods to parse and evaluate templates:</p><pre><code>  print $mason-&gt;compile( text=&gt;$template )-&gt;();
  print $mason-&gt;execute( text=&gt;$template );</code></pre><p>Then, in a template, you can refer to those globals:</p><pre><code>    Welcome, &lt;% $name %&gt;!</code></pre><h2>DESCRIPTION</h2> <h3>Public Methods</h3>
<dl> 
<dt><b>set_globals()</b></dt> 
<dd>Accepts a list of pairs of global variable names and corresponding values. <p>Adds each variable name to the allowed list and sets it to the initial value.</p> </dd> 
<dt><b>allow_globals()</b></dt> 
<dd>Gets or sets the variables names to be allowed. <p>If called with arguments, adds them to the list.</p> <p>Returns the variables to be allowed as a list, or as a space-separated string in scalar context.</p> </dd>
</dl> <h3>Supported Attributes</h3>
<dl> 
<dt>allow_globals</dt> 
<dd>Optional array or space-separated string of global variable names to be allowed.</dd>
</dl> <h3>Private Methods</h3>
<dl> 
<dt><b>assemble()</b></dt> 
<dd>Adds the allow_globals_statement to each token stream before assembling it.</dd> 
<dt><b>allow_globals_statement()</b></dt> 
<dd>This method prepends the &quot;use vars&quot; statement needed for the template subroutines to compile.</dd>
</dl> <h2>SEE ALSO</h2>
<p>For an overview of this templating framework, see Text::MicroMason.</p>
<p>This is a mixin class intended for use with Text::MicroMason::HTMLMason.</p>
<p>For distribution, installation, support, copyright and license information, see Text::MicroMason::Docs::ReadMe.</p>
