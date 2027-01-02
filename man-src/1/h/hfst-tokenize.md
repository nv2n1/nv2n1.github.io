---
title: "hfst-tokenize(1)"
name: "hfst-tokenize"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hfst-tokenize/"
description: "hfst-tokenize – =perform matching/lookup on text streams"
---

<p>hfst-tokenize – =perform matching/lookup on text streams</p> <h2>SYNOPSIS</h2>
<pre><code>hfst-tokenize [--segment | --xerox | --cg | --giella-cg] [OPTIONS...] RULESET</code></pre><h2>DESCRIPTION</h2>
<p>perform matching/lookup on text streams</p> <h3>Common options:</h3>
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
<dt><b>-n</b>, <b>--newline</b></dt> 
<dd>Newline as input separator (default is blank line)</dd> 
<dt><b>-a</b>, <b>--print-all</b></dt> 
<dd>Print nonmatching text</dd> 
<dt><b>-w</b>, <b>--print-weight</b></dt> 
<dd>Print weights (overrides earlier <b>-W</b> option)</dd> 
<dt><b>-W</b>, <b>--no-weights</b></dt> 
<dd>Don't print weights (default; overrides earlier <b>-w</b>, or <b>-w</b> implied by <b>-g</b>, options)</dd> 
<dt><b>-m</b>, <b>--tokenize-multichar</b> Tokenize multicharacter symbols</dt> 
<dd>(by default only one utf-8 character is tokenized at a time regardless of what is present in the alphabet)</dd> 
<dt><b>-b</b>, <b>--beam</b>=<i>B</i></dt> 
<dd>Output only analyses whose weight is within B from best result</dd> 
<dt><b>-tS</b>, <b>--time-cutoff</b>=<i>S</i></dt> 
<dd>Limit search after having used S seconds per input</dd> 
<dt><b>-lN</b>, <b>--weight-classes</b>=<i>N</i></dt> 
<dd>Output no more than N best weight classes (where analyses with equal weight constitute a class</dd> 
<dt><b>-u</b>, <b>--unique</b></dt> 
<dd>Remove duplicate analyses</dd> 
<dt><b>-z</b>, <b>--segment</b></dt> 
<dd>Segmenting / tokenization mode (default)</dd> 
<dt><b>-i</b>, <b>--space-separated</b></dt> 
<dd>Tokenization with one sentence per line, space-separated tokens</dd> 
<dt><b>-x</b>, <b>--xerox</b></dt> 
<dd>Xerox output</dd> 
<dt><b>-c</b>, <b>--cg</b></dt> 
<dd>Constraint Grammar output</dd> 
<dt><b>-S</b>, <b>--superblanks</b></dt> 
<dd>Ignore contents of unescaped [] (cf. apertium-destxt); flush on NUL</dd> 
<dt><b>-g</b>, <b>--giella-cg</b></dt> 
<dd>CG format used in Giella infrastructure (implies <b>-w</b> and <b>-l2</b>, treats @PMATCH_INPUT_MARK@ as subreading separator, expects tags to be Multichar_symbols, flush on NUL)</dd> 
<dt><b>-C</b> <b>--conllu</b></dt> 
<dd>CoNLL-U format</dd> 
<dt><b>-f</b>, <b>--finnpos</b></dt> 
<dd>FinnPos output</dd> 
<dt><b>-L</b>, <b>--visl</b></dt> 
<dd>VISL input and output (implies <b>-W</b>, handles &lt;s&gt; as blocks and &lt;STYLE&gt; inline)</dd>
</dl>
<p>Use standard streams for input and output (for now).</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;hfst-bugs@helsinki.fi&gt; or directly to our bug tracker at: &lt;https://github.com/hfst/hfst/issues&gt;</p>
<p>hfst-tokenize home page: &lt;https://github.com/hfst/hfst/wiki/HfstTokenize&gt; <br/> General help using HFST software: &lt;https://github.com/hfst/hfst/wiki&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2017 University of Helsinki, License GPLv3: GNU GPL version 3 &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
