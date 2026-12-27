---
title: "groff_rfc1345(7)"
name: "groff_rfc1345"
section: "7"
letter: "g"
url: "/docs/linux/man/7-groff_rfc1345/"
description: "groff_rfc1345 – special character names from RFC 1345 and Vim digraphs"
---

<p>groff_rfc1345 - special character names from RFC 1345 and Vim digraphs</p> <h2>Description</h2>
<p>The file <i>rfc1345.tmac</i> defines special character escape sequences for <i><a href="/docs/linux/man/7-groff/">groff</a></i>(7) based on the glyph mnemonics specified in RFC 1345 and the digraph table of the text editor Vim. Each escape sequence translates to a Unicode code point, and will render correctly if the underlying font is a Unicode font that covers the code point.</p>
<p>For example, “<b>\[Rx]</b>” is the “recipe” or “prescription take” symbol, and maps to the code point U+211E. <i>groff</i> lets you write it as “<b>\[u211E]</b>”, but “<b>\[Rx]</b>” is more mnemonic.</p>
<p>For a list of the glyph names provided, please see the file <i>rfc1345.tmac</i>, which contains definitions of the form</p> <pre>.char \[Rx] \[u211E]    \&quot; PRESCRIPTION TAKE
</pre><p>where <b>.char</b>'s first argument defines a <i>groff</i> special character escape sequence with a mnemonic glyph name, its second argument is a special character escape sequence based on the code point, and the comment describes the glyph defined.</p><p>The RFC 1345 glyph names cover a wide range of Unicode code points, including supplemental Latin, Greek, Cyrillic, Hebrew, Arabic, Hiragana, Katakana, and Bopomofo letters, punctuation, math notation, currency symbols, industrial and entertainment icons, and box-drawing symbols.</p>
<p>The Vim digraph table is largely a subset of RFC 1345 (being limited to two-character mnemonics), but, as a newer implementation, adds several mnemonics not specified in the RFC (Latin capital and small letters W and Y with grave accent, bullet, horizontal ellipsis, quadruple prime, “approaches the limit”, and two mappings each for the Euro and rouble signs). These have also been added to <i>rfc1345.tmac</i>.</p>
<p><i>rfc1345.tmac</i> contains about 1,700 glyph names. It is not an error to load <i>rfc1345.tmac</i> if your font does not have all the glyphs, as long as it contains the glyphs that you actually use in your document.</p>
<p>The RFC 1345 mnemonics are not identical in every case to the mappings for special character glyph names that are built in to <i>groff</i>; for example, “<b>\[&lt;&lt;]</b>” means the “much less than” sign (U+226A) when <i>rfc1345.tmac</i> is not loaded and this special character is not otherwise defined by a document or macro package. <i>rfc1345.tmac</i> redefines “<b>\[&lt;&lt;]</b>” to the “left-pointing double angle quotation mark” (U+00AB). See <i><a href="/docs/linux/man/7-groff_char/">groff_char</a></i>(7) for the full list of predefined special character escape sequences.</p> <h3>Usage</h3>
<p>Load the <i>rfc1345.tmac</i> file. This can be done by either adding “<b>.mso rfc1345.tmac</b>” to your document before the first use of any of the glyph names the macro file defines, or by using the <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1) option “<b>-m rfc1345</b>” from the shell.</p> <h2>Bugs</h2>
<p>As the <i>groff</i> Texinfo manual notes, “[o]nly the current font is checked for ligatures and kerns; neither special fonts nor entities defined with the <b>char</b> request (and its siblings) are taken into account.” Many of the characters defined in <i>rfc1345.tmac</i> are accented Latin letters, and will be affected by this deficiency, <a href="https://savannah.gnu.org/bugs/?59932">producing subpar typography</a>.</p> <h2>Files</h2>
<dl> 
<dt><i>/usr/share/groff/1.24.1/tmac/rfc1345.tmac</i></dt> 
<dd>implements the character mappings.</dd>
</dl> <h2>Authors</h2>
<p><i>rfc1345.tmac</i> was contributed by <a href="mailto:ds26gte@yahoo.com">Dorai Sitaram</a>.</p> <h2>See also</h2>
<p><a href="https://tools.ietf.org/html/rfc1345">RFC 1345</a>, by Keld Simonsen, June 1992.</p>
<p>The Vim digraph table can be listed using the <i><a href="/docs/linux/man/1-vim/">vim</a></i>(1) command “<b>:help digraph-table</b>”.</p>
<p><i><a href="/docs/linux/man/7-groff_char/">groff_char</a></i>(7)</p>
