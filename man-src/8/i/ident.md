---
title: "ident(8)"
name: "ident"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ident/"
description: "ident – nnrpd ident resolver"
---

<p>ident – nnrpd ident resolver</p> <h2>SYNOPSIS</h2>
<pre><code>ident [-p port] [-t]</code></pre><h2>DESCRIPTION</h2>
<p>This program attempts to resolve usernames for <b>nnrpd</b> by using the ident protocol to query the remote host. It contacts the remote host using either IPv4 or IPv6 depending on which protocol was used for the incoming NNTP connection.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-p</b> <i>port</i></dt> 
<dd>If this option is given, attempt to contact identd on the specified remote port (which can be a numeric or symbolic specification). Non-numeric values will be looked up using <a href="/docs/linux/man/3-getservbyname/">getservbyname</a>(3). The default value is the result of &quot;getservbyname(&quot;ident&quot;)&quot; if available, or port 113 otherwise.</dd> 
<dt><b>-t</b></dt> 
<dd>If this option is given, the identity returned will never have a domain part. That is, if the remote server returns a result containing an &quot;@&quot; character, <b>ident</b> truncates the response at the &quot;@&quot;. This is useful to allow the <i>default-domain</i> parameter in <i>readers.conf</i> to override the domain supplied by the remote host (particularly if the supplied domain part is an unqualified local machine name rather than a full domain name).</dd>
</dl> <h2>EXAMPLE</h2>
<p>The following <a href="/docs/linux/man/5-readers-conf/">readers.conf</a>(5) fragment tells <b>nnrpd</b> to trust ident information for hosts on a local network, but to replace the domain returned from the ident query:</p>

<pre>    auth LAN {
        hosts: &quot;192.168/16&quot;
        res: &quot;ident -t&quot;
        default-domain: &quot;internal.example.com&quot;
    }
    access LAN {
        users: &quot;*@internal.example.com&quot;
        newsgroups: example.*
    }
</pre>
<p>Access is granted to the example.* groups for all users on the local network whose machines respond to ident queries.</p> <h2>HISTORY</h2>
<p>This documentation was written by Jeffrey M. Vinocur &lt;jeff@litech.org&gt;.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-nnrpd/">nnrpd</a>(8), <a href="/docs/linux/man/5-readers-conf/">readers.conf</a>(5)</p>
