---
title: "Pod::Text::Color(3)"
name: "pod-text-color"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-text-color/"
description: "Pod::Text::Color – Convert POD data to formatted color ASCII text"
---

<p>Pod::Text::Color – Convert POD data to formatted color ASCII text</p> <h2>SYNOPSIS</h2>
<pre><code>    use Pod::Text::Color;
    my $parser = Pod::Text::Color-&gt;new (sentence =&gt; 0, width =&gt; 78);
    # Read POD from STDIN and write to STDOUT.
    $parser-&gt;parse_from_filehandle;
    # Read POD from file.pod and write to file.txt.
    $parser-&gt;parse_from_file ('file.pod', 'file.txt');</code></pre><h2>DESCRIPTION</h2>
<p>Pod::Text::Color is a simple subclass of Pod::Text that highlights output text using ANSI color escape sequences. Apart from the color, it in all ways functions like Pod::Text. See Pod::Text for details and available options.</p>
<p>Term::ANSIColor is used to get colors and therefore must be installed to use this module.</p> <h2>COMPATIBILITY</h2>
<p>Pod::Text::Color 0.05 (based on Pod::Parser) was the first version of this module included with Perl, in Perl 5.6.0.</p>
<p>The current API based on Pod::Simple was added in Pod::Text::Color 2.00. Pod::Text::Color 2.01 was included in Perl 5.9.3, the first version of Perl to incorporate those changes.</p>
<p>Several problems with wrapping and line length were fixed as recently as Pod::Text::Color 6.0.0.</p>
<p>This module inherits its API and most behavior from Pod::Text, so the details in &quot;COMPATIBILITY&quot; in Pod::Text also apply. Pod::Text and Pod::Text::Color have had the same module version since 4.00, included in Perl 5.23.7. (They unfortunately diverge in confusing ways prior to that.)</p> <h2>CAVEATS</h2>
<p>Line wrapping is done only at ASCII spaces and tabs, rather than using a correct Unicode-aware line wrapping algorithm.</p> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;rra@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 1999, 2001, 2004, 2006, 2008, 2009, 2018-2019, 2022, 2024, 2026 Russ Allbery &lt;rra@cpan.org&gt;</p>
<p>This program is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Pod::Text, Pod::Simple</p>
<p>The current version of this module is always available from its web site at &lt;https://www.eyrie.org/~eagle/software/podlators/&gt;. It is also part of the Perl core distribution as of 5.6.0.</p>
