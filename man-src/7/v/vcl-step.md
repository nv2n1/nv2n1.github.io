---
title: "vcl-step(7)"
name: "vcl-step"
section: "7"
letter: "v"
url: "/docs/linux/man/7-vcl-step/"
description: "VCL-steps – Built-in subroutines"
---

<p>VCL-steps - Built-in subroutines</p> <h2>DESCRIPTION</h2>
<p>Various built-in subroutines are called during processing of client and backend requests as well as upon <b>vcl.load</b> and <b>vcl.discard</b>.</p>
<p>See <i>reference-states</i> for a detailed graphical overview of the states and how they relate to core code functions and VCL subroutines.</p>
<p>Built-in subroutines always terminate with a <b>return (&lt;action&gt;)</b>, where <b>&lt;action&gt;</b> determines how processing continues in the request processing state machine.</p>
<p>The behaviour of actions is identical or at least similar across subroutines, so differences are only documented where relevant.</p>
<p>Common actions are documented in <i>vcl_actions</i> in the next section. Actions specific to only one or some subroutines are documented in <i>vcl_steps</i>.</p>
<p>A default behavior is provided for all <i>reference-states</i> in the <i>vcl-built-in-code</i> code.</p> <h2>VCL Actions</h2>
<p>Actions are used with the <b>return(&lt;action&gt;)</b> keyword, which returns control from subroutines back to varnish. The action determines how processing in varnish continues as shown in <i>reference-states</i>.</p>
<p>Common actions are documented here, while additional actions specific to only one or some subroutines are documented in the next section <i>vcl_steps</i> as well as which action can be used from which built in subroutine.</p> <h3>Common actions for the client and backend side</h3> <h3><b>fail</b></h3> <p>Transition to <i>vcl_synth</i> on the client side as for <b>return(synth(503, &quot;VCL Failed&quot;))</b>, but with any request state changes undone as if <b>std.rollback()</b> was called and forcing a connection close.</p><p>Intended for fatal errors, for which only minimal error handling is possible.</p>
<h3>Common actions for the client side</h3> <h3><b>synth(status</b> <b>code,</b> <b>reason)</b></h3> <p>Transition to <i>vcl_synth</i> with <b>resp.status</b> and <b>resp.reason</b> being preset to the arguments of <b>synth()</b>.</p><h3><b>pass</b></h3> <p>Switch to pass mode, making the current request not use the cache and not putting its response into it. Control will eventually pass to <i>vcl_pass</i>.</p><h3><b>pipe</b></h3> <p>Switch to pipe mode. Control will eventually pass to <i>vcl_pipe</i>.</p><h3><b>restart</b></h3> <p>Restart the transaction. Increases the <b>req.restarts</b> counter.</p><p>If the number of restarts is higher than the <i>max_restarts</i> parameter, control is passed to <i>vcl_synth</i> as for <b>return(synth(503, &quot;Too many restarts&quot;))</b></p>
<p>For a restart, all modifications to <b>req</b> attributes are preserved except for <b>req.restarts</b> and <b>req.xid</b>, which need to change by design.</p>
<h3>Common actions for the backend side</h3> <h3><b>abandon</b></h3> <p>Abandon the backend request. Unless the backend request was a background fetch, control is passed to <i>vcl_synth</i> on the client side with <b>resp.status</b> preset to 503.</p><h2>VCL Steps</h2> <h3>Client side</h3> <h3>vcl_recv</h3>
<p>Called at the beginning of a request, after the complete request has been received and parsed, after a <i>restart</i> or as the result of an ESI include.</p>
<p>Its purpose is to decide whether or not to serve the request, possibly modify it and decide on how to process it further. A backend hint may be set as a default for the backend processing side.</p>
<p>The <i>vcl_recv</i> subroutine may terminate with calling <b>return()</b> on one of the following keywords:</p> <pre><b>fail</b>
see <i>fail</i> section above
<b>synth(status code, reason)</b>
see <i>synth</i> section above
<b>restart</b>
see <i>restart</i> section above
<b>pass</b>
see <i>pass</i> section above
<b>pipe</b>
see <i>pipe</i> section above
<b>hash</b>
Continue processing the object as a potential candidate for
caching. Passes the control over to <i>vcl_hash</i>.
<b>purge</b>
Purge the object and it's variants. Control passes through
<i>vcl_hash</i> to <i>vcl_purge</i>.
<b>vcl(label)</b>
Switch to vcl labelled <i>label</i>.
This will roll back the request as if <b>std.rollback(req)</b> was
called and continue vcl processing in <i>vcl_recv</i> of the vcl
labelled <i>label</i> as if it was the active vcl.
The <b>vcl(label)</b> return is only valid while the <b>req.restarts</b>
count is zero and if used from the active vcl.
See the <i>ref_cli_vcl_label</i> command in <i>varnish-cli(7)</i>.
</pre>

