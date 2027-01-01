---
title: "ng_pppoe(4)"
name: "ng_pppoe"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ng_pppoe/"
description: "ng_pppoe – RFC 2516 PPPoE protocol netgraph node type"
---

<p><code>ng_pppoe</code> – RFC 2516 PPPoE protocol netgraph node type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;net/ethernet.h&gt;
#include &lt;netgraph.h&gt;
#include &lt;netgraph/ng_pppoe.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>pppoe</code> node type performs the PPPoE protocol. It is used in conjunction with the netgraph(4) extensions to the Ethernet framework to divert and inject Ethernet packets to and from a PPP agent (which is not specified).</p>
<p>The <code>NGM_PPPOE_GET_STATUS</code> control message can be used at any time to query the current status of the PPPoE module. The only statistics presently available are the total packet counts for input and output. This node does not yet support the <code>NGM_TEXT_STATUS</code> control message.</p> <h2>HOOKS</h2>
<p>This node type supports the following hooks:</p>
<dl> 
<dt><var>ethernet</var></dt> 
<dd>The hook that should normally be connected to an ng_ether(4) node. Once connected, <code>ng_pppoe</code> will send a message down this hook to determine Ethernet address of the underlying node. Obtained address will be stored and then used for outgoing datagrams.</dd> 
<dt><var>debug</var></dt> 
<dd>Presently no use.</dd> 
<dt><var>[unspecified]</var></dt> 
<dd>Any other name is assumed to be a session hook that will be connected to a PPP client agent, or a PPP server agent.</dd>
</dl> <h2>CONTROL MESSAGES</h2>
<p>This node type supports the generic control messages, plus the following:</p>
<dl> 
<dt><code>NGM_PPPOE_GET_STATUS</code></dt> 
<dd>This command returns status information in a <code>struct ngpppoestat</code>: <pre>struct ngpppoestat {
    u_int   packets_in;     /* packets in from Ethernet */
    u_int   packets_out;    /* packets out towards Ethernet */
};</pre> </dd> 
<dt><code>NGM_TEXT_STATUS</code></dt> 
<dd>This generic message returns a human-readable version of the node status. (not yet)</dd> 
<dt><code>NGM_PPPOE_CONNECT</code> (<code>pppoe_connect</code>)</dt> 
<dd>Tell a nominated newly created hook that its session should enter the state machine as a client. It must be newly created and a service name can be given as an argument. It is legal to specify a zero-length service name, this is common on some DSL setups. It is possible to request a connection to a specific access concentrator, and/or set a specific Host-Uniq tag, required by some Internet providers, using the &quot;<code>[AC-Name][Host-Uniq|]Service-Name</code>&quot; syntax. To set a binary Host-Uniq, it must be encoded as a hexadecimal lowercase string and prefixed with &quot;<code>0x</code>&quot;, for example &quot;<code>0x6d792d746167</code>&quot; is equivalent to &quot;<code>my-tag</code>&quot;. A session request packet will be broadcast on the Ethernet. This command uses the <code>ngpppoe_init_data</code> structure shown below. For example, this init data argument can be used to connect to &quot;<code>my-isp</code>&quot; service with &quot;<code>my-host</code>&quot; uniq tag, accepting only &quot;<code>remote-ac</code>&quot; as access concentrator: <pre>&quot;remote-ac\my-host|my-isp&quot;</pre> </dd> 
<dt><code>NGM_PPPOE_LISTEN</code> (<code>pppoe_listen</code>)</dt> 
<dd>Tell a nominated newly created hook that its session should enter the state machine as a server listener. The argument given is the name of the service to listen for. A zero-length service name will match all requests for service. A matching service request packet will be passed unmodified back to the process responsible for starting the service. It can then examine it and pass it on to the session that is started to answer the request. This command uses the <code>ngpppoe_init_data</code> structure shown below.</dd> 
<dt><code>NGM_PPPOE_OFFER</code> (<code>pppoe_offer</code>)</dt> 
<dd>Tell a nominated newly created hook that its session should enter the state machine as a server. The argument given is the name of the service to offer. A zero-length service is legal. The State machine will progress to a state where it will await a request packet to be forwarded to it from the startup server, which in turn probably received it from a LISTEN mode hook (see above). This is so that information that is required for the session that is embedded in the original session request packet, is made available to the state machine that eventually answers the request. When the Session request packet is received, the session negotiation will proceed. This command uses the <code>ngpppoe_init_data</code> structure shown below.</dd>
</dl>
<p>The three commands above use a common data structure:</p> <pre>struct ngpppoe_init_data {
    char       hook[NG_HOOKSIZ];       /* hook to monitor on */
    uint16_t   data_len;               /* length of the service name */
    char       data[0];                /* init data goes here */
};</pre> <dl> 
<dt><code>NGM_PPPOE_SUCCESS</code> (<code>pppoe_success</code>)</dt> 
<dd>This command is sent to the node that started this session with one of the above messages, and reports a state change. This message reports successful Session negotiation. It uses the structure shown below, and reports back the hook name corresponding to the successful session.</dd> 
<dt><code>NGM_PPPOE_FAIL</code> (<code>pppoe_fail</code>)</dt> 
<dd>This command is sent to the node that started this session with one of the above messages, and reports a state change. This message reports failed Session negotiation. It uses the structure shown below, and reports back the hook name corresponding to the failed session. The hook will probably have been removed immediately after sending this message.</dd> 
<dt><code>NGM_PPPOE_CLOSE</code> (<code>pppoe_close</code>)</dt> 
<dd>This command is sent to the node that started this session with one of the above messages, and reports a state change. This message reports a request to close a session. It uses the structure shown below, and reports back the hook name corresponding to the closed session. The hook will probably have been removed immediately after sending this message. At present this message is not yet used and a <code>NGM_PPPOE_FAIL</code> message will be received at closure instead.</dd> 
<dt><code>NGM_PPPOE_ACNAME</code></dt> 
<dd>This command is sent to the node that started this session with one of the above messages, and reports the Access Concentrator Name.</dd>
</dl>
<p>The four commands above use a common data structure:</p> <pre>struct ngpppoe_sts {
    char    hook[NG_HOOKSIZ];
};</pre> <dl> 
<dt><code>NGM_PPPOE_GETMODE</code> (<code>pppoe_getmode</code>)</dt> 
<dd>This command returns the current compatibility mode of the node as a string. ASCII form of this message is &quot;<code>pppoe_getmode</code>&quot;. The following keywords can be returned: <dl> 
<dt>&quot;standard&quot;</dt> 
<dd>The node operates according to RFC 2516.</dd> 
<dt>&quot;3Com&quot;</dt> 
<dd>When <code>ng_pppoe</code> is a PPPoE client, it initiates a session encapsulating packets into incorrect 3Com ethertypes. This compatibility option does not affect server mode. In server mode <code>ng_pppoe</code> supports both modes simultaneously, depending on the ethertype, the client used when connecting.</dd> 
<dt>&quot;D-Link&quot;</dt> 
<dd>When <code>ng_pppoe</code> is a PPPoE server serving only specific Service-Name(s), it will respond to a PADI requests with empty Service-Name tag, returning all available Service-Name(s) on node. This option is necessary for compatibility with D-Link DI-614+ and DI-624+ SOHO routers as clients, when serving only specific Service-Name. This compatibility option does not affect client mode.</dd> </dl> </dd> 
<dt><code>NGM_PPPOE_SETMODE</code> (<code>pppoe_setmode</code>)</dt> 
<dd>Configure node to the specified mode. The string argument is required. This command understands the same keywords that are returned by the <code>NGM_PPPOE_GETMODE</code> command. ASCII form of this message is &quot;<code>pppoe_setmode</code>&quot;. For example, the following command will configure the node to initiate the next session in the proprietary 3Com mode: <pre>ngctl msg fxp0:orphans pppoe_setmode '&quot;3Com&quot;'</pre> </dd> 
<dt><code>NGM_PPPOE_SETENADDR</code> (<code>setenaddr</code>)</dt> 
<dd>Set the node Ethernet address for outgoing datagrams. This message is important when a node has failed to obtain an Ethernet address from its peer on the <code>ethernet</code> hook, or when user wants to override this address with another one. ASCII form of this message is &quot;<code>setenaddr</code>&quot;.</dd> 
<dt><code>NGM_PPPOE_SETMAXP</code> (<code>setmaxp</code>)</dt> 
<dd>Set the node PPP-Max-Payload value as described in RFC 4638. This message applies only to a client configuration. ASCII form of this message is &quot;<code>setmaxp</code>&quot;. <p>Data structure returned to client is:</p> <pre>struct ngpppoe_maxp {
    char     hook[NG_HOOKSIZ];
    uint16_t data;
};</pre> </dd> 
<dt><code>NGM_PPPOE_SEND_HURL</code> (<code>send_hurl</code>)</dt> 
<dd>Tell a nominated hook with an active session to send a PADM message with a HURL tag. The argument is the URL to be delivered to the client: <pre>ngctl msg fxp0:orphans send_hurl '{ hook=&quot;myHook&quot; data=&quot;http://example.net/cpe&quot; }'</pre> </dd> 
<dt><code>NGM_PPPOE_SEND_MOTM</code> (<code>send_motm</code>)</dt> 
<dd>Tell a nominated hook with an active session to send a PADM message with a MOTM tag. The argument is the message to be delivered to the client: <pre>ngctl msg fxp0:orphans send_motm '{ hook=&quot;myHook&quot; data=&quot;Welcome aboard&quot; }'</pre> </dd>
</dl>
<p>The two commands above use the same ngpppoe_init_data structure described above.</p>
<dl> 
<dt><code>NGM_PPPOE_HURL</code></dt> 
<dd>This command is sent to the node that started this session when a PADM message with a HURL tag is received, and contains a URL that the host can pass to a web browser for presentation to the user.</dd> 
<dt><code>NGM_PPPOE_MOTM</code></dt> 
<dd>This command is sent to the node that started this session when a PADM message with a MOTM tag is received, and contains a Message Of The Minute that the host can display to the user.</dd>
</dl>
<p>The two commands above use a common data structure:</p> <pre>struct ngpppoe_padm {
    char    msg[PPPOE_PADM_VALUE_SIZE];
};</pre> <h2>SHUTDOWN</h2>
<p>This node shuts down upon receipt of a <code>NGM_SHUTDOWN</code> control message, when all session have been disconnected or when the <code>ethernet</code> hook is disconnected.</p> <h2>EXAMPLES</h2>
<p>The following code uses <code>libnetgraph</code> to set up a <code>ng_pppoe</code> node and connect it to both a socket node and an Ethernet node. It can handle the case of when a <code>ng_pppoe</code> node is already attached to the Ethernet. It then starts a client session.</p> <pre>#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
#include &lt;ctype.h&gt;
#include &lt;unistd.h&gt;
#include &lt;sysexits.h&gt;
#include &lt;errno.h&gt;
#include &lt;err.h&gt;

