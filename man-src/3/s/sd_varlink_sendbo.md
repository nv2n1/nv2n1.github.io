---
title: "sd_varlink_sendbo(3)"
name: "sd_varlink_sendbo"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_varlink_sendbo/"
description: "sd_varlink_send, sd_varlink_sendb, sd_varlink_sendbo – Enqueues a Varlink method call, not expecting a reply"
---

<p>sd_varlink_send, sd_varlink_sendb, sd_varlink_sendbo – Enqueues a Varlink method call, not expecting a reply</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-varlink.h&gt;
int sd_varlink_send(sd_varlink *link, const char *method, sd_json_variant *parameters);
int sd_varlink_sendb(sd_varlink *link, const char *method, ...);
int sd_varlink_sendbo(sd_varlink *link, const char *method, ...);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_varlink_send()</b> submits a method call via a Varlink connection. It takes the Varlink connection object, a method name as string parameter, and a JSON object containing the parameters to pass as function parameters. This call is asynchronous: the message will not be delivered immediately but only once <b>sd_varlink_process</b>(3) is invoked (which will happen automatically in one of the following event loop iterations if the Varlink connection is attached to an even loop).</p>
<p><b>sd_varlink_sendb()</b> is similar to <b>sd_varlink_send()</b>, but instead of expecting a fully constructed <b>sd_json_variant</b> object carrying the parameters, this object is constructed on-the-fly directly from the parameter list, in a style identical to <b>sd_json_build</b>(3).</p>
<p><b>sd_varlink_sendbo()</b> is identical to <b>sd_varlink_sendb()</b>, but an enclosing object is implicitly added, so that the parameter list is expected to consist of field pairs only. For details about the expected argument list, see <b>sd_json_buildo</b>(3).</p>
<p>Use <b>sd_varlink_send()</b>, <b>sd_varlink_sendb()</b> and <b>sd_varlink_sendbo()</b> only if no method call results are required, as they neither provide return parameters nor success/failure information. Use <b>sd_varlink_call</b>(3) (and related calls) to submit a method call synchronously, returning the server's response.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sd_varlink_send()</b>, <b>sd_varlink_sendb()</b> and <b>sd_varlink_sendbo()</b> return a non-negative integer. On failure, they return a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>An argument is invalid.</p>
<p><b>-ENOMEM</b></p>
<p>Memory allocation failed.</p>
<p><b>-ENOTCONN</b></p>
<p>The Varlink connection object is not connected.</p>
<p><b>-EBUSY</b></p>
<p>The Varlink connection object is already used for other purposes, i.e. executing a method call or similar.</p>
<p><b>-ENOBUFS</b></p>
<p>The internal limit of queued messages for the Varlink connection has been reached. This limit is set very high, and hitting it typically indicates that the Varlink connection object is stalled — possibly because <b>sd_varlink_process()</b> has not been called regularly enough, or because the peer is not processing any queued messages. This limit is a safety precaution to ensure a stalled peer will not result in unbounded memory allocations on the client side.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_varlink_send()</b>, <b>sd_varlink_sendb()</b>, <b>sd_varlink_sendbo()</b> were added in version 257.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-varlink</b>(3), <b>sd_varlink_call</b>(3), <b>sd_varlink_build</b>(3)</p>
