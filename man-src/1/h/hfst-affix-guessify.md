---
title: "hfst-affix-guessify(1)"
name: "hfst-affix-guessify"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hfst-affix-guessify/"
description: "hfst-affix-guessify – =Create weighted affix guesser from automaton"
---

<p>hfst-affix-guessify – =Create weighted affix guesser from automaton</p> <h2>SYNOPSIS</h2>
<pre><code>hfst-affix-guessify [OPTIONS...] [INFILE]</code></pre><h2>DESCRIPTION</h2>
<p>Create weighted affix guesser from automaton</p> <h3>Common options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help message</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version info</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print verbosely while processing</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Only print fatal erros and requested output</dd> 
<dt><b>-s</b>, <b>--silent</b></dt> 
<dd>Alias of <b>--quiet</b></dd>
</dl> <h3>Input/Output options:</h3>
<dl> 
<dt><b>-i</b>, <b>--input</b>=<i>INFILE</i></dt> 
<dd>Read input transducer from INFILE</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>OUTFILE</i></dt> 
<dd>Write output transducer to OUTFILE</dd>
</dl> <h3>Guesser parameters:</h3>
<dl> 
<dt><b>-D</b>, <b>--direction</b>=<i>DIR</i></dt> 
<dd>set direction of guessing</dd> 
<dt><b>-w</b>, <b>--weight</b>=<i>WEIGHT</i></dt> 
<dd>set weight difference of affix lengths</dd>
</dl>
<p>If OUTFILE or INFILE is missing or -, standard streams will be used. Format of result depends on format of INFILE DIR is either suffix or prefix, or suffix if omitted. WEIGHT is a weight of each arc not in the known suffix or prefix being guessed, as parsed with <a href="/docs/linux/man/3-strtod/">strtod</a>(3), or 1.0 if omitted.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;hfst-bugs@helsinki.fi&gt; or directly to our bug tracker at: &lt;https://github.com/hfst/hfst/issues&gt;</p>
<p>hfst-affix-guessify home page: &lt;https://github.com/hfst/hfst/wiki/HfstAffixGuessify&gt; <br/> General help using HFST software: &lt;https://github.com/hfst/hfst/wiki&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2017 University of Helsinki, License GPLv3: GNU GPL version 3 &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
