---
title: "link-generator(1)"
name: "link-generator"
section: "1"
letter: "l"
url: "/docs/linux/man/1-link-generator/"
description: "link-generator – generate natural language sentences using Link Grammar"
---

<p>link-generator – generate natural language sentences using Link Grammar</p> <h2>SYNOPSIS</h2>
<pre><code>link-generator --help
link-generator --version</code></pre><h2>DESCRIPTION</h2>
<p><b>link-generator</b> is a command-line tool for generating random sentences whose syntax is determined by the specified link-grammar dictionary.</p> <h2>EXAMPLE</h2>
<pre><b>link-generator</b>
</pre> <h2>BACKGROUND</h2>
<p>The theory of Link Grammar is explained in many academic papers. In the first of these, Daniel Sleator and Davy Temperley, &quot;Parsing English with a Link Grammar&quot; (1991), the authors defined a new formal grammatical system called a &quot;link grammar&quot;. A sequence of words is in the language of a link grammar if there is a way to draw &quot;links&quot; between words in such a way that the local requirements of each word are satisfied, the links do not cross, and the words form a consistent connected graph. The authors encoded English grammar into such a system, and wrote the <b>link-parser</b> command-line tool to parse English using this grammar.</p>
<p>The engine that performs the parsing is separate from the dictionaries describing a language. Currently, the most fully developed, complete dictionaries are for the English and Russian languages, although experimental, incomplete dictionaries exist for German and eight other languages.</p>
 <h2>OVERVIEW</h2>
<p><b>link-generator</b> generates sentences.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print usage and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Print program version and configuration details, and exit.</dd> 
<dt><b>--usage</b></dt> 
<dd>Print a short synopsis of the option flags.</dd> 
<dt><b>-l language|dict_location, <b>--language</b>=language|dict_location</b></dt> 
<dd>Specify the language to use, or the directory file-path to the dictionary to use.</dd> 
<dt><b>-s length, <b>--length</b>=length</b></dt> 
<dd>If <b>length</b> is 0, read a sentence template. It may consist of fully spelled-out words as well as wild-cards. The wild-card <b>\*</b> represents any dictionary word. Wild-card specifications like <i>prefix</i><b>\*</b> and <b>\*.n</b> are also recognized. <p>Otherwise, it specifies the length of the sentences to generate. All generated sentences will have exactly this length.</p>  </dd> 
<dt><b>-c count, <b>--count</b>=count</b></dt> 
<dd>Specify the number of sentences to generate. If this number is less than the number of possible linkages, then a random subset of possible linkages will be generated, and one representative sentence for each linkage will be printed. The words in the representative sentence are randomly chosen from the set of words associated with each disjunct in that linkage. If the count is greater than the number of possible linkages, then one representative sentence for each linkage will be printed. <p>If the -x option is set, and if the count is greater than the number of possible linkages, then more than one representative sentence will be printed for each linkage. Each sentence will consist of word choices drawn randomly from the set of words associated with each disjunct. An approximately equal number of sentences will be printed for each linkage; if the count is high enough, then all possible word-choices will be printed. Note that this typically results in a combinatorial explosion!</p>  </dd> 
<dt><b>-x, <b>--explode</b></b></dt> 
<dd>If set, and is the count is greater than the number of possible linkages, then more than one sentence will be printed for each linkage. Each sentence will have a distinct random word-choice for that linkage.  </dd> 
<dt><b>-d, <b>--disjuncts</b></b></dt> 
<dd>Display linkage disjuncts.  </dd> 
<dt><b>--no-walls</b></dt> 
<dd>Don't attach to walls in wildcard words.  </dd> 
<dt><b>-r, <b>--random</b></b></dt> 
<dd>Use unrepeatable random numbers.  </dd> 
<dt><b>-u, <b>--unused</b></b></dt> 
<dd>Display unused disjuncts.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>The link-parser is a command-line tool for parsing sentences. It provides some additional information about the link-grammar implementation.</p>
<p>Information on the link-grammar shared-library API and the link types used in the parse is available at the <a href="https://opencog.github.io/link-grammar-website/">Link Grammar website</a>.</p>
<p>Peer-reviewed papers explaining Link Grammar can be found at <a href="http://www.link.cs.cmu.edu/link/papers">original CMU site</a>.</p>
<p>The source code of <b>link-generator</b> and the link-grammar library is located at <a href="https://github.com/opencog/link-grammar">GitHub</a>.</p>
<p>The mailing list for Link Grammar discussion is at <a href="http://groups.google.com/group/link-grammar?hl=en">link-grammar Google group</a>.</p> <h2>AUTHOR</h2>
<p>The link-grammar library were written by Daniel Sleator &lt;sleator@cs.cmu.edu&gt;, Davy Temperley &lt;dtemp@theory.esm.rochester.edu&gt;, and John Lafferty &lt;lafferty@cs.cmu.edu&gt;. The link-generator tool was created by Amir Plivatsky &lt;amirpli_at_gmail.com&gt;.</p>
<p>This manual page was written by Ken Bloom &lt;kbloom@gmail.com&gt;, for the Debian project, and updated Linas Vepstas &lt;linasvepstas@gmail.com&gt;.</p>
