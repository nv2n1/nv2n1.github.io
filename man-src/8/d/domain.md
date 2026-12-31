---
title: "domain(8)"
name: "domain"
section: "8"
letter: "d"
url: "/docs/linux/man/8-domain/"
description: "domain – nnrpd domain resolver"
---

<p>domain – nnrpd domain resolver</p> <h2>SYNOPSIS</h2>
<pre><code>domain domain-name</code></pre><h2>DESCRIPTION</h2>
<p>This program can be used in <i>readers.conf</i> to grant access based on the subdomain part of the remote hostname. In particular, it only returns success if the remote hostname ends in <i>domain-name</i>. (A leading dot on <i>domain-name</i> is optional; even without it, the argument must match on dot-separated boundaries). The &quot;username&quot; returned is whatever initial part of the remote hostname remains after <i>domain-name</i> is removed. It is an error if there is no initial part (that is, if the remote hostname is <i>exactly</i> the specified <i>domain-name</i>).</p> <h2>EXAMPLE</h2>
<p>The following <a href="/docs/linux/man/5-readers-conf/">readers.conf</a>(5) fragment grants access to hosts with internal domain names:</p>

<pre>    auth internal {
        res: &quot;domain .internal&quot;
        default-domain: &quot;example.com&quot;
    }
    access internal {
        users: &quot;*@example.com&quot;
        newsgroups: example.*
    }
</pre>
<p>Access is granted to the example.* groups for all connections from hosts that resolve to hostnames ending in &quot;.internal&quot;; a connection from &quot;foo.internal&quot; would match access groups as &quot;foo@example.com&quot; identity.</p> <h2>BUGS</h2>
<p>It seems the code does not confirm that the matching part is actually at the end of the remote hostname (e.g., &quot;domain: example.com&quot; would match the remote host &quot;foo.example.com.org&quot; by ignoring the trailing &quot;.org&quot; part).</p>
<p>Does this resolver actually provide any useful functionality not available by using wildcards in the <a href="/docs/linux/man/5-readers-conf/">readers.conf</a>(5) <i>hosts</i> parameter? If so, the example above should reflect this functionality.</p> <h2>HISTORY</h2>
<p>This documentation was written by Jeffrey M. Vinocur &lt;jeff@litech.org&gt;.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-nnrpd/">nnrpd</a>(8), <a href="/docs/linux/man/5-readers-conf/">readers.conf</a>(5)</p>
