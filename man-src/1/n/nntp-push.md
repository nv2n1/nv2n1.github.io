---
title: "nntp-push(1)"
name: "nntp-push"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nntp-push/"
description: "nntp-push – send an article to the server"
---

<p>nntp-push – send an article to the server</p> <h2>SYNOPSIS</h2>
<pre><code>nntp-push [options...] newsgroups...</code></pre><h2>DESCRIPTION</h2>
<p>Read a message in RFC 822 format from the standard input and send it to the server. Newsgroups can be specified in two manners:</p>

<p>•as a command-line arguments,</p>

<p>•in the Newsgroups header of the message.</p>
<p>The latter method takes precedence over command-line arguments. Read message can be altered by the specified plugins which are described along with global options in <b>sinntp</b>(1).</p> <h2>SEE ALSO</h2>
<p><b>sinntp</b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009, 2010, 2011, 2012 Piotr Lewandowski, Jakub Wilk</p>
