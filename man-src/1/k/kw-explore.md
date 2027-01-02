---
title: "kw-explore(1)"
name: "kw-explore"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kw-explore/"
description: "kw-explore – Explore folder -"
---

<p>kw-explore - Explore folder -</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b><i>kw</i> (<i>e</i> | <i>explore</i>) [(-l | --log) | (-g | --grep) | (-a | --all) | --verbose]</b></dt> 
<dd>[(-c | --only-source) | (-H | --only-header)] [(-C[&lt;num&gt;] | --show-context[=&lt;num&gt;])] &lt;expr&gt; [-p] [&lt;dir&gt; | &lt;file&gt;]</dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>explore</b> command is, by default, a wrapper to git grep, searching for string matches in files under git control or in the git log messages. Additional parameters extended its behavior to cover all files in a directory (whether or not controlled by git) and also to replace the search tool with the GNU grep utility. Default usage: you can use <b>kw e &lt;function-name&gt;</b> to find <i>&lt;function-name&gt;</i> in the source directory; If your string has spaces in it you have to quote your search (e.g., <b>kw e &quot;&lt;str1&gt; &lt;str2&gt;&quot;</b>).</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-l, --log:</b></dt> 
<dd>Search the git log history by using <b>--log</b> after the <b>e</b>; for instance, <b>kw e --log &lt;string-match&gt;</b>. Additionally, you can use <b>-p</b> to see the diff in the search.</dd> 
<dt><b>-g, --grep:</b></dt> 
<dd>Search for string matches in directory contents using GNU grep tool. For instance, <b>kw e --grep &lt;string-match&gt;</b>. It also covers files inside .git directory.</dd> 
<dt><b>-a, --all:</b></dt> 
<dd>Search for string matches in directory contents using Git grep tool. For instance, <b>kw e --all &lt;string-match&gt;</b>. With this, the search ignores files inside .git, except if it is called inside .git directory. In other words, if you use this option you will notice that <b>git grep</b> is used first, and then GNU grep.</dd> 
<dt><b>-c | --only-source:</b></dt> 
<dd>With this option, it is possible to show only the results from the source.</dd> 
<dt><b>-H | --only-header:</b></dt> 
<dd>With this option, it is possible to show only the results from the header.</dd> 
<dt><b>-C[&lt;num&gt;] | --show-context[=&lt;num&gt;]:</b></dt> 
<dd>Show &lt;num&gt; lines of additional context above and below the matched line. If &lt;num&gt; is not specified, the default value of 3 will be used.</dd> 
<dt><b>--verbose:</b></dt> 
<dd>Verbose mode allows the user to see the commands executed under the hood.</dd>
</dl><h2>EXAMPLES</h2>
<p>To show matched line with context using long-form flag:</p> 
<pre>kw explore --show-context=5 search_string
</pre>
<p>To show matched line with context using short flag:</p> 
<pre>kw explore -C5 search_string
</pre>
<p>Search through all tracked and untracked files, default value of 3 will be used for context:</p> 
<pre>kw explore -C --all search_string
</pre>
