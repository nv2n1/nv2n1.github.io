---
title: "ng_sscop(4)"
name: "ng_sscop"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ng_sscop/"
description: "ng_sscop – netgraph SSCOP node type"
---

<p><code>ng_sscop</code> – netgraph SSCOP node type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netnatm/saal/sscopdef.h&gt;
#include &lt;netgraph/atm/ng_sscop.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>sscop</code> netgraph node type implements the ITU-T standard Q.2110. This standard describes the so called Service Specific Connection Oriented Protocol (SSCOP) that is used to carry signalling messages over the private and public UNIs and the public NNI. This protocol is a transport protocol with selective acknowledgements, and can be tailored to the environment. This implementation is a full implementation of that standard.</p>
<p>After creation of the node, the SSCOP instance must be created by sending an “enable” message to the node. If the node is enabled, the SSCOP parameters can be retrieved and modified and the protocol can be started.</p>
<p>The node is shut down either by a <code>NGM_SHUTDOWN</code> message, or when all hooks are disconnected.</p> <h2>HOOKS</h2>
<p>Each <code>sscop</code> node has three hooks with fixed names:</p>
<dl> 
<dt><var>lower</var></dt> 
<dd>This hook must be connected to a node that ensures transport of packets to and from the remote peer node. Normally this is a ng_atm(4) node with an AAL5 hook, but the <code>sscop</code> node is able to work on any packet-transporting layer, like, for example, IP or UDP. The node handles flow control messages received on this hook: if it receives a <code>NGM_HIGH_WATER_PASSED</code> message, it declares the “lower layer busy” state. If a <code>NGM_LOW_WATER_PASSED</code> message is received, the busy state is cleared. Note that the node does not look at the message contents of these flow control messages.</dd> 
<dt><var>upper</var></dt> 
<dd>This is the interface to the SSCOP user. This interface uses the following message format: <pre>struct sscop_arg {
	uint32_t sig;
	uint32_t arg;	/* opt. sequence number or clear-buff */
	u_char	 data[];
};</pre> <p>The <var>sig</var> field is one of the signals defined in the standard:</p> <pre>enum sscop_aasig {
    SSCOP_ESTABLISH_request,	/* &lt;- UU, BR */
    SSCOP_ESTABLISH_indication,	/* -&gt; UU */
    SSCOP_ESTABLISH_response,	/* &lt;- UU, BR */
    SSCOP_ESTABLISH_confirm,	/* -&gt; UU */

    SSCOP_RELEASE_request,	/* &lt;- UU */
    SSCOP_RELEASE_indication,	/* -&gt; UU, SRC */
    SSCOP_RELEASE_confirm,	/* -&gt; */

    SSCOP_DATA_request,		/* &lt;- MU */
    SSCOP_DATA_indication,	/* -&gt; MU, SN */

    SSCOP_UDATA_request,	/* &lt;- MU */
    SSCOP_UDATA_indication,	/* -&gt; MU */

    SSCOP_RECOVER_indication,	/* -&gt; */
    SSCOP_RECOVER_response,	/* &lt;- */

    SSCOP_RESYNC_request,	/* &lt;- UU */
    SSCOP_RESYNC_indication,	/* -&gt; UU */
    SSCOP_RESYNC_response,	/* &lt;- */
    SSCOP_RESYNC_confirm,	/* -&gt; */

    SSCOP_RETRIEVE_request,	/* &lt;- RN */
    SSCOP_RETRIEVE_indication,	/* -&gt; MU */
    SSCOP_RETRIEVE_COMPL_indication,/* -&gt; */
};</pre> <p>The arrows in the comment show the direction of the signal, whether it is a signal that comes out of the node (‘<code>-&gt;</code>’), or is sent by the node user to the node (‘<code>&lt;-</code>’). The <var>arg</var> field contains the argument to some of the signals: it is either a PDU sequence number, or the <code>CLEAR-BUFFER</code> flag. There are a number of special sequence numbers for some operations:</p>  <dl> 
<dt><code>SSCOP_MAXSEQNO</code></dt> 
<dd>maximum legal sequence number</dd> 
<dt><code>SSCOP_RETRIEVE_UNKNOWN</code></dt> 
<dd>retrieve transmission queue</dd> 
<dt><code>SSCOP_RETRIEVE_TOTAL</code></dt> 
<dd>retrieve transmission buffer and queue</dd> </dl> <p>For signals that carry user data (as, for example, <code>SSCOP_DATA_request</code>) these two fields are followed by the variable sized user data.</p> <p>If the <var>upper</var> hook is disconnected and the SSCOP instance is not in the idle state, and the <var>lower</var> hook is still connected, an <code>SSCOP_RELEASE_request</code> is executed to release the SSCOP connection.</p> </dd> 
<dt><var>manage</var></dt> 
<dd>This is the management interface defined in the standard. The data structure used here is: <pre>struct sscop_marg {
	uint32_t sig;
	u_char	 data[];
};</pre> <p>Here <var>sig</var> is one of</p> <pre>enum sscop_maasig {
    SSCOP_MDATA_request,	/* &lt;- MU */
    SSCOP_MDATA_indication,	/* -&gt; MU */
    SSCOP_MERROR_indication,	/* -&gt; CODE, CNT */
};</pre> <p>The <code>SSCOP_MDATA</code> signals are followed by the actual management data, where the <code>SSCOP_MERROR</code> signal has the form:</p> <pre>struct sscop_merr {
	uint32_t sig;
	uint32_t err;	/* error code */
	uint32_t cnt;	/* error count */
};</pre> </dd>
</dl> <h2>CONTROL MESSAGES</h2>
<p>The <code>sscop</code> node understands the generic control messages, plus the following:</p>
<dl> 
<dt><code>NGM_SSCOP_SETPARAM</code> (<code>setparam</code>)</dt> 
<dd>Sets operational parameters of the SSCOP instance and takes the following structure: <pre>struct ng_sscop_setparam {
	uint32_t		mask;
	struct sscop_param	param;
};</pre> <p>The sub-structure <var>param</var> contains the parameters to set, and the <var>mask</var> field contains a bit mask, telling which of the parameters to set, and which to ignore. If a bit is set, the corresponding parameter is set. The parameters are:</p> <pre>struct sscop_param {
	uint32_t timer_cc;	/* timer_cc in msec */
	uint32_t timer_poll;	/* timer_poll im msec */
	uint32_t timer_keep_alive;/* timer_keep_alive in msec */
	uint32_t timer_no_response;/*timer_no_response in msec */
	uint32_t timer_idle;	/* timer_idle in msec */
	uint32_t maxk;		/* maximum user data in bytes */
	uint32_t maxj;		/* maximum u-u info in bytes */
	uint32_t maxcc;		/* max. retransmissions for control packets */
	uint32_t maxpd;		/* max. vt(pd) before sending poll */
	uint32_t maxstat;	/* max. number of elements in stat list */
	uint32_t mr;		/* initial window */
	uint32_t flags;		/* flags */
};</pre> <p>The <var>flags</var> field contains the following flags influencing SSCOP operation:</p>  <dl> 
<dt><code>SSCOP_ROBUST</code></dt> 
<dd>enable atmf/97-0216 robustness enhancement</dd> 
<dt><code>SSCOP_POLLREX</code></dt> 
<dd>send POLL after each retransmission</dd> </dl> <p>The bitmap has the following bits:</p>  <dl> 
<dt><code>SSCOP_SET_TCC</code></dt> 
<dd>set <var>timer_cc</var></dd> 
<dt><code>SSCOP_SET_TPOLL</code></dt> 
<dd>set <var>timer_poll</var></dd> 
<dt><code>SSCOP_SET_TKA</code></dt> 
<dd>set <var>timer_keep_alive</var></dd> 
<dt><code>SSCOP_SET_TNR</code></dt> 
<dd>set <var>timer_no_response</var></dd> 
<dt><code>SSCOP_SET_TIDLE</code></dt> 
<dd>set <var>timer_idle</var></dd> 
<dt><code>SSCOP_SET_MAXK</code></dt> 
<dd>set <var>maxk</var></dd> 
<dt><code>SSCOP_SET_MAXJ</code></dt> 
<dd>set <var>maxj</var></dd> 
<dt><code>SSCOP_SET_MAXCC</code></dt> 
<dd>set <var>maxcc</var></dd> 
<dt><code>SSCOP_SET_MAXPD</code></dt> 
<dd>set <var>maxpd</var></dd> 
<dt><code>SSCOP_SET_MAXSTAT</code></dt> 
<dd>set <var>maxstat</var></dd> 
<dt><code>SSCOP_SET_MR</code></dt> 
<dd>set the initial window</dd> 
<dt><code>SSCOP_SET_ROBUST</code></dt> 
<dd>set or clear <code>SSCOP_ROBUST</code></dd> 
<dt><code>SSCOP_SET_POLLREX</code></dt> 
<dd>set or clear <code>SSCOP_POLLREX</code></dd> </dl> <p>The node responds to the <code>NGM_SSCOP_SETPARAM</code> message with the following response:</p> <pre>struct ng_sscop_setparam_resp {
	uint32_t mask;
	int32_t	 error;
};</pre> <p>Here <var>mask</var> contains a bitmask of the parameters that the user requested to set, but that could not be set and <var>error</var> is an <a href="/docs/linux/man/2-errno/">errno</a>(2) code describing why the parameter could not be set.</p> </dd> 
<dt><code>NGM_SSCOP_GETPARAM</code> (<code>getparam</code>)</dt> 
<dd>This message returns the current operational parameters of the SSCOP instance in a <var>sscop_param</var> structure.</dd> 
<dt><code>NGM_SSCOP_ENABLE</code> (<code>enable</code>)</dt> 
<dd>This message creates the actual SSCOP instance and initializes it. Until this is done, parameters may neither be retrieved nor set, and all messages received on any hook are discarded.</dd> 
<dt><code>NGM_SSCOP_DISABLE</code> (<code>disable</code>)</dt> 
<dd>Destroy the SSCOP instance. After this, all messages on any hooks are discarded.</dd> 
<dt><code>NGM_SSCOP_SETDEBUG</code> (<code>setdebug</code>)</dt> 
<dd>Set debugging flags. The argument is a <var>uint32_t</var>.</dd> 
<dt><code>NGM_SSCOP_GETDEBUG</code> (<code>getdebug</code>)</dt> 
<dd>Retrieve the actual debugging flags. Needs no arguments and responds with a <var>uint32_t</var>.</dd> 
<dt><code>NGM_SSCOP_GETSTATE</code> (<code>getstate</code>)</dt> 
<dd>Responds with the current state of the SSCOP instance in a <var>uint32_t</var>. If the node is not enabled, the retrieved state is 0.</dd>
</dl> <h2>FLOW CONTROL</h2>
<p>Flow control works on the upper and on the lower layer interface. At the lower layer interface, the two messages, <code>NGM_HIGH_WATER_PASSED</code> and <code>NGM_LOW_WATER_PASSED</code>, are used to declare or clear the “lower layer busy” state of the protocol.</p>
<p>At the upper layer interface, the <code>sscop</code> node handles three types of flow control messages:</p>
<dl> 
<dt><code>NGM_HIGH_WATER_PASSED</code></dt> 
<dd>If this message is received, the SSCOP stops moving the receive window. Each time a data message is handed over to the upper layer, the receive window is moved by one message. Stopping these updates means that the window will start to close and if the peer has sent all messages allowed by the current window, it stops transmission. This means that the upper layer must be able to still receive a full window amount of messages.</dd> 
<dt><code>NGM_LOW_WATER_PASSED</code></dt> 
<dd>This will re-enable the automatic window updates, and if the space indicated in the message is larger than the current window, the window will be opened by that amount. The space is computed as the difference of the <var>max_queuelen_packets</var> and <var>current</var> members of the <var>ngm_queue_state</var> structure.</dd> 
<dt><code>NGM_SYNC_QUEUE_STATE</code></dt> 
<dd>If the upper layer buffer filling state, as indicated by <var>current</var>, is equal to or greater than <var>high_watermark</var> then the message is ignored. If this is not the case, the amount of receiver space is computed as the difference of <var>max_queuelen_packets</var> and <var>current</var> if automatic window updates are currently allowed, and as the difference of <var>high_water_mark</var> and <var>current</var> if window updates are disabled. If the resulting value is larger than the current window, the current window is opened up to this value. Automatic window updates are enabled if they were disabled.</dd>
</dl> <h2>SEE ALSO</h2>
<p>netgraph(4), ng_atm(4), ng_sscfu(4), ngctl(8)</p> <h2>AUTHORS</h2>
<p>Harti Brandt &lt;<a href="mailto:harti@FreeBSD.org">harti@FreeBSD.org</a>&gt;</p>
