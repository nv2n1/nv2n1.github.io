---
title: "Text::ANSI::Util(3)"
name: "text-ansi-util"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-ansi-util/"
description: "Text::ANSI::Util – Routines for text containing ANSI color codes"
---

<p>Text::ANSI::Util – Routines for text containing ANSI color codes</p> <h2>VERSION</h2>
<p>This document describes version 0.234 of Text::ANSI::Util (from Perl distribution Text-ANSI-Util), released on 2023-02-27.</p> <h2>SYNOPSIS</h2>
<pre><code> use Text::ANSI::Util qw(
                       ta_add_color_resets
                       ta_detect
                       ta_extract_codes
                       ta_highlight
                       ta_highlight_all
                       ta_length
                       ta_length_height
                       ta_pad
                       ta_split_codes
                       ta_split_codes_single
                       ta_strip
                       ta_substr
                       ta_trunc
                       ta_wrap
                      );
 # detect whether text has ANSI color codes?
 say ta_detect("red");       # =&gt; false
 say ta_detect("\e[31mred"); # =&gt; true
 # calculate length of text (excluding the ANSI color codes)
 say ta_length("red");       # =&gt; 3
 say ta_length("\e[31mred"); # =&gt; 3
 # strip ANSI color codes
 say ta_strip("\e[31mred"); # =&gt; "red"
 # split codes (ANSI color codes are always on the even positions)
 my @parts = ta_split_codes("\e[31mred"); # =&gt; ("", "\e[31m", "red")
 # wrap text to a certain column width, handle ANSI color codes
 say ta_wrap("....", 40);
 # pad (left, right, center) text to a certain width
 say ta_pad("foo", 10);                          # =&gt; "foo       "
 say ta_pad("foo", 10, "left");                  # =&gt; "       foo"
 say ta_pad("foo\nbarbaz\n", 10, "center", "."); # =&gt; "...foo....\n..barbaz..\n"
 # truncate text to a certain width while still passing ANSI color codes
 use Term::ANSIColor;
 my $text = color("red")."red text".color("reset"); # =&gt; "\e[31mred text\e[0m"
 say ta_trunc($text, 5);                            # =&gt; "\e[31mred t\e[0m"
 # highlight the first occurrence of some string within text
 say ta_highlight("some text", "ome", "\e[7m\e[31m");
 # ditto, but highlight all occurrences
 say ta_highlight_all(...);
 # get substring
 my $substr = ta_substr("...", $pos, $len);
 # return text but with substring replaced with replacement
 say ta_substr("...", $pos, $len, $replacement);</code></pre><h2>DESCRIPTION</h2>
