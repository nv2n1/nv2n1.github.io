---
title: "News::AutoReply(3)"
name: "news-autoreply"
section: "3"
letter: "n"
url: "/docs/linux/man/3-news-autoreply/"
description: "News::AutoReply – derivative of News::Article for generating autoreplies"
---

<p>News::AutoReply – derivative of News::Article for generating autoreplies</p> <h2>SYNOPSIS</h2>
<pre><code>  use News::AutoReply;
  $reply = News::AutoReply-&gt;new($message);</code></pre><h2>DESCRIPTION</h2>
<p>Like News::Article, but must be given a reference to another article at creation time - initialises To, In-Reply-To, References etc. correctly as an automatic reply.</p> <h2>USAGE</h2>
<pre>  use News::AutoReply;
</pre>
<p>Exports nothing.</p> <h2>Constructor</h2>
<dl> 
<dt>new ( ORIGINAL )</dt> 
<dd>Construct an autoreply to a message, assuming that the Reply-To (if present, otherwise the From) header of &quot;ORIGINAL&quot; is valid. <p>Returns a new Article object with no body or envelope sender, but with suitable headers.</p> <p>If an environment variable LOOP is defined, it is used as the contents of an X-Loop header added to the reply (this is useful when using this code in progs launched from a procmail recipe). Always preserves X-Loop headers in the original.</p> <p>The reference-folding code could probably be improved.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Andrew Gierth &lt;andrew@erlenstar.demon.co.uk&gt;</p> <h2>SOURCE</h2>
<p>Contact the author.</p> <h2>COPYRIGHT</h2>
<p>Copyright 1997 Andrew Gierth &lt;andrew@erlenstar.demon.co.uk&gt;</p>
<p>This code may be used and/or distributed under the same terms as Perl itself.</p>
