---
title: "hfst-guess(1)"
name: "hfst-guess"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hfst-guess/"
description: "hfst-guess – =Use a guesser (and generator) to guess analyses or inflectional"
---

<p>hfst-guess – =Use a guesser (and generator) to guess analyses or inflectional</p> <h2>SYNOPSIS</h2>
<pre><code>hfst-guess [OPTIONS...] [INFILE]</code></pre><h2>DESCRIPTION</h2>
<p>Use a guesser (and generator) to guess analyses or inflectional paradigms of unknown words.</p> <h3>Common options:</h3>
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
<dt><b>-f</b>, <b>--model-form-filename</b></dt> 
<dd>Inflectional information for generated model forms is read from this file.</dd> 
<dt><b>-n</b>, <b>--max-number-of-guesses</b></dt> 
<dd>Maximal number of analysis per word form (5 by default).</dd> 
<dt><b>-m</b> <b>--max-number-of-forms</b></dt> 
<dd>Maximal number of generated model forms per guess (2 by default).</dd> 
<dt><b>-g</b> <b>--generate-threshold</b></dt> 
<dd>Generate only forms whose weight is better than the weight of the of the best form plus this threshold. (50 by default).</dd>
</dl>
<p>The guesser and generator should be constructed using the tool hfst-guessify, which can compile a guesser and generator from a morphological analyzer. hfst-guessify packages the guesser and generator in the same fst-file.</p>
<p>If option <b>-f</b> is used, but a generator has not been compiled with the guesser, a generator will be compiled, which will increase load time.</p>
<p>If OUTFILE or INFILE is missing or -, standard streams will be used.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;hfst-bugs@helsinki.fi&gt; or directly to our bug tracker at: &lt;https://github.com/hfst/hfst/issues&gt;</p>
<p>hfst-guess home page: &lt;https://github.com/hfst/hfst/wiki/HfstGuess&gt; <br/> General help using HFST software: &lt;https://github.com/hfst/hfst/wiki&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2017 University of Helsinki, License GPLv3: GNU GPL version 3 &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
