---
title: "vmod_h2(3)"
name: "vmod_h2"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vmod_h2/"
description: "vmod_h2 – Module to control the built-in HTTP2 transport"
---

<p>vmod_h2 - Module to control the built-in HTTP2 transport</p> <h2>SYNOPSIS</h2>
<pre><code>import h2 [as name] [from "path"]
BOOL is()
DURATION rapid_reset([DURATION threshold])
INT rapid_reset_limit([INT number])
DURATION rapid_reset_period([DURATION duration])
REAL rapid_reset_budget()</code></pre><h2>DESCRIPTION</h2>
<p>This VMOD contains functions to control the HTTP2 transport built into Varnish-Cache.</p> <h3>BOOL is()</h3>
<p>Restricted to: <b>client</b>.</p>
<p>Returns true when called on a session handled by the built-in HTTP2 transport.</p> <h3>DURATION rapid_reset([DURATION threshold])</h3>
<p>Restricted to: <b>client</b>.</p>
<p>Get and optionally set the <b>h2_rapid_reset</b> parameter (See <i><a href="/docs/linux/man/1-varnishd/">varnishd</a>(1)</i>) for this HTTP2 session only.</p>
<p>Returns -1 when used outside the HTTP2 transport. Otherwise returns the previous value.</p>
<p>If the call leads to a change in the rate limit parameters, the current budget as retuned by h2.rapid_reset_budget() is reset.</p> <h3>INT rapid_reset_limit([INT number])</h3>
<p>Restricted to: <b>client</b>.</p>
<p>Get and optionally set the <b>h2_rapid_reset_limit</b> parameter (See <i><a href="/docs/linux/man/1-varnishd/">varnishd</a>(1)</i>) for this HTTP2 session only.</p>
<p>Returns -1 when used outside the HTTP2 transport. Otherwise returns the previous value.</p>
<p>If the call leads to a change in the rate limit parameters, the current budget as retuned by h2.rapid_reset_budget() is reset.</p> <h3>DURATION rapid_reset_period([DURATION duration])</h3>
<p>Restricted to: <b>client</b>.</p>
<p>Get and optionally set the <b>h2_rapid_reset_period</b> parameter (See <i><a href="/docs/linux/man/1-varnishd/">varnishd</a>(1)</i>) for this HTTP2 session only.</p>
<p>Returns -1 when used outside the HTTP2 transport. Otherwise returns the previous value.</p>
<p>If the call leads to a change in the rate limit parameters, the current budget as retuned by h2.rapid_reset_budget() is reset.</p> <h3>REAL rapid_reset_budget()</h3>
<p>Restricted to: <b>client</b>.</p>
<p>Return how many RST frames classified as &quot;rapid&quot; the client is still allowed to send before the session is going to be closed.</p> <h2>SEE ALSO</h2> <ul> <li><i><a href="/docs/linux/man/1-varnishd/">varnishd</a>(1)</i></li> <li><i><a href="/docs/linux/man/7-vsl/">vsl</a>(7)</i></li>
</ul><h2>COPYRIGHT</h2> 
<pre>Copyright 2023 UPLEX - Nils Goroll Systemoptimierung
All rights reserved.
Author: Nils Goroll &lt;nils.goroll@uplex.de&gt;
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
