---
title: "hfst-guessify(1)"
name: "hfst-guessify"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hfst-guessify/"
description: "hfst-guessify – =Compile a morphological analyzer into a guesser and generator."
---

<p>hfst-guessify – =Compile a morphological analyzer into a guesser and generator.</p> <h2>SYNOPSIS</h2>
<pre><code>hfst-guessify [OPTIONS...] [INFILE]</code></pre><h2>DESCRIPTION</h2>
<p>Compile a morphological analyzer into a guesser and generator.</p> <h3>Common options:</h3>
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
</dl> <h3>Guesser options:</h3>
<dl> 
<dt><b>-p</b>, <b>--default-penalty</b></dt> 
<dd>Give penalty for skipping one symbol of input (1.0 by default).</dd> 
<dt><b>-G</b>, <b>--do-not-compile-generator</b></dt> 
<dd>When compiling the guesser, do not compile a model form generator.</dd>
</dl>
<p>All analyses in the morphological analyzer should have the form: w o r d f o r m POS [GUESS_CATEGORY=CLASS] X Y Z ... where POS is the part-of-speech tag, [GUESS_CATEGORY=CLASS] is an inflectional category marker and X, Y and Z are inflectional markers. The form of the inflectional category marker is fixed. CLASS can be any string, which doesn't contain &quot;]&quot;.</p>
<p>Using the option <b>-d</b> will reduce the size of the guesser file by approximately half, but may substantially increase the load time of the guesser when generating model forms. If you only need to guess analyses of unknown word forms, <b>-d</b> has no effect on load time.</p>
<p>If OUTFILE or INFILE is missing or -, standard streams will be used.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;hfst-bugs@helsinki.fi&gt; or directly to our bug tracker at: &lt;https://github.com/hfst/hfst/issues&gt;</p>
<p>hfst-guessify home page: &lt;https://github.com/hfst/hfst/wiki/HfstGuessify&gt; <br/> General help using HFST software: &lt;https://github.com/hfst/hfst/wiki&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2017 University of Helsinki, License GPLv3: GNU GPL version 3 &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
