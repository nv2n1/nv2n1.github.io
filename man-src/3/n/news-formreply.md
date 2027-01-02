---
title: "News::FormReply(3)"
name: "news-formreply"
section: "3"
letter: "n"
url: "/docs/linux/man/3-news-formreply/"
description: "News::FormReply – derivative of News::FormArticle and News::AutoReply"
---

<p>News::FormReply – derivative of News::FormArticle and News::AutoReply</p> <h2>SYNOPSIS</h2>
<pre><code>  use News::FormReply;</code></pre><p>See below for functions available.</p><h2>DESCRIPTION</h2>
<p>This is a &quot;mixin&quot; of News::FormArticle and News::AutoReply; it generates form replies by performing substitutions on a text file.</p> <h2>USAGE</h2>
<pre>  use News::FormReply;
</pre>
<p>Exports nothing.</p> <h2>Constructor</h2>
<dl> 
<dt>new ( ORIGINAL, FILENAME [, SOURCE [...]] )</dt> 
<dd>Construct an article as a reply to &quot;ORIGINAL&quot;, initialised from the specified file, performing variable substitution with values supplied by the &quot;SOURCE&quot; parameters (see News::FormArticle). <p>The Subject, To, References and In-Reply-To headers are setup <b>after</b> the template has been read and substituted, but a Subject header set in a template will not be overridden.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Andrew Gierth &lt;andrew@erlenstar.demon.co.uk&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 1997 Andrew Gierth &lt;andrew@erlenstar.demon.co.uk&gt;</p>
<p>This code may be used and/or distributed under the same terms as Perl itself.</p>
