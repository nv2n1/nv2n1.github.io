---
title: "Pod::Text::Overstrike(3)"
name: "pod-text-overstrike"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-text-overstrike/"
description: "Pod::Text::Overstrike – Convert POD data to formatted overstrike text"
---

<p>Pod::Text::Overstrike – Convert POD data to formatted overstrike text</p> <h2>SYNOPSIS</h2>
<pre><code>    use Pod::Text::Overstrike;
    my $parser = Pod::Text::Overstrike-&gt;new (sentence =&gt; 0, width =&gt; 78);
    # Read POD from STDIN and write to STDOUT.
    $parser-&gt;parse_from_filehandle;
    # Read POD from file.pod and write to file.txt.
    $parser-&gt;parse_from_file ('file.pod', 'file.txt');</code></pre><h2>DESCRIPTION</h2>
<p>Pod::Text::Overstrike is a simple subclass of Pod::Text that highlights output text using overstrike sequences, in a manner similar to nroff. Characters in bold text are overstruck (character, backspace, character) and characters in underlined text are converted to overstruck underscores (underscore, backspace, character). This format was originally designed for hard-copy terminals and/or line printers, yet is readable on soft-copy (CRT) terminals.</p>
<p>Overstruck text is best viewed by page-at-a-time programs that take advantage of the terminal's <b>stand-out</b> and <i>underline</i> capabilities, such as the less program on Unix.</p>
<p>Apart from the overstrike, it in all ways functions like Pod::Text. See Pod::Text for details and available options.</p> <h2>BUGS</h2>
<p>Currently, the outermost formatting instruction wins, so for example underlined text inside a region of bold text is displayed as simply bold. There may be some better approach possible.</p> <h2>COMPATIBILITY</h2>
<p>Pod::Text::Overstrike 1.01 (based on Pod::Parser) was the first version of this module included with Perl, in Perl 5.6.1.</p>
<p>The current API based on Pod::Simple was added in Pod::Text::Overstrike 2.00, included in Perl 5.9.3.</p>
<p>Several problems with wrapping and line length were fixed as recently as Pod::Text::Overstrike 6.0.0.</p>
<p>This module inherits its API and most behavior from Pod::Text, so the details in &quot;COMPATIBILITY&quot; in Pod::Text also apply. Pod::Text and Pod::Text::Overstrike have had the same module version since 4.00, included in Perl 5.23.7. (They unfortunately diverge in confusing ways prior to that.)</p> <h2>CAVEATS</h2>
<p>Line wrapping is done only at ASCII spaces and tabs, rather than using a correct Unicode-aware line wrapping algorithm.</p> <h2>AUTHOR</h2>
<p>Originally written by Joe Smith &lt;Joe.Smith@inwap.com&gt;, using the framework created by Russ Allbery &lt;rra@cpan.org&gt;. Subsequently updated by Russ Allbery.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2000 Joe Smith &lt;Joe.Smith@inwap.com&gt;</p>
<p>Copyright 2001, 2004, 2008, 2014, 2018-2019, 2022, 2024, 2026 Russ Allbery &lt;rra@cpan.org&gt;</p>
<p>This program is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Pod::Text, Pod::Simple</p>
<p>The current version of this module is always available from its web site at &lt;https://www.eyrie.org/~eagle/software/podlators/&gt;. It is also part of the Perl core distribution as of 5.6.0.</p>
