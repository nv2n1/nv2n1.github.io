---
title: "nntp-pull(1)"
name: "nntp-pull"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nntp-pull/"
description: "nntp-pull – fetch articles from the server to the mbox"
---

<p>nntp-pull – fetch articles from the server to the mbox</p> <h2>SYNOPSIS</h2>
<pre><code>nntp-pull [options...] groupname [groupname...]</code></pre><h2>DESCRIPTION</h2>
<p>Fetch messages from the server and save them into the mailbox (mbox format). Every argument is supposed to be a name of group, optionally followed by a '&gt;' character and mbox filename. If the mbox filename is omitted, it defaults to the name of the group.</p>
<p>Besides global options (described in <b>sinntp</b>(1)), <b>nntp-pull</b> command takes following options:</p>
<p><b>--limit=</b><b></b><i>N</i></p>
<p>Pull at most <i>N</i> messages.</p>
<p><b>--reget</b></p>
<p>Start from the first available message.</p> <h2>EXAMPLES</h2>
<p><b>nntp-pull --server=news.example.org --limit=50 'comp.os.linux&gt;os-linux'</b> Fetches at most the 50 newest articles from the newsgroup comp.os.linux located on news.example.org server and appends them to the os-linux mailbox file.</p>
<p><b>nntp-pull --server=news.example.net --reget --limit=3 comp.os.windows</b> Fetches at most the 3 oldest articles from the newsgroup comp.os.windows located on news.example.net server and appends them to the comp.os.windows mailbox file.</p> <h2>SEE ALSO</h2>
<p><b>sinntp</b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009, 2010, 2011 Piotr Lewandowski, Jakub Wilk</p>