<h3>vcl_pipe</h3>
<p>Called upon entering pipe mode. In this mode, the request is passed on to the backend, and any further data from both the client and backend is passed on unaltered until either end closes the connection. Basically, Varnish will degrade into a simple TCP proxy, shuffling bytes back and forth. For a connection in pipe mode, no other VCL subroutine will ever get called after <i>vcl_pipe</i>.</p>
<p>The <i>vcl_pipe</i> subroutine may terminate with calling <b>return()</b> with one of the following keywords:</p> <pre><b>fail</b>
see <i>fail</i> section above
<b>synth(status code, reason)</b>
see <i>synth</i> section above
<b>pipe</b>
Proceed with pipe mode.
</pre>

<h3>vcl_pass</h3>
<p>Called upon entering pass mode. In this mode, the request is passed on to the backend, and the backend's response is passed on to the client, but is not entered into the cache. Subsequent requests submitted over the same client connection are handled normally.</p>
<p>The <i>vcl_pass</i> subroutine may terminate with calling <b>return()</b> with one of the following keywords:</p> <pre><b>fail</b>
see <i>fail</i> section above
<b>synth(status code, reason)</b>
see <i>synth</i> section above
<b>restart</b>
see <i>restart</i> section above
<b>fetch</b>
Proceed with pass mode - initiate a backend request.
</pre>

<h3>vcl_hash</h3>
<p>Called after <i>vcl_recv</i> to create a hash value for the request. This is used as a key to look up the object in Varnish.</p>
<p>The <i>vcl_hash</i> subroutine may terminate with calling <b>return()</b> with one of the following keywords:</p> <pre><b>fail</b>
see  <i>fail</i> section above
<b>lookup</b>
Look up the object in cache.
Control passes to <i>vcl_purge</i> when coming from a <b>purge</b>
return in <i>vcl_recv</i>.
Otherwise control passes to the next subroutine depending on the
result of the cache lookup:
* a hit: pass to <i>vcl_hit</i>
* a miss or a hit on a hit-for-miss object (an object with
<b>obj.uncacheable == true</b>): pass to <i>vcl_miss</i>
* a hit on a hit-for-pass object (for which <b>pass(DURATION)</b> had been
previously returned from <b>vcl_backend_response</b>): pass to
<i>vcl_pass</i>

</pre>

<h3>vcl_purge</h3>
<p>Called after the purge has been executed and all its variants have been evicted.</p>
<p>The <i>vcl_purge</i> subroutine may terminate with calling <b>return()</b> with one of the following keywords:</p> <pre><b>fail</b>
see <i>fail</i> section above
<b>synth(status code, reason)</b>
see <i>synth</i> section above
<b>restart</b>
see <i>restart</i> section above
</pre>

<h3>vcl_miss</h3>
<p>Called after a cache lookup if the requested document was not found in the cache or if <i>vcl_hit</i> returned <b>fetch</b>.</p>
<p>Its purpose is to decide whether or not to attempt to retrieve the document from the backend. A backend hint may be set as a default for the backend processing side.</p>
<p>The <i>vcl_miss</i> subroutine may terminate with calling <b>return()</b> with one of the following keywords:</p> <pre><b>fail</b>
see <i>fail</i> section above
<b>synth(status code, reason)</b>
see <i>synth</i> section above
<b>restart</b>
see <i>restart</i> section above
<b>pass</b>
see <i>pass</i> section above
<b>fetch</b>
Retrieve the requested object from the backend. Control will
eventually pass to <i>vcl_backend_fetch</i>.
</pre>