<p>This module provides routines for dealing with text that contains ANSI color codes, e.g. for determining its length/width (excluding the color codes), stripping the color codes, extracting the color codes, and so on.</p>
<p>For functions that support wide characters, see Text::ANSI::WideUtil.</p>
<p>Current caveats:</p>
<ul> <li>Other ANSI codes (non-color codes) are ignored <p>These are codes like for altering cursor positions, etc.</p> </li> <li>Single-character CSI (control sequence introducer) currently ignored <p>Only &quot;ESC+[&quot; (two-character CSI) is currently parsed.</p> <p>BTW, in ASCII terminals, single-character CSI is 0x9b. In UTF-8 terminals, it is &quot;0xc2, 0x9b&quot; (2 bytes).</p> </li> <li>Private-mode- and trailing-intermediate character currently not parsed</li> <li>Only color reset code \e[0m is recognized <p>For simplicity, currently multiple SGR parameters inside a single ANSI color code is not parsed. This means that color reset code like &quot;\e[1;0m&quot; or &quot;\e[31;47;0m&quot; is not recognized, only &quot;\e[0m&quot; is. I believe this should not be a problem with most real-world text out there.</p> </li>
</ul> <h2>FUNCTIONS</h2> <h3>ta_add_color_resets(@text) =&gt; LIST</h3>
<p>Make sure that a color reset command (add &quot;\e[0m&quot;) to the end of each element and a replay of all the color codes from the previous element, from the last color reset) to the start of the next element, and so on. Return the new list.</p>
<p>This makes each element safe to be combined with other array of text into a single line, e.g. in a multicolumn/tabular layout. An example:</p>
<p>Without color resets:</p>

<pre> my @col1 = split /\n/, &quot;\e[31mred\nmerah\e[0m&quot;;
 my @col2 = split /\n/, &quot;\e[32mgreen\e[1m\nhijau tebal\e[0m&quot;;
 printf &quot;%s | %s\n&quot;, $col1[0], $col2[0];
 printf &quot;%s | %s\n&quot;, $col1[1], $col2[1];
</pre>
<p>the printed output:</p>

<pre> \e[31mred | \e[32mgreen
 merah\e[0m | \e[1mhijau tebal\e[0m
</pre>
<p>The &quot;merah&quot; text on the second line will become green because of the effect of the last color command printed (&quot;\e[32m&quot;). However, with <b>ta_add_color_resets()</b>:</p>

<pre> my @col1 = ta_add_color_resets(split /\n/, &quot;\e[31mred\nmerah\e[0m&quot;);
 my @col2 = ta_add_color_resets(split /\n/, &quot;\e[32mgreen\e[1m\nhijau tebal\e[0m&quot;);
 printf &quot;%s | %s\n&quot;, $col1[0], $col2[0];
 printf &quot;%s | %s\n&quot;, $col1[1], $col2[1];
</pre>
<p>the printed output (&quot;&lt;...&gt;&quot;) marks the code added by <b>ta_add_color_resets()</b>:</p>

<pre> \e[31mred&lt;\e[0m&gt; | \e[32mgreen\e[1m&lt;\e[0m&gt;
 &lt;\e[31m&gt;merah\e[0m | &lt;\e[32m\e[1m&gt;hijau tebal\e[0m
</pre>
<p>All the cells are printed with the intended colors.</p> <h3>ta_detect($text) =&gt; BOOL</h3>
<p>Return true if $text contains ANSI color codes, false otherwise.</p> <h3>ta_extract_codes($text) =&gt; STR</h3>
<p>This is the opposite of &quot;ta_strip()&quot;, return only the ANSI codes in $text.</p> <h3>ta_highlight($text, $needle, $color) =&gt; STR</h3>
<p>Highlight the first occurrence of $needle in $text with &lt;$color&gt;, taking care not to mess up existing colors.</p>
<p>$needle can be a string or a Regexp object.</p>
<p>Implementation note: to not mess up colors, we save up all color codes from the last reset (&quot;\e[0m&quot;) before inserting the highlight color + highlight text. Then we issue &quot;\e[0m&quot; and the saved up color code to return back to the color state before the highlight is inserted. This is the same technique as described in &quot;ta_add_color_resets()&quot;.</p> <h3>ta_highlight_all($text, $needle, $color) =&gt; STR</h3>
<p>Like &quot;ta_highlight()&quot;, but highlight all occurrences instead of only the first.</p> <h3>ta_length($text) =&gt; INT</h3>
<p>Count the number of characters in $text, while ignoring ANSI color codes. Equivalent to &quot;length(ta_strip($text))&quot;. See also: &quot;ta_mbswidth()&quot; in Text::ANSI::WideUtil.</p> <h3>ta_length_height($text) =&gt; [INT, INT]</h3>
<p>Like &quot;ta_length()&quot;, but also gives height (number of lines). For example, &quot;ta_length_height(&quot;foobar\nb\n&quot;)&quot; gives &quot;[6, 3]&quot;.</p>
<p>See also: &quot;ta_mbswidth_height()&quot; in Text::ANSI::WideUtil.</p> <h3>ta_pad($text, $width[, $which[, $padchar[, $truncate]]]) =&gt; STR</h3>
<p>Return $text padded with $padchar to $width columns. $which is either &quot;r&quot; or &quot;right&quot; for padding on the right (the default if not specified), &quot;l&quot; or &quot;left&quot; for padding on the right, or &quot;c&quot; or &quot;center&quot; or &quot;centre&quot; for left+right padding to center the text.</p>
<p>$padchar is whitespace if not specified. It should be string having the width of 1 column.</p>
<p>Does *not* handle multiline text; you can split text by &quot;/\r?\n/&quot; yourself.</p>
<p>See also: &quot;ta_mbpad()&quot; in Text::ANSI::WideUtil.</p> <h3>ta_split_codes($text) =&gt; LIST</h3>
<p>Split $text to a list containing alternating ANSI color codes and text. ANSI color codes are always on the second element, fourth, and so on. Example:</p>

<pre> ta_split_codes(&quot;&quot;);              # =&gt; ()
 ta_split_codes(&quot;a&quot;);             # =&gt; (&quot;a&quot;)
 ta_split_codes(&quot;a\e[31m&quot;);       # =&gt; (&quot;a&quot;, &quot;\e[31m&quot;)
 ta_split_codes(&quot;\e[31ma&quot;);       # =&gt; (&quot;&quot;, &quot;\e[31m&quot;, &quot;a&quot;)
 ta_split_codes(&quot;\e[31ma\e[0m&quot;);  # =&gt; (&quot;&quot;, &quot;\e[31m&quot;, &quot;a&quot;, &quot;\e[0m&quot;)
 ta_split_codes(&quot;\e[31ma\e[0mb&quot;); # =&gt; (&quot;&quot;, &quot;\e[31m&quot;, &quot;a&quot;, &quot;\e[0m&quot;, &quot;b&quot;)
 ta_split_codes(&quot;\e[31m\e[0mb&quot;);  # =&gt; (&quot;&quot;, &quot;\e[31m\e[0m&quot;, &quot;b&quot;)
</pre>
<p>so you can do something like:</p>

<pre> my @parts = ta_split_codes($text);
 while (my ($text, $ansicode) = splice(@parts, 0, 2)) {
     ...
 }
</pre> <h3>ta_split_codes_single($text) =&gt; LIST</h3>
<p>Like &quot;ta_split_codes()&quot; but each ANSI color code is split separately, instead of grouped together. This routine is currently used internally e.g. for &quot;ta_wrap()&quot; and &quot;ta_highlight()&quot; to trace color reset/replay codes.</p> <h3>ta_strip($text) =&gt; STR</h3>
<p>Strip ANSI color codes from $text, returning the stripped text.</p> <h3>ta_substr($text, $pos, $len[ , $replacement ]) =&gt; STR</h3>
<p>A bit like Perl's &quot;substr()&quot;. If $replacement is not specified, will return the substring. If $replacement is specified, will return $text with the substring replaced by $replacement.</p>
<p>See also: &quot;ta_mbsubstr()&quot; in Text::ANSI::WideUtil.</p> <h3>ta_trunc($text, $width) =&gt; STR</h3>
<p>Truncate $text to $width columns while still including all the ANSI color codes. This ensures that truncated text still reset colors, etc.</p>
<p>Does *not* handle multiline text; you can split text by &quot;/\r?\n/&quot; yourself.</p>
<p>See also: &quot;ta_mbtrunc()&quot; in Text::ANSI::WideUtil.</p> <h3>ta_wrap($text, $width, \%opts) =&gt; STR</h3>
<p>Like Text::WideChar::Util's &quot;wrap()&quot; except handles ANSI color codes. Perform color reset at the end of each line and a color replay at the start of subsequent line so the text is safe for combining in a multicolumn/tabular layout.</p>
<p>Options:</p>
<ul> <li>flindent =&gt; STR <p>First line indent. Currently must not contain ANSI color codes or wide characters.</p> </li> <li>slindent =&gt; STR <p>Subsequent line indent. Currently must not contain ANSI color codes or wide characters.</p> </li> <li>tab_width =&gt; INT (default: 8)</li> <li>pad =&gt; BOOL (default: 0) <p>If set to true, will pad each line to $width. This is convenient if you need the lines padded, saves calls to <b>ta_pad()</b>.</p> </li> <li>return_stats =&gt; BOOL (default: 0) <p>If set to true, then instead of returning the wrapped string, function will return &quot;[$wrapped, $stats]&quot; where $stats is a hash containing some information like &quot;max_word_width&quot;, &quot;min_word_width&quot;.</p> </li> <li>keep_trailing_space =&gt; BOOL (default: 0) <p>If set to true, then trailing space that separates words will be kept at the end of wrapped lines. This option is useful if you want to rejoin the lines later. Without this option set to true, wrapping this line at width=4 (quotes shown):</p>  <pre> &quot;some long   line&quot;
    </pre> <p>will result in:</p>  <pre> &quot;some&quot;
 &quot;long&quot;
 &quot;line&quot;
    </pre> <p>While if this option is set to true, the result will be:</p>  <pre> &quot;some &quot;
 &quot;long &quot;
 &quot;line&quot;
    </pre> </li>
</ul>
<p>Performance: ~500/s on my Core i5 1.7GHz laptop for a ~1KB of text (with zero to moderate amount of color codes).</p>
<p>See also: &quot;ta_mbwrap()&quot; in Text::ANSI::WideUtil.</p> <h2>FAQ</h2> <h3>Why split functionalities of wide character and color support into multiple modules/distributions?</h3>
<p>Performance (see numbers in the function description), dependency (Unicode::GCString is used for wide character support), and overhead (loading Unicode::GCString).</p> <h3>How do I highlight a string case-insensitively?</h3>
<p>You can currently use a regex for the $needle and use the &quot;i&quot; modifier. Example:</p>

<pre> use Term::ANSIColor;
 ta_highlight($text, qr/\b(foo)\b/i, color(&quot;bold red&quot;));
</pre> <h2>HOMEPAGE</h2>
<p>Please visit the project's homepage at &lt;https://metacpan.org/release/Text-ANSI-Util&gt;.</p> <h2>SOURCE</h2>
<p>Source repository is at &lt;https://github.com/perlancar/perl-Text-ANSI-Util&gt;.</p> <h2>SEE ALSO</h2>
<p>String::Pad provides padding function for strings that do not contain ASCII escape codes nor wide characters.</p>
<p>Text::NonWideChar::Util provides some other functions for strings that do not contain ASCII escape codes nor wide characters.</p>
<p>Text::WideChar::Util provides utilities for strings that do not contain ANSI escape codes <i>but</i> contain wide characters.</p>
<p>Text::ANSI::WideUtil provides utilities for strings that contain ANSI escape codes <i>and</i> wide characters.</p> <h2>AUTHOR</h2>
<p>perlancar &lt;perlancar@cpan.org&gt;</p> <h2>CONTRIBUTOR</h2>
<p>Steven Haryanto &lt;stevenharyanto@gmail.com&gt;</p> <h2>CONTRIBUTING</h2>
<p>To contribute, you can send patches by email/via RT, or send pull requests on GitHub.</p>
<p>Most of the time, you don't need to build the distribution yourself. You can simply modify the code, then test via:</p>

<pre> % prove -l
</pre>
<p>If you want to build the distribution (e.g. to try to install it locally on your system), you can install Dist::Zilla, Dist::Zilla::PluginBundle::Author::PERLANCAR, Pod::Weaver::PluginBundle::Author::PERLANCAR, and sometimes one or two other Dist::Zilla- and/or Pod::Weaver plugins. Any additional steps required beyond that are considered a bug and can be reported to me.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2023, 2021, 2016, 2015, 2014, 2013 by perlancar &lt;perlancar@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Text-ANSI-Util&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p>
