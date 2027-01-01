---
title: "kakasi-pykakasi(1)"
name: "kakasi-pykakasi"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kakasi-pykakasi/"
description: "kakasi-pykakasi – Kana kanji simple inversion"
---

<p>kakasi-pykakasi – Kana kanji simple inversion</p> <h2>SYNOPSIS</h2>
<pre><code>kakasi-pykakasi [-h] [-v] [-I INFILE] [-O OUTFILE] [-w] [-r {k,h,p}] [-s] [-S SEPARATOR] [-f] [-C] [-U] [-E {a,N}] [-J {a,H,K,N}] [-K {a,H,N}] [-H {a,K,N}] [-a {E,N}]</code></pre><h2>DESCRIPTION</h2>
<p>kakasi implementation on Python</p> <h3>Executable Options</h3>
<dl> 
<dt><b>--version</b>, <b>-v</b></dt> 
<dd>Display version</dd> 
<dt><b>--help</b>, <b>-h</b></dt> 
<dd>Display help text</dd> 
<dt><b>--input</b>, <b>-i</b> &lt;filename&gt;</dt> 
<dd>input file name (default STDIN)</dd> 
<dt><b>--output</b>, <b>-o</b> &lt;filename&gt;</dt> 
<dd>output file name (default STDOUT)</dd>
</dl> <h3>Mode Options</h3>
<dl> 
<dt><b>--wakati</b>, <b>-w</b></dt> 
<dd>wakati gaki mode</dd> 
<dt><b>-f</b></dt> 
<dd>furigana mode  </dd>
</dl> <h3>Conversion Options</h3>
<p>These switch alphabets are derived from original Kakasi.</p>
<p>Each option character means character sets as follows:</p>
<p>Character Sets</p>
<p>a: ascii j: jisroman g: graphic k: kana
<br/>
(j,k defined in jisx0201)</p><p>E: kigou K: katakana H: hiragana J: kanji <br/> (E,K,H,J defined in jisx0208)</p> <dl> 
<dt><b>-K</b> &lt;a|H|N&gt;</dt> 
<dd>How convert Katakana to: a,H,None</dd> 
<dt><b>-H</b> &lt;a|K|N&gt;</dt> 
<dd>How convert Hiragana to: a,K,None</dd> 
<dt><b>-J</b> &lt;a|H|K|N&gt;</dt> 
<dd>How convert Kanji to: a,H,K,None</dd> 
<dt><b>-a</b> &lt;E|N&gt;</dt> 
<dd>How convert ASCII Roman to: E,None</dd> 
<dt><b>-E</b> &lt;a|N&gt;</dt> 
<dd>How convert JIS Roman to: a,None  </dd>
</dl> <h3>Behavior Options</h3>
<dl> 
<dt><b>-U</b></dt> 
<dd>Output characters in uppercase</dd> 
<dt><b>-C</b></dt> 
<dd>Capitalize first roman character of each words</dd> 
<dt><b>--space</b>, <b>-s</b></dt> 
<dd>Insert space character between words</dd> 
<dt><b>--roman</b>, <b>-r</b> &lt;h|k|p&gt;</dt> 
<dd>Roman word conversion rule. It takes following keywords:</dd>
</dl> <dl> 
<dt>h</dt> 
<dd>hepburn</dd> 
<dt>k</dt> 
<dd>kunrei</dd> 
<dt>p</dt> 
<dd>passport</dd>
</dl> <dl> 
<dt><b>--separator</b>, <b>-S</b> &lt;character&gt;</dt> 
<dd>Specify separator character for inserting between words  </dd>
</dl> <h3>Exit status</h3>
<p>Command line executable return codes:</p>
<dl> 
<dt>0</dt> 
<dd>convert successful</dd>
</dl>