<h3>vcl_hit</h3>
<p>Called when a cache lookup is successful. The object being hit may be stale: It can have a zero or negative <i>ttl</i> with only <i>grace</i> or <i>keep</i> time left.</p>
<p>The <i>vcl_hit</i> subroutine may terminate with calling <b>return()</b> with one of the following keywords:</p> <pre><b>fail</b>
see <i>fail</i> section above
<b>synth(status code, reason)</b>
see <i>synth</i> section above
<b>restart</b>
see <i>restart</i> section above
<b>pass</b>
see <i>pass</i> section above
<b>deliver</b>
Deliver the object. If it is stale, a background fetch to refresh
it is triggered.
</pre>

<h3>vcl_deliver</h3>
<p>Called before any object except a <i>vcl_synth</i> result is delivered to the client.</p>
<p>The <i>vcl_deliver</i> subroutine may terminate with calling <b>return()</b> with one of the following keywords:</p> <pre><b>fail</b>
see <i>fail</i> section above
<b>synth(status code, reason)</b>
see <i>synth</i> section above
<b>restart</b>
see <i>restart</i> section above
<b>deliver</b>
Deliver the object to the client.
</pre>

<h3>vcl_synth</h3>
<p>Called to deliver a synthetic object. A synthetic object is generated in VCL, not fetched from the backend. Its body may be constructed using the <b>synthetic()</b> function.</p>
<p>A <i>vcl_synth</i> defined object never enters the cache, contrary to a <i>vcl_backend_error</i> defined object, which may end up in cache.</p>
<p>The subroutine may terminate with calling <b>return()</b> with one of the following keywords:</p> <pre><b>fail</b>
see <i>fail</i> section above
<b>restart</b>
see <i>restart</i> section above
<b>deliver</b>
Directly deliver the object defined by <i>vcl_synth</i> to the client
without calling <i>vcl_deliver</i>.
</pre>

<h3>Backend Side</h3> <h3>vcl_backend_fetch</h3>
<p>Called before sending the backend request. In this subroutine you typically alter the request before it gets to the backend.</p>
<p>The <i>vcl_backend_fetch</i> subroutine may terminate with calling <b>return()</b> with one of the following keywords:</p> <pre><b>fail</b>
see <i>fail</i> section above
<b>abandon</b>
see <i>abandon</i> section above
<b>fetch</b>
Fetch the object from the backend.
<b>error(status code, reason)</b>
Transition to <i>vcl_backend_error</i> with <b>beresp.status</b> and
<b>beresp.reason</b> being preset to the arguments of <b>error()</b> if
arguments are provided.
</pre>

<p>Before calling <i>vcl_backend_fetch</i>, Varnish core prepares the <i>bereq</i> backend request as follows:</p> <dl> 
<dt>•</dt> 
<dd>Unless the request is a <i>pass</i>,</dd>
</dl> <ul> <li>set <b>bereq.method</b> to <b>GET</b> and <b>bereq.proto</b> to <b>HTTP/1.1</b> and</li> <li>set <b>bereq.http.Accept_Encoding</b> to <b>gzip</b> if <i>ref_param_http_gzip_support</i> is enabled.</li>
</ul>
<ul> <li>If there is an existing cache object to be revalidated, set <b>bereq.http.If-Modified-Since</b> from its <b>Last-Modified</b> header and/or set <b>bereq.http.If-None-Match</b> from its <b>Etag</b> header</li> <li>Set <b>bereq.http.X-Varnish</b> to the current transaction id (<i>vxid</i>)</li>
</ul><p>These changes can be undone or modified in <i>vcl_backend_fetch</i> before the backend request is issued.</p>
<p>In particular, to cache non-GET requests, <b>req.method</b> needs to be saved to a header or variable in <i>vcl_recv</i> and restored to <b>bereq.method</b>. Notice that caching non-GET requests typically also requires changing the cache key in <i>vcl_hash</i> e.g. by also hashing the request method and/or request body.</p>
<p>HEAD request can be satisfied from cached GET responses.</p> <h3>vcl_backend_response</h3>
<p>Called after the response headers have been successfully retrieved from the backend.</p>
<p>The <i>vcl_backend_response</i> subroutine may terminate with calling <b>return()</b> with one of the following keywords:</p> <pre><b>fail</b>
see <i>fail</i> section above
<b>abandon</b>
see <i>abandon</i> section above
<b>deliver</b>
For a 304 response, create an updated cache object.
Otherwise, fetch the object body from the backend and initiate
delivery to any waiting client requests, possibly in parallel
(streaming).
<b>retry</b>
Retry the backend transaction. Increases the <i>retries</i> counter.
If the number of retries is higher than <i>max_retries</i>,
control will be passed to <i>vcl_backend_error</i>.
<b>pass(duration)</b>
Mark the object as a hit-for-pass for the given duration. Subsequent
lookups hitting this object will be turned into passed transactions,
as if <b>vcl_recv</b> had returned <b>pass</b>.
<b>error(status code, reason)</b>
Transition to <i>vcl_backend_error</i> with <b>beresp.status</b> and
<b>beresp.reason</b> being preset to the arguments of <b>error()</b> if
arguments are provided.
</pre>

