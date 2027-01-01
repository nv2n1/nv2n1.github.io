---
title: "ares_send_dnsrec(3)"
name: "ares_send_dnsrec"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ares_send_dnsrec/"
description: "ares_send – Initiate a DNS query"
---

<p>ares_send – Initiate a DNS query</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ares.h&gt;
typedef void (*ares_callback_dnsrec)(void *arg, ares_status_t status,
                                     size_t timeouts,
                                     const ares_dns_record_t *dnsrec);
ares_status_t ares_send_dnsrec(ares_channel_t *channel,
                               const ares_dns_record_t *dnsrec,
                               ares_callback_dnsrec callback,
                               void *arg, unsigned short *qid);
typedef void (*ares_callback)(void *arg, int status,
                              int timeouts, unsigned char *abuf,
                              int alen);
void ares_send(ares_channel_t *channel, const unsigned char *qbuf,
               int qlen, ares_callback callback, void *arg);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>ares_send_dnsrec(3)</i> function initiates a DNS query formatted using the <i>ares_dns_record_t *</i> data structure created via <i>ares_dns_record_create(3)</i> in the <i>dnsrec</i> parameter. The supplied callback in the <i>callback</i> parameter also returns the response using a <i>ares_dns_record_t *</i> data structure.</p>
<p>The <i><a href="/docs/linux/man/3-ares_send/">ares_send</a>(3)</i> function similarly initiates a DNS query, but instead uses raw binary buffers with fully formatted DNS messages passed in the request via the <i>qbuf</i> and <i>qlen</i> parameters. The supplied callback in the <i>callback</i> parameter also returns the raw binary DNS response in the <i>abuf</i> and <i>alen</i> parameters. This method should be considered deprecated in favor of <i>ares_send_dnsrec(3)</i>.</p>
<p>Both functions take an initialized ares channel identified by <i>channel</i>.</p>
<p>The <i>ares_send_dnsrec(3)</i> also can be supplied an optional output parameter of <i>qid</i> to populate the query id as it was placed on the wire.</p>
<p>The <i>ares_send_dnsrec(3)</i> function returns an <i>ares_status_t</i> response code. This may be useful to know that the query was enqueued properly. The response code does not reflect the result of the query, just the result of the enqueuing of the query.</p>
<p>Completion or failure of the query may happen immediately (even before the function returning), or may happen later as network events are processed.</p>
<p>When the associated callback is called, it is called with a channel lock so care must be taken to ensure any processing is minimal to prevent DNS channel stalls.</p>
<p>The callback may be triggered from a different thread than the one which called <i>ares_send_dnsrec(3)</i> or <i><a href="/docs/linux/man/3-ares_send/">ares_send</a>(3)</i>.</p>
<p>For integrators running their own event loops and not using <b>ARES_OPT_EVENT_THREAD</b>, care needs to be taken to ensure any file descriptor lists are updated immediately within the eventloop when notified.</p>
<p>The callback argument <i>arg</i> is copied from the <i>ares_send_dnsrec(3)</i> or <i><a href="/docs/linux/man/3-ares_send/">ares_send</a>(3)</i> <i>arg</i> parameter.</p>
<p>The callback argument <i>status</i> indicates whether the query succeeded and, if not, how it failed. It may have any of the following values:</p>
<dl> 
<dt><b>ARES_SUCCESS</b></dt> 
<dd>The query completed.</dd> 
<dt><b>ARES_EBADQUERY</b></dt> 
<dd>The query buffer was poorly formed (was not long enough for a DNS header or was too long for TCP transmission).</dd> 
<dt><b>ARES_ETIMEOUT</b></dt> 
<dd>No name servers responded within the timeout period.</dd> 
<dt><b>ARES_ECONNREFUSED</b></dt> 
<dd>No name servers could be contacted.</dd> 
<dt><b>ARES_ENOMEM</b></dt> 
<dd>Memory was exhausted.</dd> 
<dt><b>ARES_ECANCELLED</b></dt> 
<dd>The query was cancelled.</dd> 
<dt><b>ARES_EDESTRUCTION</b></dt> 
<dd>The name service channel <i>channel</i> is being destroyed; the query will not be completed.</dd> 
<dt><b>ARES_ENOSERVER</b></dt> 
<dd>The query will not be completed because no DNS servers were configured on the channel.</dd> 
<dt><b>ARES_EBADQUERY</b></dt> 
<dd>Misformatted DNS query.</dd>
</dl>
<p>The callback argument <i>timeouts</i> reports how many times a query timed out during the execution of the given request.</p>
<p>If the query completed, the callback argument <i>dnsrec</i> for <i>ares_send_dnsrec(3)</i> or <i>abuf</i> and <i>alen</i> for <i><a href="/docs/linux/man/3-ares_send/">ares_send</a>(3)</i> will be non-NULL.</p>
<p>The <i>abuf</i> buffer is owned by the c-ares library and is only valid for the duration of the callback. The callback <b>must not</b> modify or free it, and must not retain a reference to it after returning; treat it as read-only. The parameter is intentionally not declared <b>const</b> solely to preserve API/ABI compatibility with existing applications.</p>
<p>Unless the flag <b>ARES_FLAG_NOCHECKRESP</b> was set at channel initialization time, <i>ares_send_dnsrec(3)</i> and <i><a href="/docs/linux/man/3-ares_send/">ares_send</a>(3)</i> will normally ignore responses whose questions do not match the supplied questions, as well as responses with reply codes of <b>SERVFAIL</b>, <b>NOTIMP</b>, and <b>REFUSED</b>. Unlike other query functions in the ares library, however, <i>ares_send_dnsrec(3)</i> and <i><a href="/docs/linux/man/3-ares_send/">ares_send</a>(3)</i> do not inspect the header of the reply packet to determine the error status, so a callback status of <b>ARES_SUCCESS</b> does not reflect as much about the response as for other query functions.</p>
 <h2>AVAILABILITY</h2>
<p><b>ares_send_dnsrec(3)</b> was introduced in c-ares 1.28.0.</p>
 <h2>SEE ALSO</h2>
<p><b>ares_dns_record_create</b>(3), <b><a href="/docs/linux/man/3-ares_process/">ares_process</a></b>(3), <b><a href="/docs/linux/man/3-ares_search/">ares_search</a></b>(3), <b>ares_dns_record</b>(3)</p>
