---
title: "Text::MicroMason::QuickTemplate(3)"
name: "text-micromason-quicktemplate"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-micromason-quicktemplate/"
description: "Text::MicroMason::QuickTemplate – Alternate Syntax like Text::QuickTemplate"
---

<p>Text::MicroMason::QuickTemplate – Alternate Syntax like Text::QuickTemplate</p> <h2>SYNOPSIS</h2>
<p>Instead of using this class directly, pass its name to be mixed in:</p><pre><code>  use Text::MicroMason;
  my $mason = Text::MicroMason::Base-&gt;new( -QuickTemplate );</code></pre><p>Use the standard compile and execute methods to parse and evaluate templates:</p><pre><code>  print $mason-&gt;compile( text=&gt;$template )-&gt;( @%args );
  print $mason-&gt;execute( text=&gt;$template, @args );</code></pre><p>Or use Text::QuickTemplate's calling conventions:</p><pre><code>    $template = Text::MicroMason-&gt;new( -HTMLTemplate, text=&gt;'simple.tmpl' );
    print $template-&gt;fill( %arguments );</code></pre><p>Text::QuickTemplate provides a syntax to embed values into a text template:</p><pre><code>    Good {{timeofday}}, {{name}}!</code></pre><h2>DESCRIPTION</h2>
<p>This mixin class overrides several methods to allow MicroMason to emulate the template syntax and some of the other features of Text::QuickTemplate.</p>
<p>This class automatically includes the following other mixins: TemplateDir, HasParams, and StoreOne.</p> <h3>Compatibility with Text::QuickTemplate</h3>
<p>This is not a drop-in replacement for Text::QuickTemplate, as the implementation is quite different, but it should be able to process most existing templates without major changes.</p>
<p>The following features of EmbPerl syntax are supported:</p>
<ul> <li>Curly bracketed tags with parameter names.</li> <li>Array of parameters hashes.</li> <li>Special $DONTSET variable.</li>
</ul> <h2>SEE ALSO</h2>
<p>The interface being emulated is described in Text::QuickTemplate.</p>
<p>For an overview of this templating framework, see Text::MicroMason.</p>
<p>This is a mixin class intended for use with Text::MicroMason::Base.</p>
<p>For distribution, installation, support, copyright and license information, see Text::MicroMason::Docs::ReadMe.</p>
