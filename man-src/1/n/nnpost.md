---
title: "nnpost(1)"
name: "nnpost"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nnpost/"
description: "nnpost – post news articles (nn)"
---

<p>nnpost – post news articles (<i>nn</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>nnpost [ -dksy string ] [ -f file ] [ -p ] [ group... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>nnpost</b> is used to post new articles using <i>nn</i>'s normal interface, but without entering <i>nn</i> in reading mode.</p>
<p>When started, it reads the <i>init</i> file and then directly executes <i>nn</i>'s <b>:post</b> command.</p>
<p>It will prompt for a (comma-separated) list of news groups, the article subject, a list of keywords, a summary, and the distribution of the article. Each of these prompts can also be supplied via command line options or arguments as described below.</p>
<p>When prompted for the &quot;Newsgroup:&quot;, entering a <b>?</b> as the first key will cause <i>nnpost</i> to list all the known news groups and their purpose (if this information is available). You can also enter <b>/</b> followed by a word or regular expression which will cause <i>nnpost</i> to produce a (much) shorter listing only containing the groups whose name and/or purpose description matches the regular expression. When paging through either list, you can enter <b>q</b> to quit the listing.</p>
<p>If a source file is specified with <b>-f</b> it will be used as the initial article body. If the <b>-p</b> option is also specified, the article is posted directly without editing.</p>
<p><i>nnpost</i> can be used to do unattended postings if sufficient arguments are provided on the command line to build the header and the body of the article. The required arguments are: one or more newsgroups, a subject (<b>-s</b>), a source file (<b>-f</b>), a distribution (<b>-d</b>), and the <b>-p</b> option. Other fields which are not specified (e.g. keywords) will not be included in the header. The contents of the <i>news-header</i> variable in the init file will be included in the header.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b> <i>distribution</i></dt> 
<dd>Use the specified <i>distribution</i> for the article.</dd> 
<dt><b>-k</b> &quot;<i>keywords</i>&quot;</dt> 
<dd>Associate the specified <i>keywords</i> with the article.  </dd> 
<dt><b>-s</b> &quot;<i>subject</i>&quot;</dt> 
<dd>Use the specified <i>subject</i> for the new article.</dd> 
<dt><b>-y</b> &quot;<i>summary</i>&quot;</dt> 
<dd>Include the given <i>summary</i> in the article header.</dd> 
<dt><b>-f</b> <i>file</i></dt> 
<dd>Read the article <i>body</i> from the specified file.</dd> 
<dt><b>-p</b></dt> 
<dd>Post the article specified with <b>-f</b> without editing.</dd>
</dl> <h2>FILES</h2>
<p>~/.nn/init	The control variables for <i>nnpost</i>.</p> <h2>SEE ALSO</h2>
<p>nn(1)</p> <h2>AUTHOR</h2>
<p>Kim F. Storm, Texas Instruments A/S, Denmark <br/> E-mail: storm@texas.dk</p>
