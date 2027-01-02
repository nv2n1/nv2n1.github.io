---
title: "htmlclean(1)"
name: "htmlclean"
section: "1"
letter: "h"
url: "/docs/linux/man/1-htmlclean/"
description: "htmlclean – a small script to clean up existing HTML"
---

<p>htmlclean – a small script to clean up existing HTML</p> <h2>SYNOPSIS</h2>
<pre><code>htmlclean [-v] [-V] file1 [file2 file3 ...]</code></pre><h2>DESCRIPTION</h2>
<p>This program provides a command-line interface to the HTML::Clean module, which can help you to provide more compatible, smaller HTML files at the expense of reducing the human readability of the HTML code. In some cases you may be able to reduce the size of your HTML by up to 50%!</p>
<p>The HTML::Clean library provides a number of features that improve your HTML for browsing and serving:</p>
<p><b>htmlclean</b> passes each file given on the command line to the library and writes out the new HTML according to the specified options. The default is to create a backup file and replace the file with cleaned HTML.</p>
<dl> 
<dt>Removing whitespace, Comments and other useless or redundant constructs</dt> 
 
<dt>Insuring that font tags work across multiple operating systems</dt> 

</dl>
<p>For full details see the documentations for HTML::Clean itself.</p> <h2>OPTIONS</h2>
<dl> 
<dt>&quot;-V&quot;</dt> 
<dd>Print the version of the program.</dd> 
<dt>&quot;-v&quot;</dt> 
<dd>Verbose mode. Print out the original and final file sizes, plus the compression percent. For example:  <pre>  5261   4065 22% /tmp/development-es.html
  5258   4061 22% /tmp/development-fr.html
  4651   3683 20% /tmp/development.html
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>For the library, see HTML::Clean</p> <h2>AUTHOR</h2>
<p>&quot;htmlclean&quot; is written by Paul Lindner, &lt;paul.lindner@itu.int&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c&gt; 1998 by ITU under the same terms as Perl.</p>
