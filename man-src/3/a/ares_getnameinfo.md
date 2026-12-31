---

title: "ares_getnameinfo(3)"
name: "ares_getnameinfo"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ares_getnameinfo/"
description: "ares_getnameinfo – Address-to-nodename translation in protocol-independent manner"
---

<p>ares_getnameinfo – Address-to-nodename translation in protocol-independent manner</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ares.h&gt;
typedef void (*ares_nameinfo_callback)(void *arg, int status,
                                       int timeouts, char *node,
                                       char *service)
void ares_getnameinfo(ares_channel_t *channel, const struct sockaddr *sa,
                      ares_socklen_t salen, int flags,
                      ares_nameinfo_callback callback, void *arg)</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ares_getnameinfo</b> function is defined for protocol-independent address translation. The function is a combination of <i><a href="/docs/linux/man/3-ares_gethostbyaddr/">ares_gethostbyaddr</a>(3)</i> and <i><a href="/docs/linux/man/3-getservbyport/">getservbyport</a>(3)</i>. The function will translate the address either by executing a host query on the name service channel identified by <i>channel</i> or it will attempt to resolve it locally if possible. The parameters <i>sa</i> and <i>len</i> give the address as a sockaddr structure, and <i>flags</i> gives the options that the function will use. Valid flags are listed below:</p>
<dl> 
<dt><b>ARES_NI_NOFQDN</b></dt> 
<dd>Only the nodename portion of the FQDN is returned for local hosts.</dd> 
<dt><b>ARES_NI_NUMERICHOST</b></dt> 
<dd>The numeric form of the hostname is returned rather than the name.</dd> 
<dt><b>ARES_NI_NAMEREQD</b></dt> 
<dd>An error is returned if the hostname cannot be found in the DNS.</dd> 
<dt><b>ARES_NI_NUMERICSERV</b></dt> 
<dd>The numeric form of the service is returned rather than the name.</dd> 
<dt><b>ARES_NI_TCP</b></dt> 
<dd>The service name is to be looked up for the TCP protocol.</dd> 
<dt><b>ARES_NI_UDP</b></dt> 
<dd>The service name is to be looked up for the UDP protocol.</dd> 
<dt><b>ARES_NI_SCTP</b></dt> 
<dd>The service name is to be looked up for the SCTP protocol.</dd> 
<dt><b>ARES_NI_DCCP</b></dt> 
<dd>The service name is to be looked up for the DCCP protocol.</dd> 
<dt><b>ARES_NI_NUMERICSCOPE</b></dt> 
<dd>The numeric form of the scope ID is returned rather than the name.</dd> 
<dt><b>ARES_NI_LOOKUPHOST</b></dt> 
<dd>A hostname lookup is being requested.</dd> 
<dt><b>ARES_NI_LOOKUPSERVICE</b></dt> 
<dd>A service name lookup is being requested.</dd>
</dl>
<p>When the query is complete or has failed, the ares library will invoke <i>callback</i>. Completion or failure of the query may happen immediately, or may happen during a later call to <i><a href="/docs/linux/man/3-ares_process/">ares_process</a>(3)</i>, <i><a href="/docs/linux/man/3-ares_destroy/">ares_destroy</a>(3)</i> or <i><a href="/docs/linux/man/3-ares_cancel/">ares_cancel</a>(3)</i>.</p>
<p>When the associated callback is called, it is called with a channel lock so care must be taken to ensure any processing is minimal to prevent DNS channel stalls.</p>
<p>The callback may be triggered from a different thread than the one which called <i><a href="/docs/linux/man/3-ares_getnameinfo/">ares_getnameinfo</a>(3)</i>.</p>
<p>For integrators running their own event loops and not using <b>ARES_OPT_EVENT_THREAD</b>, care needs to be taken to ensure any file descriptor lists are updated immediately within the eventloop when notified.</p>
<p>The callback argument <i>arg</i> is copied from the <b>ares_getnameinfo</b> argument <i>arg</i>. The callback argument <i>status</i> indicates whether the query succeeded and, if not, how it failed. It may have any of the following values:</p>
<dl> 
<dt><b>ARES_SUCCESS</b></dt> 
<dd>The host lookup completed successfully.</dd> 
<dt><b>ARES_ENOTIMP</b></dt> 
<dd>The ares library does not know how to look up addresses of type <i>family</i>.</dd> 
<dt><b>ARES_ENOTFOUND</b></dt> 
<dd>The address <i>addr</i> was not found.</dd> 
<dt><b>ARES_ENOMEM</b></dt> 
<dd>Memory was exhausted.</dd> 
<dt><b>ARES_ECANCELLED</b></dt> 
<dd>The query was cancelled.</dd> 
<dt><b>ARES_EDESTRUCTION</b></dt> 
<dd>The name service channel <i>channel</i> is being destroyed; the query will not be completed.</dd> 
<dt><b>ARES_EBADFLAGS</b></dt> 
<dd>The <i>flags</i> parameter contains an illegal value.</dd>
</dl>
<p>The callback argument <i>timeouts</i> reports how many times a query timed out during the execution of the given request.</p>
<p>On successful completion of the query, the callback argument <i>node</i> contains a string representing the hostname (assuming <b>ARES_NI_LOOKUPHOST</b> was specified). Additionally, <i>service</i> contains a string representing the service name (assuming <b>ARES_NI_LOOKUPSERVICE</b> was specified). If the query did not complete successfully, or one of the values was not requested, <i>node</i> or <i>service</i> will be <b>NULL</b>.</p>
<p>The <i>node</i> and <i>service</i> strings are owned by the c-ares library and are only valid for the duration of the callback. The callback <b>must not</b> modify or free them, and must not retain references to them after returning; treat them as read-only. The parameters are intentionally not declared <b>const</b> solely to preserve API/ABI compatibility with existing applications.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ares_process/">ares_process</a></b>(3),</p>
