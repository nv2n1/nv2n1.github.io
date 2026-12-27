---
title: "vmod_purge(3)"
name: "vmod_purge"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vmod_purge/"
description: "vmod_purge – Varnish Purge Module"
---

<p>vmod_purge - Varnish Purge Module</p> <h2>SYNOPSIS</h2>
<pre><code>import purge [as name] [from "path"]
INT hard()
INT soft(DURATION ttl, DURATION grace, DURATION keep)</code></pre><h2>DESCRIPTION</h2>
<p><i>vmod_purge</i> contains functions that offer a finer-grained control than <b>return(purge)</b> from <b>vcl_recv{}</b>. The functions can only be called from <b>vcl_hit{}</b> or <b>vcl_miss{}</b> and they should in general be used in both to ensure that all variants of a same object are taken care of.</p> <h2>EXAMPLE</h2> 
<pre>sub vcl_recv {
    if (req.method == &quot;PURGE&quot;) {
        if (client.ip !~ purge_acl) {
            return (synth(405));
        }
        return (hash);
    }
}
sub my_purge {
    set req.http.purged = purge.hard();
    if (req.http.purged == &quot;0&quot;) {
        return (synth(404));
    }
    else {
        return (synth(200));
    }
}
sub vcl_hit {
    if (req.method == &quot;PURGE&quot;) {
        call my_purge;
    }
}
sub vcl_miss {
    if (req.method == &quot;PURGE&quot;) {
        call my_purge;
    }
}
sub vcl_synth {
    if (req.method == &quot;PURGE&quot;) {
        if (req.http.purged) {
            set resp.http.purged = req.http.purged;
        }
        return (deliver);
    }
}
</pre>
<h3>INT hard()</h3>
<p>This is equivalent to <b>return(purge)</b> but explicitly called from <b>vcl_hit{}</b> and <b>vcl_miss{}</b>. It returns the number of purged objects.</p>
<p>Example:</p> 
<pre>set req.http.purged = purge.hard();
</pre>
<p>Restricted to: <b>vcl_hit</b>, <b>vcl_miss</b>.</p> <h3>INT soft(DURATION ttl, DURATION grace, DURATION keep)</h3> 
<pre>INT soft(DURATION ttl=0, DURATION grace=-1, DURATION keep=-1)
</pre>
<p>Sets the <i>ttl</i>, <i>grace</i> and <i>keep</i>. By default, <i>ttl</i> is set to <b>0</b> with <i>grace</i> and <i>keep</i> periods left untouched. Setting <i>grace</i> or <i>keep</i> to a negative value or to something higher than the objects current value leaves them untouched. Setting all three parameters to <b>0</b> is equivalent to a hard purge. Returns the number of soft-purged objects.</p>
<p>A soft-purge can only decrease the lifetime of an object. Let's consider an object in cache created with <i>ttl</i>, <i>grace</i>, and <i>keep</i> of 60 seconds each:</p>
<p><b>purge.soft(ttl = 0s, grace = -1s, keep = -1s);</b></p> <ul> <li>If the object is <b>fresh</b>, the <i>ttl</i> is reduced to 0 seconds and the object expires after 120 seconds.</li> <li>If the object is <b>stale</b>, the expiry time is not changed.</li>
</ul><p><b>purge.soft(ttl = 0s, grace = 10s, keep = 10s);</b></p> <ul> <li>If the object is <b>fresh</b>, the <i>ttl</i> is reduced to 0 seconds, <i>grace</i> and <i>keep</i> are reduced to 10 seconds. The object expires after 20 seconds.</li> <li>If the object has been <b>stale</b> for 5 seconds, <i>grace</i> is reduced to 5 seconds and <i>keep</i> is reduced to 10 seconds. The object expires after 15 seconds.</li> <li>If the object has been <b>stale</b> for 15 seconds, <i>grace</i> is reduced to 0 seconds and <i>keep</i> is reduced to 5 seconds. The object expires after 5 seconds.</li> <li>If the object has been <b>stale</b> for 20 seconds or more, the object immediately expires.</li>
</ul><p><b>purge.soft(ttl = 10s, grace = -1s, keep = -1s);</b></p> <ul> <li>If the object has been <b>fresh</b> for 5 seconds, the <i>ttl</i> is reduced to 10 seconds. The object expires after 130 seconds.</li> <li>If the object has been <b>fresh</b> for 55 seconds, the <i>ttl</i> is not changed. The object expires after 125 seconds.</li> <li>If the object is <b>stale</b>, the expiry time is not changed.</li>
</ul><p>When the expiry time of an object is reduced due to a softpurge, an <b>EXP_Reduce</b> entry is logged under the <b>ExpKill</b> VSL tag. If a softpurge does not reduce the expiry time of an object, an <b>EXP_Unchanged</b> entry is logged instead.</p>
<p>Restricted to: <b>vcl_hit</b>, <b>vcl_miss</b>.</p> <h2>SEE ALSO</h2> <dl> 
<dt>•</dt> 
<dd><i><a href="/docs/linux/man/7-vcl/">vcl</a>(7)</i></dd>
</dl><h2>COPYRIGHT</h2> 
<pre>Copyright (c) 2017 Varnish Software AS
All rights reserved.
Author: Dridi Boukelmoune &lt;dridi.boukelmoune@gmail.com&gt;
SPDX-License-Identifier: BSD-2-Clause
Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions
are met:
1. Redistributions of source code must retain the above copyright
   notice, this list of conditions and the following disclaimer.
2. Redistributions in binary form must reproduce the above copyright
   notice, this list of conditions and the following disclaimer in the
   documentation and/or other materials provided with the distribution.
THIS SOFTWARE IS PROVIDED BY THE AUTHOR AND CONTRIBUTORS ``AS IS'' AND
ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE
ARE DISCLAIMED.  IN NO EVENT SHALL AUTHOR OR CONTRIBUTORS BE LIABLE
FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL
DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS
OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION)
HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT
LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY
OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF
SUCH DAMAGE.
</pre>
