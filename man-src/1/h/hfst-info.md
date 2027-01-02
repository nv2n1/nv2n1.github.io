---
title: "hfst-info(1)"
name: "hfst-info"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hfst-info/"
description: "hfst-info – =show or test HFST versions and features"
---

<p>hfst-info – =show or test HFST versions and features</p> <h2>SYNOPSIS</h2>
<pre><code>hfst-info [OPTIONS...] [INFILE]</code></pre><h2>DESCRIPTION</h2>
<p>show or test HFST versions and features</p> <h3>Common options:</h3>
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
</dl> <h3>Test features:</h3>
<dl> 
<dt><b>-a</b>, <b>--atleast-version</b>=<i>MVER</i></dt> 
<dd>require at least MVER version of HFST</dd> 
<dt><b>-e</b>, <b>--exact-version</b>=<i>EVER</i></dt> 
<dd>require exactly EVER version of HFST</dd> 
<dt><b>-m</b>, <b>--max-version</b>=<i>UVER</i></dt> 
<dd>require at most UVER version of HFST</dd> 
<dt><b>-f</b>, <b>--requirefeature</b>=<i>FEAT</i></dt> 
<dd>require named FEAT support from HFST</dd>
</dl>
<p>MVER, EVER or UVER version vectors must be composed of one to three full stop separated runs of digits. FEAT should be name of feature supported by HFST, such as SFST, foma or openfst</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;hfst-bugs@helsinki.fi&gt; or directly to our bug tracker at: &lt;https://github.com/hfst/hfst/issues&gt;</p>
<p>hfst-info home page: &lt;https://github.com/hfst/hfst/wiki/HfstInfo&gt; <br/> General help using HFST software: &lt;https://github.com/hfst/hfst/wiki&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2017 University of Helsinki, License GPLv3: GNU GPL version 3 &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