#include &lt;sys/types.h&gt;
#include &lt;sys/socket.h&gt;
#include &lt;sys/select.h&gt;
#include &lt;net/ethernet.h&gt;

#include &lt;netgraph.h&gt;
#include &lt;netgraph/ng_ether.h&gt;
#include &lt;netgraph/ng_pppoe.h&gt;
#include &lt;netgraph/ng_socket.h&gt;
static int setup(char *ethername, char *service, char *sessname,
				int *dfd, int *cfd);

int
main()
{
	int  fd1, fd2;
	setup(&quot;xl0&quot;, NULL, &quot;fred&quot;, &amp;fd1, &amp;fd2);
	sleep (30);
}

static int
setup(char *ethername, char *service, char *sessname,
			int *dfd, int *cfd)
{
	struct ngm_connect ngc;	/* connect */
	struct ngm_mkpeer mkp;	/* mkpeer */
	/******** nodeinfo stuff **********/
	u_char          rbuf[2 * 1024];
	struct ng_mesg *const resp = (struct ng_mesg *) rbuf;
	struct hooklist *const hlist
			= (struct hooklist *) resp-&gt;data;
	struct nodeinfo *const ninfo = &amp;hlist-&gt;nodeinfo;
	int             ch, no_hooks = 0;
	struct linkinfo *link;
	struct nodeinfo *peer;
	/****message to connect PPPoE session*****/
	struct {
		struct ngpppoe_init_data idata;
		char            service[100];
	}               message;
	/********tracking our little graph ********/
	char            path[100];
	char            source_ID[NG_NODESIZ];
	char            pppoe_node_name[100];
	int             k;

	/*
	 * Create the data and control sockets
	 */
	if (NgMkSockNode(NULL, cfd, dfd) &lt; 0) {
		return (errno);
	}
	/*
	 * find the ether node of the name requested by asking it for
	 * it's inquiry information.
	 */
	if (strlen(ethername) &gt; 16)
		return (EINVAL);
	sprintf(path, &quot;%s:&quot;, ethername);
	if (NgSendMsg(*cfd, path, NGM_GENERIC_COOKIE,
		      NGM_LISTHOOKS, NULL, 0) &lt; 0) {
		return (errno);
	}
	/*
	 * the command was accepted so it exists. Await the reply (It's
	 * almost certainly already waiting).
	 */
	if (NgRecvMsg(*cfd, resp, sizeof(rbuf), NULL) &lt; 0) {
		return (errno);
	}
	/**
	 * The following is available about the node:
	 * ninfo-&gt;name		(string)
	 * ninfo-&gt;type		(string)
	 * ninfo-&gt;id		(uint32_t)
	 * ninfo-&gt;hooks		(uint32_t) (count of hooks)
	 * check it is the correct type. and get it's ID for use
	 * with mkpeer later.
	 */
	if (strncmp(ninfo-&gt;type, NG_ETHER_NODE_TYPE,
		    strlen(NG_ETHER_NODE_TYPE)) != 0) {
		return (EPROTOTYPE);
	}
	sprintf(source_ID, &quot;[%08x]:&quot;, ninfo-&gt;id);

	/*
	 * look for a hook already attached.
	 */
	for (k = 0; k &lt; ninfo-&gt;hooks; k++) {
		/**
		 * The following are available about each hook.
		 * link-&gt;ourhook	(string)
		 * link-&gt;peerhook	(string)
		 * peer-&gt;name		(string)
		 * peer-&gt;type		(string)
		 * peer-&gt;id		(uint32_t)
		 * peer-&gt;hooks		(uint32_t)
		 */
		link = &amp;hlist-&gt;link[k];
		peer = &amp;hlist-&gt;link[k].nodeinfo;

		/* Ignore debug hooks */
		if (strcmp(&quot;debug&quot;, link-&gt;ourhook) == 0)
			continue;

		/* If the orphans hook is attached, use that */
		if (strcmp(NG_ETHER_HOOK_ORPHAN,
		    link-&gt;ourhook) == 0) {
			break;
		}
		/* the other option is the 'divert' hook */
		if (strcmp(&quot;NG_ETHER_HOOK_DIVERT&quot;,
		    link-&gt;ourhook) == 0) {
			break;
		}
	}

	/*
	 * See if we found a hook there.
	 */
	if (k &lt; ninfo-&gt;hooks) {
		if (strcmp(peer-&gt;type, NG_PPPOE_NODE_TYPE) == 0) {
			/*
			 * If it's a type PPPoE, we skip making one
			 * ourself, but we continue, using
			 * the existing one.
			 */
			sprintf(pppoe_node_name, &quot;[%08x]:&quot;, peer-&gt;id);
		} else {
			/*
			 * There is already someone hogging the data,
			 * return an error. Some day we'll try
			 * daisy-chaining..
			 */
			return (EBUSY);
		}
	} else {

		/*
		 * Try make a node of type PPPoE against node &quot;ID&quot;
		 * On hook NG_ETHER_HOOK_ORPHAN.
		 */
		snprintf(mkp.type, sizeof(mkp.type),
			 &quot;%s&quot;, NG_PPPOE_NODE_TYPE);
		snprintf(mkp.ourhook, sizeof(mkp.ourhook),
			 &quot;%s&quot;, NG_ETHER_HOOK_ORPHAN);
		snprintf(mkp.peerhook, sizeof(mkp.peerhook),
			 &quot;%s&quot;, NG_PPPOE_HOOK_ETHERNET);
		/* Send message */
		if (NgSendMsg(*cfd, source_ID, NGM_GENERIC_COOKIE,
			      NGM_MKPEER, &amp;mkp, sizeof(mkp)) &lt; 0) {
			return (errno);
		}
		/*
		 * Work out a name for the new node.
		 */
		sprintf(pppoe_node_name, &quot;%s:%s&quot;,
			source_ID, NG_ETHER_HOOK_ORPHAN);
	}
	/*
	 * We now have a PPPoE node attached to the Ethernet
	 * card. The Ethernet is addressed as ethername: The PPPoE
	 * node is addressed as pppoe_node_name: attach to it.
	 * Connect socket node to specified node Use the same hook
	 * name on both ends of the link.
	 */
	snprintf(ngc.path, sizeof(ngc.path), &quot;%s&quot;, pppoe_node_name);
	snprintf(ngc.ourhook, sizeof(ngc.ourhook), &quot;%s&quot;, sessname);
	snprintf(ngc.peerhook, sizeof(ngc.peerhook), &quot;%s&quot;, sessname);

	if (NgSendMsg(*cfd, &quot;.:&quot;, NGM_GENERIC_COOKIE,
		      NGM_CONNECT, &amp;ngc, sizeof(ngc)) &lt; 0) {
		return (errno);
	}

#ifdef	NONSTANDARD
	/*
	 * In some cases we are speaking to 3Com hardware, so
	 * configure node to non-standard mode.
	 */
	if (NgSendMsg(*cfd, ngc.path, NGM_PPPOE_COOKIE,
			NGM_PPPOE_SETMODE, NG_PPPOE_NONSTANDARD,
			strlen(NG_PPPOE_NONSTANDARD) + 1) == -1) {
		return (errno);
	}
#endif

	/*
	 * Send it a message telling it to start up.
	 */
	bzero(&amp;message, sizeof(message));
	snprintf(message.idata.hook, sizeof(message.idata.hook),
				&quot;%s&quot;, sessname);
	if (service == NULL) {
		message.idata.data_len = 0;
	} else {
		snprintf(message.idata.data,
			 sizeof(message.idata.data), &quot;%s&quot;, service);
		message.idata.data_len = strlen(service);
	}
	/* Tell session/hook to start up as a client */
	if (NgSendMsg(*cfd, ngc.path,
		      NGM_PPPOE_COOKIE, NGM_PPPOE_CONNECT, &amp;message.idata,
		      sizeof(message.idata) + message.idata.data_len) &lt; 0) {
		return (errno);
	}
	return (0);
}</pre> <h2>SEE ALSO</h2>
<p>netgraph(3), netgraph(4), ng_ether(4), ng_ppp(4), ng_socket(4), ngctl(8), ppp(8)</p>
<p><cite>L. Mamakos, K. Lidl, J. Evarts, D. Carrel, D. Simone, and R. Wheeler, A Method for transmitting PPP over Ethernet (PPPoE), RFC 2516.</cite></p> <h2>HISTORY</h2>
<p>The <code>ng_pppoe</code> node type was implemented in FreeBSD 4.0.</p> <h2>AUTHORS</h2>
<p>Julian Elischer &lt;<a href="mailto:julian@FreeBSD.org">julian@FreeBSD.org</a>&gt;</p>
