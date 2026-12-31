---

title: "ares_free_data(3)"
name: "ares_free_data"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ares_free_data/"
description: "ares_free_data – Free data allocated by several c-ares functions"
---

<p>ares_free_data – Free data allocated by several c-ares functions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ares.h&gt;
void ares_free_data(void *dataptr)</code></pre><h2>DESCRIPTION</h2>
<p>The <b><a href="/docs/linux/man/3-ares_free_data/">ares_free_data</a>(3)</b> function frees one or more data structures allocated and returned by several c-ares functions. Specifically the data returned by the following list of functions must be deallocated using this function.</p>
<dl> 
<dt><b><a href="/docs/linux/man/3-ares_get_servers/">ares_get_servers</a>(3)</b></dt> 
<dd>When used to free the data returned by <i><a href="/docs/linux/man/3-ares_get_servers/">ares_get_servers</a>(3)</i> this will free the whole linked list of ares_addr_node structures returned by <i><a href="/docs/linux/man/3-ares_get_servers/">ares_get_servers</a>(3)</i>.</dd> 
<dt><b><a href="/docs/linux/man/3-ares_parse_srv_reply/">ares_parse_srv_reply</a>(3)</b></dt> 
<dd>When used to free the data returned by <i><a href="/docs/linux/man/3-ares_parse_srv_reply/">ares_parse_srv_reply</a>(3)</i> this will free the whole linked list of ares_srv_reply structures returned by <i><a href="/docs/linux/man/3-ares_parse_srv_reply/">ares_parse_srv_reply</a>(3)</i>, along with any additional storage associated with those structures.</dd> 
<dt><b><a href="/docs/linux/man/3-ares_parse_mx_reply/">ares_parse_mx_reply</a>(3)</b></dt> 
<dd>When used to free the data returned by <i><a href="/docs/linux/man/3-ares_parse_mx_reply/">ares_parse_mx_reply</a>(3)</i> this will free the whole linked list of ares_mx_reply structures returned by <i><a href="/docs/linux/man/3-ares_parse_mx_reply/">ares_parse_mx_reply</a>(3)</i>, along with any additional storage associated with those structures.</dd> 
<dt><b><a href="/docs/linux/man/3-ares_parse_txt_reply/">ares_parse_txt_reply</a>(3)</b></dt> 
<dd>When used to free the data returned by <i><a href="/docs/linux/man/3-ares_parse_txt_reply/">ares_parse_txt_reply</a>(3)</i> this will free the whole linked list of ares_txt_reply structures returned by <i><a href="/docs/linux/man/3-ares_parse_txt_reply/">ares_parse_txt_reply</a>(3)</i>, along with any additional storage associated with those structures.</dd> 
<dt><b><a href="/docs/linux/man/3-ares_parse_soa_reply/">ares_parse_soa_reply</a>(3)</b></dt> 
<dd>When used to free the data returned by <i><a href="/docs/linux/man/3-ares_parse_soa_reply/">ares_parse_soa_reply</a>(3)</i> this will free the ares_soa_reply structure, along with any additional storage associated with those structure. <b>ares_parse_uri_reply(3)</b> When used to free the data returned by <i>ares_parse_uri_reply(3)</i> this will free list of ares_uri_reply structures, along with any additional storage associated with those structure.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>The <i><a href="/docs/linux/man/3-ares_free_data/">ares_free_data</a>(3)</i> function does not return a value.</p> <h2>AVAILABILITY</h2>
<p>This function was first introduced in c-ares version 1.7.0.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ares_get_servers/">ares_get_servers</a></b>(3), <b><a href="/docs/linux/man/3-ares_parse_srv_reply/">ares_parse_srv_reply</a></b>(3), <b><a href="/docs/linux/man/3-ares_parse_mx_reply/">ares_parse_mx_reply</a></b>(3), <b><a href="/docs/linux/man/3-ares_parse_txt_reply/">ares_parse_txt_reply</a></b>(3), <b><a href="/docs/linux/man/3-ares_parse_soa_reply/">ares_parse_soa_reply</a></b>(3)</p>
