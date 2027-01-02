---
title: "perldig(1)"
name: "perldig"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perldig/"
description: "perldig – When using \"perldig\" for the first time, a new index needs to be created."
---

<pre>    perldig - Dig up keywords in the local Perl documentation
</pre> <h2>SYNOPSIS</h2>
<pre><code>       # Update the index (required before first start)
    perldig -u
       # Search for a keyword
    perldig keyword(s)</code></pre><h2>DESCRIPTION</h2>
<p>When using &quot;perldig&quot; for the first time, a new index needs to be created. Just call</p>

<pre>    $ perldig -u
</pre>
<p>and everything happens automatically: A crawler will detect locally installed Perl documentation pages, rummage through the POD and index them. When this initial run has been completed, &quot;perldig&quot; is ready to process search requests:</p>

<pre>  $ perldig frobnicate
  1) pod/perlguts.pod    2) pod/perlxstut.pod   3) pod/perlnewmod.pod
  Enter number of choice:
</pre>
<p>The command above shows a search for the keyword &quot;frobnicate&quot;. Yes, that's a word used in the Perl documentation! It shows three hits and asks the user to enter a number between 1 and 3 to open the selected documentation page in a pager program (typically &quot;less&quot;). In there, an in-text search for the expression can be started by using the &quot;/&quot; (slash) command.</p>
<p>If two or more keywords are given, the search will yield pages that contain all of them. When searching for phrases, please include quotes (make sure to quote the quotes so the shell doesn't eat them):</p>

<pre>   $ perldig '&quot;floating point&quot;'
</pre>
<p>The underlying <i>swish-e</i> search engine also understands expressions connected via AND and OR:</p>

<pre>  $ perldig &quot;'floating point' AND approximate AND 'real number'&quot;
</pre>
<p>To keep the index up to date, it is probably a good idea to run a cronjob every morning:</p>

<pre>    00 4 * * * /usr/bin/perldig -u &gt;/dev/null 2&gt;&amp;1
</pre>
<p>If you can read German, please check out this article in the &quot;Linux- Magazin&quot;, where this script was originally published:</p>

<pre>    http://www.linux-magazin.de/Artikel/ausgabe/2003/10/perl/perl.html
</pre> <h2>EXAMPLES</h2>
<pre>    # Update/create the index 
  $ perldig -u
  
  $ perldig frobnicate
  1) pod/perlguts.pod    2) pod/perlxstut.pod   3) pod/perlnewmod.pod  
  Enter number of choice: 1
  [ ... perlguts man page shows ... ]
</pre> <h2>FILES</h2>
<p>&quot;perldig&quot; puts the <i>swish-e</i> index files into the folder &quot;.perldig&quot; in the user's home directory.</p> <h2>LEGALESE</h2>
<p>Copyright 2003-2005 by Mike Schilli, all rights reserved. This program is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>2003, Mike Schilli &lt;m@perlmeister.com&gt;</p>