<h3>vcl_backend_error</h3>
<p>This subroutine is called if we fail the backend fetch or if <i>max_retries</i> has been exceeded.</p>
<p>Returning with <i>abandon</i> does not leave a cache object.</p>
<p>If returning with <b>deliver</b> and a <b>beresp.ttl &gt; 0s</b>, a synthetic cache object is generated in VCL, whose body may be constructed using the <b>synthetic()</b> function.</p>
<p>When there is a waiting list on the object, the default <b>ttl</b> will be positive (currently one second), set before entering <b>vcl_backend_error</b>. This is to avoid request serialization and hammering on a potentially failing backend.</p>
<p>Since these synthetic objects are cached in these special circumstances, be cautious with putting private information there. If you really must, then you need to explicitly set <b>beresp.ttl</b> to zero in <b>vcl_backend_error</b>.</p>
<p>The <i>vcl_backend_error</i> subroutine may terminate with calling <b>return()</b> with one of the following keywords:</p> <pre><b>fail</b>
see <i>fail</i> section above
<b>abandon</b>
see <i>abandon</i> section above
<b>deliver</b>
Deliver and possibly cache the object defined in
<i>vcl_backend_error</i> <b>as if it was fetched from the backend</b>, also
referred to as a &quot;backend synth&quot;.
<b>retry</b>
Retry the backend transaction. Increases the <i>retries</i> counter.
If the number of retries is higher than <i>max_retries</i>,
<i>vcl_synth</i> on the client side is called with <b>resp.status</b>
preset to 503.
</pre>

<h3>During vcl.load / vcl.discard</h3> <h3>vcl_init</h3>
<p>Called when VCL is loaded, before any requests pass through it. Typically used to initialize VMODs.</p>
<p>The <i>vcl_init</i> subroutine may terminate with calling <b>return()</b> with one of the following keywords:</p> <pre><b>ok</b>
Normal return, VCL continues loading.
<b>fail</b>
Abort loading of this VCL.
</pre>

<h3>vcl_fini</h3>
<p>Called when VCL is discarded only after all requests have exited the VCL. Typically used to clean up VMODs.</p>
<p>The <i>vcl_fini</i> subroutine may terminate with calling <b>return()</b> with one of the following keywords:</p> <pre><b>ok</b>
Normal return, VCL will be discarded.
</pre>

<h2>SEE ALSO</h2> <ul> <li><i><a href="/docs/linux/man/1-varnishd/">varnishd</a>(1)</i></li> <li><i><a href="/docs/linux/man/7-vcl/">vcl</a>(7)</i></li>
</ul><h2>COPYRIGHT</h2>
<p>This document is licensed under the same license as Varnish itself. See LICENSE for details.</p> <ul> <li>Copyright (c) 2006 Verdens Gang AS</li> <li>Copyright (c) 2006-2021 Varnish Software AS</li>
</ul>
