---
title: "Text::MicroMason::DoubleQuote(3)"
name: "text-micromason-doublequote"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-micromason-doublequote/"
description: "Text::MicroMason::DoubleQuote – Minimalist Interpolation Engine"
---

<p>Text::MicroMason::DoubleQuote – Minimalist Interpolation Engine</p> <h2>SYNOPSIS</h2>
<p>Instead of using this class directly, pass its name to be mixed in:</p><pre><code>    use Text::MicroMason;
    my $mason = Text::MicroMason::Base-&gt;new( -DoubleQuote );</code></pre><p>Templates can be written using Perl's double-quote interpolation syntax:</p><pre><code>    $coderef = $mason-&gt;compile( text =&gt; 'Hello $ARGS{name}!' );
    print $coderef-&gt;( name =&gt; 'World' );</code></pre><h2>DESCRIPTION</h2>
<p>Text::MicroMason::DoubleQuote uses Perl's double-quoting interpolation as a minimalist syntax for templating.</p>
<p>Of course you don't need this module for simple cases of interpolation, but if you're already using the MicroMason framework to process template files from disk, this module should allow you to make your simplest templates run even faster.</p>
<p>To embed values other than simple scalars in a double-quoted expression you can use the ${ expr } syntax. For example, you can interpolate a function call with &quot;${ \( time() ) }&quot; or &quot;@{[mysub(1,2,3)]}&quot;. As noted in perldaq4, &quot;this is fraught with quoting and readability problems, but it is possible.&quot; In particular, this can quickly become a mess once you start adding loops or conditionals. If you do find yourself making use of this feature, please consider switching to one of the more powerful template syntaxes like Text::MicroMason::HTMLMason.</p> <h2>SEE ALSO</h2>
<p>To refer to arguments as $name rather than as $ARGS{name}, see Text::MicroMason::PassVariables.</p>
<p>For an overview of this distribution, see Text::MicroMason.</p>
<p>This is a subclass intended for use with Text::MicroMason::Base.</p>
<p>For distribution, installation, support, copyright and license information, see Text::MicroMason::Docs::ReadMe.</p>
