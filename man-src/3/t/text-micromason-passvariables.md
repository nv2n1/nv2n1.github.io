---
title: "Text::MicroMason::PassVariables(3)"
name: "text-micromason-passvariables"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-micromason-passvariables/"
description: "Text::MicroMason::PassVariables – Pass template data as variables"
---

<p>Text::MicroMason::PassVariables – Pass template data as variables</p> <h2>SYNOPSIS</h2>
<p>Instead of using this class directly, pass its name to be mixed in:</p><pre><code>  use Text::MicroMason;
  my $mason = Text::MicroMason-&gt;new( -PassVariables );</code></pre><p>Use the standard compile and execute methods to parse and evaluate templates:</p><pre><code>  print $mason-&gt;compile( text=&gt;$template )-&gt;( 'name'=&gt;'Dave' );
  print $mason-&gt;execute( text=&gt;$template, 'name'=&gt;'Dave' );</code></pre><p>Templates can now access their arguments as global variables:</p><pre><code>  Welcome, &lt;% $name %&gt;!</code></pre><h2>DESCRIPTION</h2>
<p>Like Text::Template, this package passes in template arguments as package variables. For example, if you pass in an argument list of &quot;foo =&gt; 23&quot;, it will set the variable $foo in the package your template is compiled in. This allows template code to refer to $name rather than $ARGS{name}.</p>
<p>The strict pragma is disabled to facilitate these variable references.</p>
<p><b>Caution:</b> Please note that this approach has some drawbacks, including the risk of clobbering global variables used for other purposes. It is included primarily to allow the TextTemplate module to emulate the behavior of Text::Template, and for quick-and-dirty simple templates where succinctness is more important than robustness.</p> <h3>Supported Attributes</h3>
<dl> 
<dt>package</dt> 
<dd>Target package namespace. Defaults to Text::MicroMason::Commands.</dd>
</dl> <h3>Private Methods</h3>
<dl> 
<dt><b>assembler_rules()</b></dt> 
<dd>Adds Perl fragments to handle package and symbol table munging.</dd> 
<dt><b>assemble()</b></dt> 
<dd>Modifies Perl subroutine to embed the target package namespace.</dd> 
<dt><b>install_args_hash()</b></dt> 
<dd>Performs symbol table munging to transfer the contents of an arguments hash into variables in a target namespace.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The interface being emulated is described in Text::Template.</p>
<p>For an overview of this templating framework, see Text::MicroMason.</p>
<p>This is a mixin class intended for use with Text::MicroMason::Base.</p>
<p>For distribution, installation, support, copyright and license information, see Text::MicroMason::Docs::ReadMe.</p>
