---
title: "ares_set_server_state_callback(3)"
name: "ares_set_server_state_callback"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ares_set_server_state_callback/"
description: "ares_set_server_state_callback – Function for setting a server state callback"
---

<p>ares_set_server_state_callback – Function for setting a server state callback</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ares.h&gt;
typedef void (*ares_server_state_callback)(const char *server_string,
                                           ares_bool_t success,
                                           int flags,
                                           void *data);
void ares_set_server_state_callback(ares_channel_t *channel,
                                    ares_server_state_callback callback,
                                    void *user_data);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ares_set_server_state_callback(3)</b> function sets a callback function <i>callback</i> in the given ares channel handle <i>channel</i> that is invoked whenever a query on the channel completes. This includes both successful and unsuccessful queries (including hard errors and timeouts). The callback function is invoked with a number of parameters describing the query, as follows.</p>
<p>The <i>server_string</i> parameter indicates the DNS server that was used for the query, given as a string with the same format returned by <b>ares_get_servers_csv(3)</b>.</p>
<p>The <i>success</i> parameter indicates whether the query succeeded or not. It is set to <b>ARES_TRUE</b> on success and <b>ARES_FALSE</b> on failure.</p>
<p>The <i>flags</i> parameter is a bitmask of flags describing various aspects of the query (for example whether the query used UDP or TCP). These are described below.</p>
<p>The <i>data</i> parameter is a reference to the custom user data <i>user_data</i> that was passed to <b>ares_set_server_state_callback(3)</b> when setting the server state callback.</p>
<p>The server state callback can be used by applications to monitor the state of the DNS servers used by an ares channel. For example, it can be used to track metrics about the numbers and types of queries sent to each server or to detect when a server is uncontactable or unhealthy.</p>
 <h2>FLAGS</h2>
<dl> 
<dt><b>ARES_SERV_STATE_UDP</b></dt> 
<dd>Indicates that the query was tried over UDP.</dd> 
<dt><b>ARES_SERV_STATE_TCP</b></dt> 
<dd>Indicates that the query was tried over TCP.  </dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function was first introduced in c-ares version 1.29.0.</p>
 <h2>SEE ALSO</h2>
<p><b>ares_get_servers_csv</b>(3)</p>
