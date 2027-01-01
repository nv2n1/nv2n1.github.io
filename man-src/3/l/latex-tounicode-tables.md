---
title: "LaTeX::ToUnicode::Tables(3)"
name: "latex-tounicode-tables"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latex-tounicode-tables/"
description: "LaTeX::ToUnicode::Tables – Character tables for LaTeX::ToUnicode"
---

<p>LaTeX::ToUnicode::Tables – Character tables for LaTeX::ToUnicode</p> <h2>VERSION</h2>
<p>version 0.54</p> <h2>CONSTANTS</h2> <h3>@LIGATURES</h3>
<p>Standard TeX character sequences (not \commands) which need to be replaced: &quot;---&quot; with U+2014 (em dash), etc. Includes: em dash, en dash, inverted exclamation, inverted question, left double quote, right double quote, left single quote, right single quote. They are replaced in that order.</p> <h3>%MARKUPS</h3>
<p>Hash where keys are the names of formatting commands like &quot;\tt&quot;, without the backslash, namely: &quot;bf cal em it rm sc sf sl small tt&quot;. Values are the obvious HTML equivalent where one exists, given as the tag name without the angle brackets: &quot;b em i tt&quot;. Otherwise the value is the empty string.</p> <h3>%ARGUMENT_COMMANDS</h3>
<p>Hash where keys are the names of TeX commands taking arguments that we handle, without the backslash, such as &quot;enquote&quot;. Each value is a reference to a list of two strings, the first being the text to insert before the argument, the second being the text to insert after. For example, for &quot;enquote&quot; the value is &quot;[&quot;`&quot;, &quot;'&quot;]&quot;. The inserted text is subject to further replacements.</p>
<p>Three such commands are currently handled: &quot;\emph&quot;, &quot;\enquote&quot;, and &quot;\path&quot; (although &quot;\path&quot; does not require its argument to be in braces, that is the only form we recognize). We also recognize and ignore a few other commands taking arguments, such as &quot;\vadjust&quot; and &quot;\textgreek&quot;. (The idea of ignoring &quot;\textgreek&quot; is that if the argument is UTF-8 Greek characters, most likely they will be rendered fine by the browser or whatever. We can't solve the hyphenation problem.)</p> <h3>%CONTROL_SYMBOLS</h3>
<p>A hash where the keys are non-alphabetic &quot;\command&quot;s (without the backslash), other than accents and special cases. These don't take arguments. Although some of these have Unicode equivalents, such as the &quot;\,&quot; thin space, it seems better to keep the output as simple as possible; small spacing tweaks in TeX aren't usually desirable in plain text or HTML.</p>
<p>The values are single-quoted strings '\x{...}', not double-quoted literal characters &lt;&quot;\x{...}&quot;&gt;, to ease future parsing of the TeX/text/HTML.</p>
<p>This hash is necessary because TeX's parsing rules for control symbols are different from control words: no space or other token is needed to terminate control symbols.</p> <h3>%CONTROL_WORDS</h3>
<p>Keys are names of argument-less commands, such as &quot;\LaTeX&quot; (without the backslash). Values are the replacements, often the empty string.</p> <h3>%SYMBOLS</h3>
<p>Keys are the commands for extended characters, such as &quot;\AA&quot; (without the backslash.)</p> <h3>%ACCENT_SYMBOLS</h3>
<p>Two-level hash of accented characters like &quot;\'{a}&quot;. The keys of this hash are the accent symbols (without the backslash), such as &quot;`&quot; and &quot;'&quot;. The corresponding values are hash references where the keys are the base letters and the values are single-quoted '\x{....}' strings.</p> <h3>%ACCENT_LETTERS</h3>
<p>Same as %ACCENT_SYMBOLS, except the keys are accents that are alphabetic, such as &quot;\c&quot; (without the backslash as always).</p>
<p>As with control sequences, it's necessary to distinguish symbols and alphabetic commands because of the different parsing rules.</p> <h3>%GERMAN</h3>
<p>Character sequences (not necessarily commands) as defined by the package `german'/`ngerman', e.g. &quot;&quot;a&quot; (a with umlaut), &quot;&quot;s&quot; (german sharp s) or &quot;`&quot; (german left quote). Note the missing backslash.</p>
<p>The keys of this hash are the literal character sequences.</p> <h2>AUTHOR</h2>
<p>Gerhard Gossen &lt;gerhard.gossen@googlemail.com&gt;, Boris Veytsman &lt;boris@varphi.com&gt;, Karl Berry &lt;karl@freefriends.org&gt;</p>
<p>&lt;https://github.com/borisveytsman/bibtexperllibs&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2010-2026 Gerhard Gossen, Boris Veytsman, Karl Berry</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl5 programming language system itself.</p>
