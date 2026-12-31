---

title: "quest(1)"
name: "quest"
section: "1"
letter: "q"
url: "/docs/linux/man/1-quest/"
description: "quest – Xapian command line search tool"
---

<p>quest – Xapian command line search tool</p> <h2>SYNOPSIS</h2>
<pre><code>quest [OPTIONS] 'QUERY'</code></pre><h2>DESCRIPTION</h2>
<p>quest - Xapian command line search tool</p>
<p>NB: QUERY should be quoted to protect it from the shell.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b>, <b>--db</b>=<i>DIRECTORY</i></dt> 
<dd>database to search (multiple databases may be specified)</dd> 
<dt><b>-m</b>, <b>--msize</b>=<i>MSIZE</i></dt> 
<dd>maximum number of matches to return</dd> 
<dt><b>-c</b>, <b>--check-at-least</b>=<i>HOWMANY</i></dt> 
<dd>minimum number of matches to check</dd> 
<dt><b>-s</b>, <b>--stemmer</b>=<i>LANG</i></dt> 
<dd>set the stemming language, the default is 'english' (pass 'none' to disable stemming). Valid stemmers: arabic, armenian, basque, catalan, danish, dutch, earlyenglish, english, finnish, french, german, german2, hungarian, indonesian, irish, italian, kraaij_pohlmann, lithuanian, lovins, nepali, norwegian, porter, portuguese, romanian, russian, spanish, swedish, tamil, turkish</dd> 
<dt><b>-S</b>, <b>--stem-strategy</b>=<i>STRATEGY</i></dt> 
<dd>set the stemming strategy (default: some). Valid strategies: all, all_z, none, some, some_full_pos</dd> 
<dt><b>-p</b>, <b>--prefix</b>=<i>PFX</i>:TERMPFX</dt> 
<dd>add a prefix</dd> 
<dt><b>-b</b>, <b>--boolean-prefix</b>=<i>PFX</i>:TERMPFX</dt> 
<dd>add a boolean prefix</dd> 
<dt><b>-f</b>, <b>--flags</b>=<i>FLAG1[</i>,FLAG2]...</dt> 
<dd>specify QueryParser flags (default: default). Valid flags: accumulate, auto_multiword_synonyms, auto_synonyms, boolean, boolean_any_case, cjk_ngram, default, lovehate, ngrams, no_positions, partial, phrase, pure_not, spelling_correction, synonym, wildcard</dd> 
<dt><b>-o</b>, <b>--default-op</b>=<i>OP</i></dt> 
<dd>specify QueryParser default operator (default: or). Valid operators: and, elite_set, max, near, or, phrase, synonym</dd> 
<dt><b>-w</b>, <b>--weight</b>=<i>SCHEME</i></dt> 
<dd>specify weighting scheme to use (default: bm25). Valid schemes: bb2, bm25, bm25+, bool, coord, dlh, dph, ifb2, ineb2, inl2, lm, pl2, pl2+, tfidf, trad</dd> 
<dt><b>-F</b>, <b>--freqs</b></dt> 
<dd>show query term frequencies</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
