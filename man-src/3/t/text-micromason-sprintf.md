---
title: "Text::MicroMason::Sprintf(3)"
name: "text-micromason-sprintf"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-micromason-sprintf/"
description: "Text::MicroMason::Sprintf – Formatted Interpolation Engine"
---

<p>Text::MicroMason::Sprintf – Formatted Interpolation Engine</p> <h2>SYNOPSIS</h2>
<p>Instead of using this class directly, pass its name to be mixed in:</p><pre><code>    use Text::MicroMason;
    my $mason = Text::MicroMason::Base-&gt;new( -Sprintf );</code></pre><p>Templates can be written using Perl's sprintf interpolation syntax:</p><pre><code>    $coderef = $mason-&gt;compile( text =&gt; 'Hello %s' );
    print $coderef-&gt;( 'World' );</code></pre><h2>DESCRIPTION</h2>
<p>Text::MicroMason::Sprintf uses Perl's sprintf formatting syntax for templating.</p>
<p>Of course you don't need this module for simple cases of interpolation, but if you're already using the MicroMason framework to process template files from disk, this module should allow you to make your simplest templates run even faster.</p>
<p>Perl's sprintf function supports traditional Unix-style <b>sprintf()</b> formatting as well as a number of very useful extensions. Consult &quot;sprintf&quot; in perlfuc for more details.</p> <h2>SEE ALSO</h2>
<p>For an overview of this distribution, see Text::MicroMason.</p>
<p>This is a subclass intended for use with Text::MicroMason::Base.</p>
<p>For distribution, installation, support, copyright and license information, see Text::MicroMason::Docs::ReadMe.</p>
