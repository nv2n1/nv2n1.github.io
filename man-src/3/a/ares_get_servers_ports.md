---
title: "ares_get_servers_ports(3)"
name: "ares_get_servers_ports"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ares_get_servers_ports/"
description: "ares_get_servers, ares_get_servers_ports – Retrieve name servers from an initialized ares_channel (deprecated)"
---

<p>ares_get_servers, ares_get_servers_ports – Retrieve name servers from an initialized ares_channel (deprecated)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ares.h&gt;
int ares_get_servers(const ares_channel_t *channel,
                     struct ares_addr_node **servers)
int ares_get_servers_ports(const ares_channel_t *channel,
                           struct ares_addr_port_node **servers)</code></pre><h2>DESCRIPTION</h2>
<p>The <b><a href="/docs/linux/man/3-ares_get_servers/">ares_get_servers</a>(3)</b> function retrieves name servers configuration from the channel data identified by <i>channel</i>, as a linked list of ares_addr_node structs storing a pointer to the first node at the address specified by <i>servers</i>.</p>
<p>The <b>ares_get_servers_ports(3)</b> function also retrieves any per-server port information that may have been previously configured, returning a linked list of ares_addr_port structures.</p>
<p>Function caller may traverse the returned name server linked list, or may use it directly as suitable input for the <b><a href="/docs/linux/man/3-ares_set_servers/">ares_set_servers</a>(3)</b> / <b>ares_set_servers_ports(3)</b> functions, but shall not shrink or extend the list on its own.</p>
<p>Each node of the name server linked list is stored in memory dynamically allocated and managed by c-ares. It is the caller's responsibility to free the resulting linked list, using <b><a href="/docs/linux/man/3-ares_free_data/">ares_free_data</a>(3)</b> , once the caller does not need it any longer.</p>
<p>This function is capable of handling IPv4 and IPv6 name server addresses simultaneously, rendering <b><a href="/docs/linux/man/3-ares_save_options/">ares_save_options</a>(3)</b> with optmask <b>ARES_OPT_SERVERS</b> functionally obsolete except for IPv4-only name server usage.</p>
 <h2>RETURN VALUES</h2>
<p>This function may return any of the following values:</p>
<dl> 
<dt><b>ARES_SUCCESS</b></dt> 
<dd>The name servers configuration was successfully retrieved</dd> 
<dt><b>ARES_ENOMEM</b></dt> 
<dd>The memory was exhausted</dd> 
<dt><b>ARES_ENODATA</b></dt> 
<dd>The channel data identified by <i>channel</i> was invalid.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ares_set_servers/">ares_set_servers</a></b>(3), <b><a href="/docs/linux/man/3-ares_init_options/">ares_init_options</a></b>(3), <b><a href="/docs/linux/man/3-ares_save_options/">ares_save_options</a>(3)</b></p> <h2>AVAILABILITY</h2>
<p><b><a href="/docs/linux/man/3-ares_get_servers/">ares_get_servers</a>(3)</b> was added in c-ares 1.7.1; <b>ares_get_servers_ports(3)</b> was added in c-ares 1.11.0.</p> <h2>NOTES</h2>
<p>As of c-ares 1.24, these functions are deprecated due to their lack of ability to store the entire server configuration. Use <b>ares_get_servers_csv(3)</b>.</p>
