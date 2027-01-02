---
title: "RkBgnBun(3)"
name: "rkbgnbun"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rkbgnbun/"
description: "RkBgnBun, RkwBgnBun – convert the reading of a specified length to kanji"
---

<p><b><i>RkBgnBun</i></b>, <b><i>RkwBgnBun</i></b> - convert the reading of a specified length to kanji</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;canna/RK.h&gt;
int RkBgnBun(cxnum, yomi, maxyomi, mode)
int cxnum;
unsigned char *yomi;
int maxyomi;
int mode;
int RkwBgnBun(cxnum, yomi, maxyomi, mode)
int cxnum;
wchar_t *yomi;
int maxyomi;
int mode;</code></pre><h2>DESCRIPTION</h2>
<p><i>RkBgnBun</i> converts the reading <i>yomi</i> with a length of <i>maxyomi</i> bytes to kanji. The reading kana must be adjusted on character boundaries in the EUC code. The context enters the conversion mode, with both the current clause and the current clause set to <b><i>0</i></b>.</p>
<p><i>RkwBgnBun</i> is the similar function to <i>RkBgnBun</i>, but it takes wchar_t argument as <i>yomi</i>. <i>maxyomi</i> represents the length of <i>yomi</i> by characters instead of bytes.</p>
<p><i>mode</i> represents the code conversion candidate to be added to each clause. It is expressed in a bit field width, which can be set to one of the following with <b><i>RK_XFERBITS</i></b>:</p>
 <dl> 
<dt><b><i>RK_XFER</i></b></dt> 
<dd>Hiragana</dd> 
<dt><b><i>RK_HFER</i></b></dt> 
<dd>Single-width character</dd> 
<dt><b><i>RK_KFER</i></b></dt> 
<dd>Katakana</dd> 
<dt><b><i>RK_ZFER</i></b></dt> 
<dd>Double-width character</dd>
</dl> <p>If the number of candidates available for the current clause is N, candidates are added through code conversion by reading the candidates in sequence, from candidate N to candidate N + 1, and so on, starting with the lowest-order bit field. Candidate addition ends when the corresponding bit field equals <b><i>0</i></b>.</p>
 <pre>mode	Candidate
RK_XFER	(KANJI) (HIRAGANA)
(RK_XFER &lt;&lt; RK_XFERBITS) | RK_KFER	(KANJI) (KATAKANA) (HIRAGANA)
(RK_KFER &lt;&lt; RK_XFERBITS) | RK_XFER	(KANJI) (HIRAGANA) (KATAKANA)
</pre> <p>The context enters the conversion mode, from <i>RkBgnBun</i> to <i>RkEndBun(3)</i>. Conversion modes cannot be nested.</p> <h2>RETURN VALUE</h2>
<p>This function returns the number of clauses derived from conversion, or returns <b><i>-1</i></b> if the conversion fails.</p> <h2>SEE ALSO</h2>
<p><b><i>RkEndBun</i></b>(3)</p>
