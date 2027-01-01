---
title: "Perl::Critic::Utils::Perl(3)"
name: "perl-critic-utils-perl"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-utils-perl/"
description: "Perl::Critic::Utils::Perl – Utility functions for dealing with Perl language issues."
---

<p>Perl::Critic::Utils::Perl – Utility functions for dealing with Perl language issues.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Perl::Critic::Utils::Perl qw&lt; :all &gt;;
    my $name = symbol_without_sigil('$foo');    # $name is "foo".</code></pre><h2>DESCRIPTION</h2>
<p>This handles various issues with Perl, the language, that aren't necessarily PPI related.</p> <h2>INTERFACE SUPPORT</h2>
<p>This is considered to be a public module. Any changes to its interface will go through a deprecation cycle.</p> <h2>IMPORTABLE SUBROUTINES</h2>
<dl> 
<dt>symbol_without_sigil( $symbol )</dt> 
<dd>Returns the name of the specified symbol with any sigil at the front. The parameter can be a vanilla Perl string or a PPI::Element.</dd>
</dl> <h2>AUTHOR</h2>
<p>Elliot Shank &lt;perl@galumph.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007-2011 Elliot Shank.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
