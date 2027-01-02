---
title: "nng_ctx(5)"
name: "nng_ctx"
section: "5"
letter: "n"
url: "/docs/linux/man/5-nng_ctx/"
description: "nng_ctx – protocol context"
---

<p>nng_ctx – protocol context</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
typedef struct nng_ctx_s nng_ctx</code></pre><h2>DESCRIPTION</h2>
<p>An nng_ctx is a handle to an underlying context object, which keeps the protocol state for some stateful protocols. The purpose of a separate context object is to permit applications to share a single socket, with its various underlying dialers, listeners, and pipes, while still benefiting from separate state tracking.</p>
<p>For example, a <i>req</i> context will contain the request ID of any sent request, a timer to retry the request on failure, and so forth. A separate context on the same socket can have similar data, but corresponding to a completely different request.</p>

<p><br/>
<b>Important</b></p><p>The nng_ctx structure is always passed by value (both <br/> for input parameters and return values), and should be treated opaquely. Passing structures this way gives the compiler a chance to perform accurate type checks in functions passing values of this type.</p>
 <p>All contexts share the same socket, and so some options, as well as the underlying transport details, will be common to all contexts on that socket.</p>

<p><br/>
<b>Note</b></p><p>Not every protocol supports separate contexts. <br/> See the protocol-specific documentation for further details about whether contexts are supported, and details about what options are supported for contexts.</p>
 <p>Protocols that make use of contexts will also have a default context that is used when the socket global operations are used. Operations using the global context will generally not interfere with any other contexts, except that certain socket options may affect socket global behavior.</p>

<p>Historically, applications wanting to use a stateful protocol concurrently would have to resort to raw mode sockets, which bypasses much of the various protocol handling, leaving it to up to the application to do so. Contexts make it possible to still benefit from advanced protocol handling, including timeouts, retries, and matching requests to responses, while doing so concurrently.</p>

<p><br/>
<b>Note</b></p><p>Raw mode sockets do not support contexts, since <br/> there is generally no state tracked for them, and thus contexts make no sense.</p>
 
<p><br/>
<b>Tip</b></p><p>Contexts are an excellent mechanism to use when building concurrent <br/> applications, and should be used in lieu of raw mode sockets when possible.</p>
 
<p><br/>
<b>Important</b></p><p>Use of file descriptor polling (with descriptors <br/> obtained using the NNG_OPT_RECVFD or NNG_OPT_SENDFD options) while contexts are in use on the same socket is not supported, and may lead to unpredictable behavior. These asynchronous methods should not be mixed on the same socket.</p>
 <h3>Initialization</h3>
<p>A context may be initialized using the macro NNG_CTX_INITIALIZER before it is opened, to prevent confusion with valid open contexts.</p> <h2>EXAMPLE</h2>
<p>The following program fragment demonstrates the use of contexts to implement a concurrent <i>rep</i> service that simply echos messages back to the sender.</p>
 <pre>struct echo_context {
    nng_ctx ctx;
    nng_aio *aio;
    enum { INIT, RECV, SEND } state;
};
void
echo(void *arg)
{
    struct echo_context *ec = arg;
    switch (ec-&gt;state) {
    case INIT:
        ec-&gt;state = RECV;
        nng_ctx_recv(ec-&gt;ctx, ec-&gt;aio);
        return;
    case RECV:
        if (nng_aio_result(ec-&gt;aio) != 0) {
            // ... handle error
        }
        // We reuse the message on the ec-&gt;aio
        ec-&gt;state = SEND;
        nng_ctx_send(ec-&gt;ctx, ec-&gt;aio);
        return;
    case SEND:
        if (nng_aio_result(ec-&gt;aio) != 0) {
            // ... handle error
        }
        ec-&gt;state = RECV;
        nng_ctx_recv(ec-&gt;ctx, ec-&gt;aio);
        return;
    }
}</pre> <p>Given the above fragment, the following example shows setting up the service. It assumes that the socket has already been created and any transports set up as well with functions such as nng_dial() or nng_listen().</p>
 <pre>#define CONCURRENCY 1024
static struct echo_context ecs[CONCURRENCY];
void
start_echo_service(nng_socket rep_socket)
{
    for (int i = 0; i &lt; CONCURRENCY; i++) {
        // error checks elided for clarity
        nng_ctx_open(&amp;ecs[i].ctx, rep_socket);
        nng_aio_alloc(&amp;ecs[i].aio, echo, ecs+i);
        ecs[i].state = INIT;
        echo(ecs+i); // start it running
    }
}</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-libnng/">libnng</a>(3), <a href="/docs/linux/man/3-nng_ctx_close/">nng_ctx_close</a>(3), <a href="/docs/linux/man/3-nng_ctx_open/">nng_ctx_open</a>(3), <a href="/docs/linux/man/3-nng_ctx_get/">nng_ctx_get</a>(3), <a href="/docs/linux/man/3-nng_ctx_id/">nng_ctx_id</a>(3), <a href="/docs/linux/man/3-nng_ctx_recv/">nng_ctx_recv</a>(3), nng_ctx_recvmsg(3), <a href="/docs/linux/man/3-nng_ctx_send/">nng_ctx_send</a>(3), nng_ctx_sendmsg(3), <a href="/docs/linux/man/3-nng_ctx_set/">nng_ctx_set</a>(3), nng_dialer(5), nng_listener(5), nng_socket(5), nng_options(5), nng(7)</p>
