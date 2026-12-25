---

title: "ibv_ack_cq_events(3)"
name: "ibv_ack_cq_events"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibv_ack_cq_events/"
description: "ibv_get_cq_event, ibv_ack_cq_events – get and acknowledge completion queue (CQ) events"
---

<p>ibv_get_cq_event, ibv_ack_cq_events – get and acknowledge completion queue (CQ) events</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;infiniband/verbs.h&gt;
int ibv_get_cq_event(struct ibv_comp_channel *channel,
                     struct ibv_cq **cq, void **cq_context);
void ibv_ack_cq_events(struct ibv_cq *cq, unsigned int nevents);</code></pre><h2>DESCRIPTION</h2>
<p><b>ibv_get_cq_event()</b> waits for the next completion event in the completion event channel <i>channel.</i> Fills the arguments <i>cq</i> with the CQ that got the event and <i>cq_context</i> with the CQ's context.</p>
<p><b>ibv_ack_cq_events()</b> acknowledges <i>nevents</i> events on the CQ <i>cq.</i></p>
 <h2>RETURN VALUE</h2>
<p><b>ibv_get_cq_event()</b> returns 0 on success, and -1 on error.</p>
<p><b>ibv_ack_cq_events()</b> returns no value.</p> <h2>NOTES</h2>
<p>All completion events that <b>ibv_get_cq_event()</b> returns must be acknowledged using <b>ibv_ack_cq_events().</b> To avoid races, destroying a CQ will wait for all completion events to be acknowledged; this guarantees a one-to-one correspondence between acks and successful gets.</p>
<p>Calling <b>ibv_ack_cq_events()</b> may be relatively expensive in the datapath, since it must take a mutex. Therefore it may be better to amortize this cost by keeping a count of the number of events needing acknowledgement and acking several completion events in one call to <b>ibv_ack_cq_events().</b></p> <h2>EXAMPLES</h2>
<p>The following code example demonstrates one possible way to work with completion events. It performs the following steps:</p>
<p>Stage I: Preparation <br/> 1. Creates a CQ <br/> 2. Requests for notification upon a new (first) completion event</p>
<p>Stage II: Completion Handling Routine <br/> 3. Wait for the completion event and ack it <br/> 4. Request for notification upon the next completion event <br/> 5. Empty the CQ</p>
<p>Note that an extra event may be triggered without having a corresponding completion entry in the CQ. This occurs if a completion entry is added to the CQ between Step 4 and Step 5, and the CQ is then emptied (polled) in Step 5.</p>

<pre>cq = ibv_create_cq(ctx, 1, ev_ctx, channel, 0);
if (!cq) {
        fprintf(stderr, &quot;Failed to create CQ\n&quot;);
        return 1;
}</pre>
<pre>/* Request notification before any completion can be created */
if (ibv_req_notify_cq(cq, 0)) {
        fprintf(stderr, &quot;Couldn't request CQ notification\n&quot;);
        return 1;
}</pre>
<pre>.
.
.</pre>
<pre>/* Wait for the completion event */
if (ibv_get_cq_event(channel, &amp;ev_cq, &amp;ev_ctx)) {
        fprintf(stderr, &quot;Failed to get cq_event\n&quot;);
        return 1;
}
/* Ack the event */
ibv_ack_cq_events(ev_cq, 1);</pre>
<pre>/* Request notification upon the next completion event */
if (ibv_req_notify_cq(ev_cq, 0)) {
        fprintf(stderr, &quot;Couldn't request CQ notification\n&quot;);
        return 1;
}</pre>
<pre>/* Empty the CQ: poll all of the completions from the CQ (if any exist) */
do {
        ne = ibv_poll_cq(cq, 1, &amp;wc);
        if (ne &lt; 0) {
                fprintf(stderr, &quot;Failed to poll completions from the CQ\n&quot;);
                return 1;
        }
        /* there may be an extra event with no completion in the CQ */
        if (ne == 0)
                continue;</pre>
<pre>        if (wc.status != IBV_WC_SUCCESS) {
                fprintf(stderr, &quot;Completion with status 0x%x was found\n&quot;, wc.status);
                return 1;
        }
} while (ne);</pre>
<p>The following code example demonstrates one possible way to work with completion events in non-blocking mode. It performs the following steps:</p>
<p>1. Set the completion event channel to be non-blocked <br/> 2. Poll the channel until there it has a completion event <br/> 3. Get the completion event and ack it</p>

<pre>/* change the blocking mode of the completion channel */
flags = fcntl(channel-&gt;fd, F_GETFL);
rc = fcntl(channel-&gt;fd, F_SETFL, flags | O_NONBLOCK);
if (rc &lt; 0) {
	fprintf(stderr, &quot;Failed to change file descriptor of completion event channel\n&quot;);
	return 1;
}
/*
 * poll the channel until it has an event and sleep ms_timeout
 * milliseconds between any iteration
 */
my_pollfd.fd      = channel-&gt;fd;
my_pollfd.events  = POLLIN;
my_pollfd.revents = 0;
do {
	rc = poll(&amp;my_pollfd, 1, ms_timeout);
} while (rc == 0);
if (rc &lt; 0) {
	fprintf(stderr, &quot;poll failed\n&quot;);
	return 1;
}
ev_cq = cq;
/* Wait for the completion event */
if (ibv_get_cq_event(channel, &amp;ev_cq, &amp;ev_ctx)) {
        fprintf(stderr, &quot;Failed to get cq_event\n&quot;);
        return 1;
}
/* Ack the event */
ibv_ack_cq_events(ev_cq, 1);
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ibv_create_comp_channel/">ibv_create_comp_channel</a></b>(3), <b><a href="/docs/linux/man/3-ibv_create_cq/">ibv_create_cq</a></b>(3), <b><a href="/docs/linux/man/3-ibv_req_notify_cq/">ibv_req_notify_cq</a></b>(3), <b><a href="/docs/linux/man/3-ibv_poll_cq/">ibv_poll_cq</a></b>(3)</p>
 <h2>AUTHORS</h2>
<dl> 
<dt>Dotan Barak</dt> 
<dd>&lt;<i>dotanba@gmail.com</i>&gt;</dd>
</dl>
