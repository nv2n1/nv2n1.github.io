---
title: "httpindex(1)"
name: "httpindex"
section: "1"
letter: "h"
url: "/docs/linux/man/1-httpindex/"
description: "httpindex – HTTP front-end for SWISH++ indexer"
---

<p>httpindex – HTTP front-end for SWISH++ indexer</p> <h2>SYNOPSIS</h2>
<pre><code>wget [ options ] URL... 2&gt;&amp;1 | httpindex [ options ]</code></pre><h2>DESCRIPTION</h2>
<p><b>httpindex</b> is a front-end for <b><a href="/docs/linux/man/1-index/">index++</a></b>(1) to index files copied from remote servers using <b><a href="/docs/linux/man/1-wget/">wget</a></b>(1). The files (in a copy of the remote directory structure) can be kept, deleted, or replaced with their descriptions after indexing.</p> <h2>OPTIONS</h2> <h3>wget Options</h3>
<p>The <b><a href="/docs/linux/man/1-wget/">wget</a></b>(1) options that are <b>required</b> are: <b>-A</b>, <b>-nv</b>, <b>-r</b>, and <b>-x</b>; the ones that are <b>highly recommended</b> are: <b>-l</b>, <b>-nh</b>, <b>-t</b>, and <b>-w</b>. (See the EXAMPLE.)</p> <h3>httpindex Options</h3>
<p><b>httpindex</b> accepts the same short options as <b><a href="/docs/linux/man/1-index/">index++</a></b>(1) except for <b>-H</b>, <b>-I</b>, <b>-l</b>, <b>-r</b>, <b>-S</b>, and <b>-V</b>.</p>
<p>The following options are unique to <b>httpindex</b>:</p>
<dl> 
<dt><b>-d</b></dt> 
<dd>Replace the text of local copies of retrieved files with their descriptions after they have been indexed. This is useful to display file descriptions in search results without having to have complete copies of the remote files thus saving filesystem space. (See the extract_description() function in <b>WWW</b>(3) for details about how descriptions are extracted.)</dd> 
<dt><b>-D</b></dt> 
<dd>Delete the local copies of retrieved files after they have been indexed. This prevents your local filesystem from filling up with copies of remote files.</dd>
</dl> <h2>EXAMPLE</h2>
<p>To index all HTML and text files on a remote web server keeping descriptions locally:</p>
 <pre>wget -A html,txt -linf -t2 -rxnv -nh -w2 http://www.foo.com 2&gt;&amp;1 |
httpindex -d -e'html:*.html,text:*.txt'
</pre> 
<p>Note that you need to redirect <b><a href="/docs/linux/man/1-wget/">wget</a></b>(1)'s output from standard error to standard output in order to pipe it to <b>httpindex</b>.</p> <h2>EXIT STATUS</h2>
<p>Exits with a value of zero only if indexing completed sucessfully; non-zero otherwise.</p> <h2>CAVEATS</h2>
<p>In addition to those for <b><a href="/docs/linux/man/1-index/">index++</a></b>(1), <b>httpindex</b> does not correctly handle the use of multiple <b>-e</b>, <b>-E</b>, <b>-m</b>, or <b>-M</b> options (because the Perl script uses the standard GetOpt::Std package for processing command-line options that doesn't). The last of any of those options ``wins.''</p>
<p>The work-around is to use multiple values for those options seperated by commas to a single one of those options. For example, if you want to do:</p>
 <pre>httpindex -e'html:*.html' -e'text:*.txt'
</pre> 
<p>do this instead:</p>
 <pre>httpindex -e'html:*.html,text:*.txt'
</pre> 
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-index/">index++</a></b>(1), <b><a href="/docs/linux/man/1-wget/">wget</a></b>(1), <b>WWW</b>(3)</p> <h2>AUTHOR</h2>
<p>Paul J. Lucas &lt;<i>pauljlucas@mac.com</i>&gt;</p>
