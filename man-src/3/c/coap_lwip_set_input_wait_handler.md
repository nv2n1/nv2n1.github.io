---
title: "coap_lwip_set_input_wait_handler(3)"
name: "coap_lwip_set_input_wait_handler"
section: "3"
letter: "c"
url: "/docs/linux/man/3-coap_lwip_set_input_wait_handler/"
description: "coap_lwip, coap_lwip_dump_memory_pools, coap_lwip_set_input_wait_handler – Work with CoAP lwip specific API handler"
---

<p>coap_lwip, coap_lwip_dump_memory_pools, coap_lwip_set_input_wait_handler – Work with CoAP lwip specific API handler</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;coap3/coap.h&gt;
void coap_lwip_set_input_wait_handler(coap_context_t *context, coap_lwip_input_wait_handler_t handler, void *input_arg);
void coap_lwip_dump_memory_pools(coap_log_t log_level);</code></pre><h2>DESCRIPTION</h2>
<p>This man page describes the additional libcoap functions that are available for working with LwIP implementations.</p>
<p><b>NOTE:</b> If the following line is defined in lwipopts.h, then libcoap will reserve space for one response PDU when allocating coap_pdu_t structures.</p>
 <pre>#define MEMP_STATS 1</pre> <h2>CALLBACK HANDLER</h2>
<p><b>Callback Type: coap_lwip_input_wait_handler_t</b></p>
 <pre>/**
 * LwIP callback handler that can be used to wait / timeout for the
 * next input packet.
 *
 * @param arg The argument passed to the coap_lwip_set_input_wait_handler()
 *            function.
 * @param milli_secs Suggested number of milli secs to wait before returning
 *                   if no input.
 *
 * @return @c 1 if packet received, @c 0 for timeout, else @c -1 on error.
 */
typedef int (*coap_lwip_input_wait_handler_t)(void* arg, uint32_t milli_secs);</pre> <h2>FUNCTIONS</h2>
<p><b>Function: coap_lwip_set_input_wait_handler()</b></p>
<p>The <b>coap_lwip_set_input_wait_handler</b>() function is used to define a callback <i>handler</i> that is invoked by <b>coap_io_process</b>(3) which passes in the <i>input_arg</i> parameter along with a suggested milli-sec wait time parameter in case there is no input. This callback <i>handler</i> is used to wait for (and probably times out) the next input packet. This allows the application to define whatever mechanism it wants use for this process.</p>
<p><b>Function: coap_lwip_dump_memory_pools()</b></p>
<p>The <b>coap_lwip_dump_memory_pools</b>() function is used to dump out the current state of the LwIP memory pools at logging level <i>log_level</i>.</p>
<p>This function is always invoked by <b>coap_free_context</b>(3) with a <i>log_level</i> of COAP_LOG_DEBUG.</p>
<p><b>NOTE:</b> For information to be printed out, you need the following two lines in lwipopts.h</p>
 <pre>#define MEMP_STATS         1
#define LWIP_STATS_DISPLAY 1</pre> <h2>SEE ALSO</h2>
<p><b>coap_context</b>(3) and <b>coap_io</b>(3)</p> <h2>FURTHER INFORMATION</h2>
<p>See</p>
<p>&quot;RFC7252: The Constrained Application Protocol (CoAP)&quot;</p>
<p>for further information.</p> <h2>BUGS</h2>
<p>Please raise an issue on GitHub at https://github.com/obgm/libcoap/issues to report any bugs.</p>
<p>Please raise a Pull Request at https://github.com/obgm/libcoap/pulls for any fixes.</p> <h2>AUTHORS</h2>
<p>The libcoap project &lt;libcoap-developers@lists.sourceforge.net&gt;</p>
