---
title: "accept_check(1)"
name: "accept_check"
section: "1"
letter: "a"
url: "/docs/linux/man/1-accept_check/"
description: "accept_check – Check whether a grammar accept / reject given word sequences"
---

<p><br/> accept_check</p> <h2>NAME</h2><p> accept_check <br/> - Check whether a grammar accept / reject given word sequences</p> <h2>SYNOPSIS</h2>
<pre><code>accept_check [-t] [-s spname] [-v] {prefix}</code></pre><h2>DESCRIPTION</h2>
<p><b>accept_check</b> is a tool to check whether a sentence can be accepted or rejected on a grammar (<i>prefix.dfa</i> and <i>prefix.dict</i>). The sentence should be given from standard input. You can do a batch check by preparing all test sentence at each line of a text file, and give it as standard input of <b>accept_check</b>.</p>
<p>This tool needs .dfa, .dict and .term files. You should convert a written grammar file to generate them by <b>mkdfa</b>.</p>
<p>A sentence should be given as space-separated word sequence. It may be required to add head / tail silence word like sil, depending on your grammar. And should not contain a short-pause word.</p>
<p>When a word belongs to various category in a grammar, <b>accept_check</b> will check all the possible sentence patterns, and accept it if any of those is acceptable.</p> <h2>OPTIONS</h2>
<p><b> -t </b></p>
<p>Use category name as input instead of word.</p>
<p><b> -s </b> <i>spname</i></p>
<p>Short-pause word name to be skipped. (default: &quot;sp&quot;)</p>
<p><b> -v </b></p>
<p>Debug output.</p> <h2>EXAMPLES</h2>
<p>An output for &quot;date&quot; grammar:</p>
 <pre>% echo '&lt;s&gt; NEXT SUNDAY &lt;/s&gt;' | accept_check date
Reading in dictionary...
143 words...done
Reading in DFA grammar...done
Mapping dict item &lt;-&gt; DFA terminal (category)...done
Reading in term file (optional)...done
27 categories, 143 words
DFA has 35 nodes and 71 arcs
-----
wseq: &lt;s&gt; NEXT SUNDAY &lt;/s&gt;
cate: NS_B (NEXT|NEXT) (DAYOFWEEK|DAYOFWEEK|DAY|DAY) NS_E
accepted</pre>  <h2>SEE ALSO</h2>
<p><b> mkdfa </b>( 1 ) , <b> generate </b>( 1 ) , <b> nextword </b>( 1 )</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1997-2000 Information-technology Promotion Agency, Japan</p>
<p>Copyright (c) 1991-2008 Kawahara Lab., Kyoto University</p>
<p>Copyright (c) 2000-2005 Shikano Lab., Nara Institute of Science and Technology</p>
<p>Copyright (c) 2005-2008 Julius project team, Nagoya Institute of Technology</p> <h2>LICENSE</h2>
<p>The same as Julius.</p>
