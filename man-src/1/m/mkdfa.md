---
title: "mkdfa(1)"
name: "mkdfa"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkdfa/"
description: "mkdfa – grammar compiler"
---

<p><br/> mkdfa</p> <h2>NAME</h2><p> mkdfa <br/> - grammar compiler</p> <h2>SYNOPSIS</h2>
<pre><code>mkdfa [options...] {prefix}</code></pre><h2>DESCRIPTION</h2>
<p><b>mkdfa</b> compiles the Julian format grammar (<i>.grammar</i> and <i>.voca</i>) to Julian native formats (<i>.dfa</i> and <i>.dict</i>). In addition, &quot;<i>.term</i>&quot; will be also generated that stores correspondence of category ID used in the output files to the source category name.</p>
<p>prefix should be the common file name prefix of &quot;<i>.grammar</i>&quot; and &quot;voca&quot; file. From prefix.grammar and prefix.voca file, prefix.dfa, prefix.dict and prefix.term will be output.</p> <h2>OPTIONS</h2>
<p><b> -n </b></p>
<p>Not process dictionary. You can only convert <i>.grammar</i> file to <i>.dfa</i> file without <i>.voca</i> file.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p><b> </b><b></b><b>TMP</b><b> or </b><b></b><b>TEMP</b><b> </b></p>
<p>Set directory to store temporal file. If not specified, one of them on the following list will be used: <i>/tmp</i>, <i>/var/tmp</i>, <i>/WINDOWS/Temp</i>, <i>/WINNT/Temp</i>.</p> <h2>EXAMPLES</h2>
<p>Convert a grammar <i>foo.grammar</i> and <i>foo.voca</i> to <i>foo.dfa</i>, <i>foo.voca</i> and <i>foo.term</i>.</p>
 <h2>SEE ALSO</h2>
<p><b> julius </b>( 1 ) , <b> generate </b>( 1 ) , <b> nextword </b>( 1 ) , <b> accept_check </b>( 1 ) , <b> dfa_minimize </b>( 1 )</p> <h2>DIAGNOSTICS</h2>
<p><b>mkdfa</b> invokes <b>mkfa</b> and <b>dfa_minimize</b> internally. They should be placed at the same directory as <b>mkdfa</b>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1997-2000 Information-technology Promotion Agency, Japan</p>
<p>Copyright (c) 1991-2008 Kawahara Lab., Kyoto University</p>
<p>Copyright (c) 2000-2005 Shikano Lab., Nara Institute of Science and Technology</p>
<p>Copyright (c) 2005-2008 Julius project team, Nagoya Institute of Technology</p> <h2>LICENSE</h2>
<p>The same as Julius.</p>
