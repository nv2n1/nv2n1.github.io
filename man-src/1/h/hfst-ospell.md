---
title: "hfst-ospell(1)"
name: "hfst-ospell"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hfst-ospell/"
description: "hfst-ospell – Spell checker tool based on HFST"
---

<p>hfst-ospell – Spell checker tool based on HFST</p> <h2>SYNOPSIS</h2>
<pre><code>hfstospell [OPTIONS] [ZHFST-ARCHIVE]</code></pre><h2>DESCRIPTION</h2>
<p>Use automata in ZHFST-ARCHIVE or from OPTIONS to check and correct</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print this help message</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version information</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Be verbose</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Don't be verbose (default)</dd> 
<dt><b>-s</b>, <b>--silent</b></dt> 
<dd>Same as quiet</dd> 
<dt><b>-a</b>, <b>--analyse</b></dt> 
<dd>Analyse strings and corrections</dd> 
<dt><b>-n</b>, <b>--limit</b>=<i>N</i></dt> 
<dd>Show at most N suggestions</dd> 
<dt><b>-w</b>, <b>--max-weight</b>=<i>W</i></dt> 
<dd>Suppress corrections with weights above W</dd> 
<dt><b>-b</b>, <b>--beam</b>=<i>W</i></dt> 
<dd>Suppress corrections worse than best candidate by more than W</dd> 
<dt><b>-t</b>, <b>--time-cutoff</b>=<i>T</i></dt> 
<dd>Stop trying to find better corrections after T seconds (T is a float)</dd> 
<dt><b>-S</b>, <b>--suggest</b></dt> 
<dd>Suggest corrections to mispellings</dd> 
<dt><b>-X</b>, <b>--real-word</b></dt> 
<dd>Also suggest corrections to correct words</dd> 
<dt><b>-m</b>, <b>--error-model</b></dt> 
<dd>Use this error model (must also give lexicon as option)</dd> 
<dt><b>-l</b>, <b>--lexicon</b></dt> 
<dd>Use this lexicon (must also give erro model as option)</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to hfst-bugs@helsinki.fi</p>
<p>hfstospell 0.5.0 copyright (C) 2009 - 2018 University of Helsinki</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>hfst-ospell</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>hfst-ospell</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info hfst-ospell</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
