---
title: "ares_set_servers_ports(3)"
name: "ares_set_servers_ports"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ares_set_servers_ports/"
description: "ares_set_servers, ares_set_servers_ports – Initialize name server configuration for an ares channel. (deprecated)"
---

<p>ares_set_servers, ares_set_servers_ports – Initialize name server configuration for an ares channel. (deprecated)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ares.h&gt;
int ares_set_servers(ares_channel_t *channel,
                     const struct ares_addr_node *servers)
int ares_set_servers_ports(ares_channel_t *channel,
                           const struct ares_addr_port_node *servers)</code></pre><h2>DESCRIPTION</h2>
<p>The <b><a href="/docs/linux/man/3-ares_set_servers/">ares_set_servers</a>(3)</b> function initializes name servers configuration for the channel data identified by <i>channel</i>, from a <i>servers</i> pointer to a linked list of ares_addr_node structs holding name servers address data.</p>
<p>The name server linked list pointer argument may be the result of a previous call to <b><a href="/docs/linux/man/3-ares_get_servers/">ares_get_servers</a>(3)</b> or a linked list of <b>ares_addr_node</b> structs set up by other means.</p>
<p>The <b>ares_set_servers_ports(3)</b> function also allows the specification of UDP and TCP ports to be used for communication on a per-server basis. The provided linked list argument may be the result of a previous call to <b>ares_get_servers_ports(3)</b> or a linked list of <b>ares_addr_port_node</b> structs set up by other means.</p>
<p>This function replaces any potentially previously configured name servers with the ones given in the linked list. So, in order to configure a channel with more than one name server all the desired ones must be specified in a single list. Though not recommended, passing NULL will clear all configured servers and make an inoperable channel, this may be advantageous for test simulation but unlikely to be useful in production.</p>
<p>The function does not take ownership of the linked list argument. The caller is responsible for freeing the linked list when no longer needed.</p>
<p>This function is capable of handling IPv4 and IPv6 name server addresses simultaneously, rendering <b><a href="/docs/linux/man/3-ares_init_options/">ares_init_options</a>(3)</b> with optmask <b>ARES_OPT_SERVERS</b> functionally obsolete except for IPv4-only name server usage.</p>
<p>As of v1.22.0 this function can be called on an active channel with running queries, previously it would return ARES_ENOTIMP.</p>
 <h2>RETURN VALUES</h2>
<p><b><a href="/docs/linux/man/3-ares_set_servers/">ares_set_servers</a>(3)</b> may return any of the following values:</p>
<dl> 
<dt><b>ARES_SUCCESS</b></dt> 
<dd>The name servers configuration was successfully initialized.</dd> 
<dt><b>ARES_ENOMEM</b></dt> 
<dd>The process's available memory was exhausted.</dd> 
<dt><b>ARES_ENODATA</b></dt> 
<dd>The channel data identified by <i>channel</i> was invalid.</dd> 
<dt><b>ARES_ENOTINITIALIZED</b></dt> 
<dd>c-ares library initialization not yet performed.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>ares_set_servers_csv</b>(3), <b><a href="/docs/linux/man/3-ares_get_servers/">ares_get_servers</a></b>(3), <b><a href="/docs/linux/man/3-ares_init_options/">ares_init_options</a></b>(3), <b><a href="/docs/linux/man/3-ares_dup/">ares_dup</a></b>(3)</p>
 <h2>NOTES</h2>
<p>Deprecated functions as of c-ares 1.24.0 due to inability to set all available server options. Use <b>ares_set_servers_csv(3)</b>.</p>
 <h2>AVAILABILITY</h2>
<p><b><a href="/docs/linux/man/3-ares_set_servers/">ares_set_servers</a>(3)</b> was added in c-ares 1.7.1; <b>ares_set_servers_ports(3)</b> was added in c-ares 1.11.0.</p>
