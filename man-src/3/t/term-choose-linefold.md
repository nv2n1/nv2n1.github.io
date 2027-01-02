---
title: "Term::Choose::LineFold(3)"
name: "term-choose-linefold"
section: "3"
letter: "t"
url: "/docs/linux/man/3-term-choose-linefold/"
description: "Term::Choose::LineFold"
---

<p>Term::Choose::LineFold</p> <h2>VERSION</h2>
<p>Version 1.782</p> <h2>DESCRIPTION</h2>
<p><i>Width</i> in this context refers to the number of occupied columns of a character string on a terminal with a monospaced font.</p>
<p>By default ambiguous width characters are treated as half width. If the environment variable &quot;TC_AMBIGUOUS_WIDTH_IS_WIDE&quot; is set to a true value, ambiguous width characters are treated as full width.</p>
<p>If the optional Term::Choose::LineFold::XS module is installed, its functions will be used automatically in place of the pure-Perl implementations, providing faster performance.</p> <h2>EXPORT</h2>
<p>Nothing by default.</p>

<pre>    use Term::Choose::LineFold qw( print_columns );
</pre> <h2>FUNCTIONS</h2> <h3>print_columns</h3>
<p>Get the number of occupied columns of a character string on a terminal.</p>
<p>The string passed to this function is a decoded string, free of control characters, non-characters, and surrogates.</p>

<pre>    $print_width = print_columns( $string );
</pre> <h3>line_fold</h3>
<p>Fold a string.</p>
<p>This function accepts a decoded string. Control characters (excluding vertical spaces), non-characters, and surrogates are removed before the string is folded. Changes are applied to a copy; the passed string is unchanged.</p>

<pre>    $folded_string = line_fold( $string );
    $folded_string = line_fold( $string, { width =&gt; 120, color =&gt; 1 } );
</pre>
<p><i>Options</i></p>
<dl> 
<dt>width</dt> 
<dd>If not set, defaults to the terminal width. <p><i>width</i> is 1 or greater.</p> </dd> 
<dt>init_tab</dt> 
<dd>Sets the initial tab inserted at the beginning of paragraphs. If a value consisting of &quot;/^[0-9]+$/&quot; is provided, the tab will be that number of spaces. Otherwise, the provided value is used directly as the tab. By default, no initial tab is inserted. If the initial tab is longer than half the available width, it will be cut to half the available width.</dd> 
<dt>subseq_tab</dt> 
<dd>Sets the subsequent tab inserted at the beginning of all broken lines (excluding paragraph beginnings). If a value consisting of &quot;/^[0-9]+$/&quot; is provided, the tab will be that number of spaces. Otherwise, the provided value is used directly as the tab. By default, no subsequent tab is inserted. If the subsequent tab is longer than half the available width, it will be cut to half the available width.</dd> 
<dt>truncate_long_tabs</dt> 
<dd>If enabled (default), <i>init_tab</i> and <i>subseq_tab</i> are truncated if they exceed half of the terminal width.</dd> 
<dt>color</dt> 
<dd>Enables support for ANSI SGR escape sequences. If enabled, all zero-width no-break spaces (0xfeff) are removed. <p><i>color</i> is 0 or 1.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Matthäus Kiem &lt;cuer2s@gmail.com&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (C) 2025-2026 Matthäus Kiem.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl 5.10.0. For details, see the full text of the licenses in the file LICENSE.</p>
