---
title: "ng_sscfu(4)"
name: "ng_sscfu"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ng_sscfu/"
description: "ng_sscfu – netgraph SSCF at the UNI node type"
---

<p><code>ng_sscfu</code> – netgraph SSCF at the UNI node type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netnatm/saal/sscopdef.h&gt;
#include &lt;netnatm/saal/sscfudef.h&gt;
#include &lt;netgraph/atm/ng_sscfu.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>sscfu</code> netgraph node type implements ITU-T recommendation Q.2130. This recommendation specifies the Service Specific Coordination Function at the UNI. This is a thin sub-layer between the SSCOP (see ng_sscop(4)) and the UNI signalling. This node does not really implement a protocol but provides a mapping between the signals at the upper layer of the SSCOP and the signals the UNI expects at its lower layer. It also provides default values for the parameters of the SSCOP.</p>
<p>After creation of the node, the SSCF instance must be created by sending an “enable” message to the node. If the node is enabled, default SSCOP parameters can be retrieved and set in the corresponding SSCOP instance.</p>
<p>The node is shut down either by a <code>NGM_SHUTDOWN</code> message, or when all hooks are disconnected.</p> <h2>HOOKS</h2>
<p>Each <code>sscfu</code> node has two hooks with fixed names:</p>
<dl> 
<dt><var>lower</var></dt> 
<dd>This hook is the interface to the SSCOP. The interface expected here is exactly that which is exported by the ng_sscop(4) node type.</dd> 
<dt><var>upper</var></dt> 
<dd>This is the interface to the UNI. It uses the following message format: <pre>struct sscfu_arg {
	uint32_t sig;
	u_char	 data[];
};</pre> <p>The <var>sig</var> field is one of the following signals:</p> <pre>enum saal_sig {
    SAAL_ESTABLISH_request,	/* U -&gt; SAAL: (UU) */
    SAAL_ESTABLISH_indication,	/* SAAL -&gt; U: (UU) */
    SAAL_ESTABLISH_confirm,	/* SAAL -&gt; U: (UU) */
    SAAL_RELEASE_request,	/* U -&gt; SAAL: (UU) */
    SAAL_RELEASE_confirm,	/* SAAL -&gt; U: */
    SAAL_RELEASE_indication,	/* SAAL -&gt; U: (UU) */
    SAAL_DATA_request,		/* U -&gt; SAAL: (DATA) */
    SAAL_DATA_indication,	/* SAAL -&gt; U: (DATA) */
    SAAL_UDATA_request,		/* U -&gt; SAAL: (UDATA) */
    SAAL_UDATA_indication,	/* SAAL -&gt; U: (UDATA) */
};</pre> <p>The arrows in the comment show the direction of the signal, whether it is a signal that comes out of the node (‘<code>-&gt;</code>’), or is sent by the node user to the node (‘<code>&lt;-</code>’). The type of the data expected for the signal is specified in parentheses. This data starts at the <var>data</var> field of the message structure.</p> </dd>
</dl>
<p>If the <var>lower</var> hook is disconnected and the node is enabled, the protocol state is reset.</p> <h2>CONTROL MESSAGES</h2>
<p>The <code>sscfu</code> node understands the generic messages plus the following:</p>
<dl> 
<dt><code>NGM_SSCFU_GETDEFPARAM</code> (<code>getdefparam</code>)</dt> 
<dd>This message returns a <var>sscop_param</var> structure, which contains the default parameters for the SSCOP at the UNI. This structure should be used for a <code>NGM_SSCOP_SETPARAM</code> message to the SSCOP node below the SSCF.</dd> 
<dt><code>NGM_SSCFU_ENABLE</code> (<code>enable</code>)</dt> 
<dd>This message creates the actual SSCF instance and initializes it. Until this is done, parameters may neither be retrieved nor set, and all messages received on any hook are discarded.</dd> 
<dt><code>NGM_SSCFU_DISABLE</code> (<code>disable</code>)</dt> 
<dd>Destroy the SSCF instance. After this, all messages on any hooks are discarded.</dd> 
<dt><code>NGM_SSCFU_GETDEBUG</code> (<code>getdebug</code>)</dt> 
<dd>Retrieve the debugging flags in a <var>uint32_t</var>.</dd> 
<dt><code>NGM_SSCFU_SETDEBUG</code> (<code>setdebug</code>)</dt> 
<dd>Set debugging flags. The argument must be a <var>uint32_t</var>.</dd> 
<dt><code>NGM_SSCFU_GETSTATE</code> (<code>getstate</code>)</dt> 
<dd>Retrieve the current state of the SSCFU instance in a <var>uint32_t</var>. If the node has not been enabled, 0 is returned.</dd>
</dl> <h2>SEE ALSO</h2>
<p>netgraph(4), ng_atm(4), ng_sscop(4), ngctl(8)</p> <h2>AUTHORS</h2>
<p>Harti Brandt &lt;<a href="mailto:harti@FreeBSD.org">harti@FreeBSD.org</a>&gt;</p>
