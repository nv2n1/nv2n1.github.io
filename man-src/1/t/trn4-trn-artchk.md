---
title: "trn4-trn-artchk(1)"
name: "trn4-trn-artchk"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trn4-trn-artchk/"
description: "trn-artchk – check a news article's validity"
---

<p>trn-artchk – check a news article's validity</p> <h2>SYNOPSIS</h2>
<pre><code>trn-artchk article maxLineLen newsgroupsFile activeFile</code></pre><h2>DESCRIPTION</h2>
<p><b>trn-artchk</b> will check an article intended for posting to USENET for validity, printing warnings if problems are found. As the name implies, it's mostly intended to be used internally by the <b>trn(1)</b> newsreader.</p>
<p>It will check the article for a variety of problems, including overlong lines, incorrect header syntax, missing trailing newline and attempt to post to invalid newsgroups. It will print a summary of groups the article is intended for, with descriptions.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><i>article</i></dt> 
<dd>This should be the file containing the article to check.</dd> 
<dt><i>maxLineLen</i></dt> 
<dd>should be the maximum line length to accept. A warning will be issued if the article contains any lines longer than this.</dd> 
<dt><i>newsgroupsFile</i></dt> 
<dd>should be a newsgroups file in the standard format used by NNTP servers. If the file is not found, trn-artchk will attempt to make an NNTP connection to obtain the information. Note that even if it is desired to obtain the information from the server this article must still be present, as a placeholder.</dd> 
<dt><i>activeFile</i></dt> 
<dd>should be an NNTP server active file. The same notes apply to this as to the <i>newsgroupsFile</i> argument.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Wayne Davison, Stan Barber and Larry Wall are all candidates for authorship of trn-artchk; its provenance is uncertain.</p>
<p>Peter Maydell &lt;pmaydell@chiark.greenend.org.uk&gt; wrote this manual page.</p>
 <h2>SEE ALSO</h2>
<p><b>trn</b>(1)</p>
