---
title: "hfst-pair-test(1)"
name: "hfst-pair-test"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hfst-pair-test/"
description: "hfst-pair-test – =pair test for a twolc rule file."
---

<p>hfst-pair-test – =pair test for a twolc rule file.</p> <h2>SYNOPSIS</h2>
<pre><code>hfst-pair-test [OPTIONS...] [INFILE]</code></pre><h2>DESCRIPTION</h2>
<p>pair test for a twolc rule file.</p> <h3>Common options:</h3>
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
<dd>Read input rule file from INFILE</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>OUTFILE</i></dt> 
<dd>Write test output to OUTFILE</dd> 
<dt><b>-N</b> <b>--negative-test</b></dt> 
<dd>Test fails if any of the pair strings is accepted.</dd> 
<dt><b>-X</b> <b>--xerox-mode</b></dt> 
<dd>In xerox mode, test cases are harvested from a twolc source file.</dd>
</dl> <h3>Pair test options:</h3>
<dl> 
<dt><b>-I</b>, <b>--input-strings</b>=<i>SFILE</i></dt> 
<dd>Read pair test strings from SFILE</dd>
</dl>
<p>If SFILE is missing, the test pair strings are read from STDIN. If OUTFILE is missing, test output is written to STDOUT.</p>
<p>The rule file is tested using correspondences given as pair strings, e.g. &quot;e a r l y:i e r&quot;. Every pair string is tested using every rule and the program prints information about correspondences that are incorrectly allowed or disallowed.</p>
<p>The test pair string files contain one pair string/line. Lines where the first non-white-space character is &quot;!&quot; are considered comment lines and skipped.</p>
<p>There are three test modes positive, negative and Xerox mode. In positive mode, all of the pair strings should be allowed and in negative mode they should be disallowed. In Xerox mode the cases are read from a twolc source file and both positive and negative cases can occur.</p>
<p>Ordinarily, positive test mode is in use. Option <b>-N</b> switches to negative test mode. The exit code for a successful test is 0. The exit code is 1 otherwise. A successful test will print &quot;Test passed&quot;. A failing test prints &quot;Test failed&quot; and information about pair strings that are handled incorrectly.</p>
<p>In positive test mode (i.e. without option <b>-N</b>), if a pair string is not accepted, the names of the rules that reject it are printed as well as the positions in the string where the rules run out of possible transitions. In negative mode, only the strings that are allowed are printed.</p>
<p>In Xerox mode, the input should be a twolc file. Tests consist of two lines: an input form and an output form. The test cases are specialized comments prefixed with either '!!???' or '!!$' depeding on whether the pair should succeed or fail. An example of a positive test:</p>
<p>!!??? earlYer !!??? earlier</p>
<p>An example of a negative test:</p>
<p>!!$ earlYer !!$ earlyer</p>
<p>In silent mode (<b>-s</b>), the program won't print anything. Only the exit code tells whether the test was successful or not.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;hfst-bugs@helsinki.fi&gt; or directly to our bug tracker at: &lt;https://github.com/hfst/hfst/issues&gt;</p>
<p>hfst-pair-test home page: &lt;https://github.com/hfst/hfst/wiki/HfstPairTest&gt; <br/> General help using HFST software: &lt;https://github.com/hfst/hfst/wiki&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2017 University of Helsinki, License GPLv3: GNU GPL version 3 &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
