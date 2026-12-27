---
title: "vmod_vtc(3)"
name: "vmod_vtc"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vmod_vtc/"
description: "vmod_vtc – Utility module for varnishtest"
---

<p>vmod_vtc - Utility module for varnishtest</p> <h2>SYNOPSIS</h2>
<pre><code>import vtc [as name] [from "path"]
VOID barrier_sync(STRING addr, DURATION timeout)
BACKEND no_backend()
STEVEDORE no_stevedore()
IP no_ip()
VOID panic(STRING)
VOID sleep(DURATION)
VOID workspace_alloc(ENUM, INT size)
BYTES workspace_reserve(ENUM, INT size)
INT workspace_free(ENUM)
VOID workspace_snapshot(ENUM)
VOID workspace_reset(ENUM)
BOOL workspace_overflowed(ENUM)
VOID workspace_overflow(ENUM)
BLOB workspace_dump(ENUM, ENUM, BYTES off, BYTES len)
INT typesize(STRING)
BLOB proxy_header(ENUM version, IP client, IP server, STRING authority)
VOID vsl(INT vxid, STRING tag, ENUM side, STRING s)
VOID vsl_replay(STRING s)</code></pre><h2>DESCRIPTION</h2>
<p>The goal for this VMOD is to provide VCL users and VMOD authors means to test corner cases or reach certain conditions with varnishtest.</p> <h3>VOID barrier_sync(STRING addr, DURATION timeout=0)</h3>
<p>When writing test cases, the most common pattern is to start a mock server instance, a Varnish instance, and spin up a mock client. Those entities run asynchronously, and others exist like background processes (<b>process</b>) or log readers (<b>logexpect</b>). While you can synchronize with individual entities and wait for their completion, you must use a barrier if you need to synchronize two or more entities, or wait until a certain point instead of completion.</p>
<p>Not only is it possible to synchronize between test entities, with the <b>barrier_sync</b> function you can even synchronize VCL code:</p> 
<pre>sub vcl_recv {
    # wait for some barrier b1 to complete
    vtc.barrier_sync(&quot;${b1_sock}&quot;);
}
</pre>
<p>If the function fails to synchronize with the barrier for some reason, or if it reaches the optional timeout, it fails the VCL transaction.</p> <h2>MISCELLANEOUS</h2> <h3>BACKEND no_backend()</h3>
<p>Fails at backend selection.</p> <h3>STEVEDORE no_stevedore()</h3>
<p>Fails at storage selection.</p> <h3>IP no_ip()</h3>
<p>Returns a null IP address, not even a bogo_ip.</p> <h3>VOID panic(STRING)</h3>
<p>It can be useful to crash the child process in order to test the robustness of a VMOD.</p> <h3>VOID sleep(DURATION)</h3>
<p>Block the current worker thread.</p> <h2>WORKSPACES</h2>
<p>It can be useful to put a workspace in a given state when testing corner cases like resource exhaustion for a transaction, especially for VMOD development. All functions available allow to pick which workspace you need to tamper with, available values are <b>client</b>, <b>backend</b>, <b>session</b> and <b>thread</b>.</p> <h3>VOID workspace_alloc(ENUM, INT size)</h3> 
<pre>VOID workspace_alloc(
   ENUM {client, backend, session, thread},
   INT size
)
</pre>
<p>Allocate and zero out memory from a workspace. A negative size will allocate as much as needed to leave that many bytes free. The actual allocation size may be higher to comply with memory alignment requirements of the CPU architecture. A failed allocation fails the transaction.</p> <h3>BYTES workspace_reserve(ENUM, INT size)</h3> 
<pre>BYTES workspace_reserve(
   ENUM {client, backend, session, thread},
   INT size
)
</pre>
<p>Attempt to reserve <i>size</i> bytes, zero out that memory and release the reservation right away. Return the size of the reservation.</p>
<p>See vtc.workspace_alloc() for semantics of the <i>size</i> argument.</p> <h3>INT workspace_free(ENUM {client, backend, session, thread})</h3>
<p>Find how much unallocated space there is left in a workspace.</p> <h3>VOID workspace_snapshot(ENUM)</h3> 
<pre>VOID workspace_snapshot(ENUM {client, backend, session, thread})
</pre>
<p>Snapshot a workspace. Only one snapshot may be active at a time and each VCL can save only one snapshot, so concurrent tasks requiring snapshots are not supported.</p> <h3>VOID workspace_reset(ENUM)</h3> 
<pre>VOID workspace_reset(ENUM {client, backend, session, thread})
</pre>
<p>Reset to the previous snapshot of a workspace, it must be the same workspace too.</p> <h3>BOOL workspace_overflowed(ENUM)</h3> 
<pre>BOOL workspace_overflowed(ENUM {client, backend, session, thread})
</pre>
<p>Find whether the workspace overflow mark is set or not.</p> <h3>VOID workspace_overflow(ENUM)</h3> 
<pre>VOID workspace_overflow(ENUM {client, backend, session, thread})
</pre>
<p>Mark a workspace as overflowed.</p> <h3>BLOB workspace_dump(ENUM, ENUM, BYTES off, BYTES len)</h3> 
<pre>BLOB workspace_dump(
   ENUM {client, backend, session, thread},
   ENUM {s, f, r},
   BYTES off=0,
   BYTES len=64
)
</pre>
<p>Return data from a workspace's <b>s</b>, <b>f</b>, or <b>r</b> pointer as a blob. Data is copied onto the primary workspace to avoid it being subsequently overwritten.</p>
<p>The maximum <i>len</i> is 1KB.</p> <h3>INT typesize(STRING)</h3>
<p>Returns the size in bytes of a collection of C-datatypes:</p> <ul> <li><b>'p'</b>: pointer</li> <li><b>'i'</b>: <b>int</b></li> <li><b>'d'</b>: <b>double</b></li> <li><b>'f'</b>: <b>float</b></li> <li><b>'l'</b>: <b>long</b></li> <li><b>'s'</b>: <b>short</b></li> <li><b>'z'</b>: <b>size_t</b></li> <li><b>'o'</b>: <b>off_t</b></li> <li><b>'j'</b>: <b>intmax_t</b></li>
</ul><p>This can be useful for VMOD authors in conjunction with workspace operations.</p> <h3>BLOB proxy_header(ENUM version, IP client, IP server, STRING authority)</h3> 
<pre>BLOB proxy_header(
   ENUM {v1, v2} version,
   IP client,
   IP server,
   STRING authority=0
)
</pre>
<p>Format a proxy header of the given version <b>v1</b> or <b>v2</b> and addresses (The VCL IP type also contains the port number).</p>
<p>Optionally also send an authority TLV with version <b>v2</b> (ignored for version <b>v1</b>).</p>
<p>Candidate for moving into vmod_proxy, but there were concerns about the interface design</p> <h2>VSL</h2>
<p>These functions allow to generate arbitrary log entries to test the Varnish Shared Log (VSL) implementation and readers like varnishlog.</p> <h3>VOID vsl(INT vxid, STRING tag, ENUM {c, b} side, STRING s)</h3>
<p>Call <b>VSLs()</b> with the given parameters.</p>
<p>The argument order is chosen to match VSL output.</p>
<p>A VCL error is triggered if <i>tag</i> cannot be resolved at runtime or if vxid is out of bounds.</p> <h3>VOID vsl_replay(STRING s)</h3>
<p>Replay literal log lines.</p>
<p>The parser accepts the output generated by <b>varnishlog -g raw</b> and varnishtest log <b>vsl|</b> lines.</p>
<p>Unparseable lines are silently ignored.</p> <h2>SEE ALSO</h2> <ul> <li><i><a href="/docs/linux/man/7-vtc/">vtc</a>(7)</i></li> <li><i><a href="/docs/linux/man/7-vcl/">vcl</a>(7)</i></li>
</ul><h2>COPYRIGHT</h2> 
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
NB: Default to strict $ABI handling, so that path is tested in vmodtool.py
</pre>
