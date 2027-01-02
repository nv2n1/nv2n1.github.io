---
title: "nextword(1)"
name: "nextword"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nextword/"
description: "nextword – display next predicted words (in reverse order)"
---

<p><br/> nextword</p> <h2>NAME</h2><p> nextword <br/> - display next predicted words (in reverse order)</p> <h2>SYNOPSIS</h2>
<pre><code>nextword [-t] [-r] [-s spname] [-v] {prefix}</code></pre><h2>DESCRIPTION</h2>
<p>Given a partial (part of) sentence from the end, it outputs the next words allowed in the specified grammar.</p>
<p><i>.dfa</i>, <i>.dict</i> and <i>.term</i> files are needed to execute. They can be generated from <i>.grammar</i> and <i>.voca</i> file by <b>mkdfa</b>.</p>
<p>Please note that the latter part of sentence should be given, since the main 2nd pass does a right-to-left parsing.</p> <h2>OPTIONS</h2>
<p><b> -t </b></p>
<p>Input / Output in category name. (default: word)</p>
<p><b> -r </b></p>
<p>Enter in reverse order</p>
<p><b> -s </b> <i>spname</i></p>
<p>the name string of short-pause word to be supressed (default: &quot;sp&quot;)</p>
<p><b> -v </b></p>
<p>Debug output.</p> <h2>EXAMPLES</h2>
<p>Exmple output of a sample grammar &quot;fruit&quot;:</p>
 <pre>% <b>nextword</b> fruit
Stat: init_voca: read 36 words
Reading in term file (optional)...done
15 categories, 36 words
DFA has 26 nodes and 42 arcs
-----
command completion is disabled
-----
wseq &gt; A BANANA &lt;/s&gt;
[wseq: A BANANA &lt;/s&gt;]
[cate: (NUM_1|NUM_1|A|A) FRUIT_SINGULAR NS_E]
PREDICTED CATEGORIES/WORDS:
                    NS_B (&lt;s&gt; )
                    HAVE (HAVE )
                    WANT (WANT )
                    NS_B (&lt;s&gt; )
                    HAVE (HAVE )
                    WANT (WANT )</pre>  <h2>SEE ALSO</h2>
<p><b> mkdfa </b>( 1 ) , <b> generate </b>( 1 ) , <b> accept_check </b>( 1 )</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1997-2000 Information-technology Promotion Agency, Japan</p>
<p>Copyright (c) 1991-2008 Kawahara Lab., Kyoto University</p>
<p>Copyright (c) 2000-2005 Shikano Lab., Nara Institute of Science and Technology</p>
<p>Copyright (c) 2005-2008 Julius project team, Nagoya Institute of Technology</p> <h2>LICENSE</h2>
<p>The same as Julius.</p>
