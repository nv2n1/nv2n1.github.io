---
title: "psfpages(1)"
name: "psfpages"
section: "1"
letter: "p"
url: "/docs/linux/man/1-psfpages/"
description: "psfpages – list codepages known to the PSF Tools"
---

<p>psfpages – list codepages known to the PSF Tools</p> <h2>SYNOPSIS</h2>
<pre><code>psfpages [codepages]</code></pre><h2>DESCRIPTION</h2>
<p>If run with no arguments, psfpages lists the codepages supported by the psftools utilities.</p>
<p>If one or more codepage names is supplied, psfpages dumps the contents of the mapping tables for the named codepages.</p>
<p>There are currently three sorts of codepage compiled into the psftools: ISO 8859 codepages, referred to by encoding name (eg &quot;8859-1&quot;); numbered codepages, referred to by their number (eg &quot;CP437&quot; or just &quot;437&quot;) and nonstandard codepages. Currently the nonstandard codepages are:</p>
<dl> 
<dt>AMSTRAD</dt> 
<dd>The codepage used by CP/M on the Amstrad PCW, CPC and Spectrum +3.</dd> 
<dt>BBCMICRO</dt> 
<dd>The codepage used by the BBC Micro (covers characters 32-127 only).</dd> 
<dt>PCGEM</dt> 
<dd>The codepage used by GEM on the IBM PC.</dd> 
<dt>PPC437, PPC860, PPC865, PPCGREEK</dt> 
<dd>The codepages used by the character ROM on Amstrad PPC laptops and their desktop counterpart, the Sinclair PC200. These differ slightly from the standard codepages 437, 860 and 865 to avoid confusion between the 'epsilon' and 'element-of' characters.</dd>
</dl>
<p>from Unicode.org, and partly from the *.uni files supplied with the Linux kbd-1.12 utilities. In most cases they have been modified to replace the control code entries with the glyphs that are actually observed in the fonts. For example, compare unicode.org's CP437.TXT with the output of psfpages for codepage 437.</p> <h2>BUGS</h2>
<p>The AMSTRAD character 7Fh (zero without a slash) has been mapped to U+FF10 FULLWIDTH DIGIT ZERO, rather than to U+0030 DIGIT ZERO. This is not ideal, but it avoids the information loss of mapping two different character shapes to the same codepoint.</p>
<p>The PCGEM character 0Ah (bell) has been mapped to U+237E BELL SYMBOL, but it's not the same sort of bell at all; the GEM character is a dingbat, but the Unicode bell is a symbol for a circuit diagram.</p>
<p>Six characters in the PCGEM character set (0DAh to 0DFh) appear not to be used, and display as blank in all known PCGEM fonts. Their mapping entries reflect this status; they will be ignored when a Unicode directory is being created, and set to blank when a PSF is written with this codepage.</p> <h2>AUTHOR</h2>
<p>John Elliott &lt;seasip.webmaster@gmail.com&gt;.</p>
