---
title: "Perlbal::Plugin::MaxContentLength(3)"
name: "perlbal-plugin-maxcontentlength"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perlbal-plugin-maxcontentlength/"
description: "Perlbal::Plugin::MaxContentLength – Reject large requests"
---

<p>Perlbal::Plugin::MaxContentLength – Reject large requests</p> <h2>SYNOPSIS</h2>
<pre><code>    LOAD MaxContentLength
    CREATE SERVICE cgilike
        # define a service...
        SET max_content_length  = 100000
        SET plugins             = MaxContentLength
    ENABLE cgilike</code></pre><h2>DESCRIPTION</h2>
<p>This module rejects requests that are larger than a configured limit. If a request bears a Content-Length header whose value exceeds the max_content_length value, the request will be rejected with a 413 &quot;Request Entity Too Large&quot; error.</p> <h2>AUTHOR</h2>
<p>Adam Thomason, &lt;athomason@sixapart.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2008 Six Apart Ltd.</p>
<p>This module is part of the Perlbal distribution, and as such can be distributed under the same licence terms as the rest of Perlbal.</p>
