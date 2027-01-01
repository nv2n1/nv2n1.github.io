---
title: "ares_set_sortlist(3)"
name: "ares_set_sortlist"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ares_set_sortlist/"
description: "ares_set_sortlist – Initialize an ares_channel_t *sortlist configuration"
---

<p>ares_set_sortlist – Initialize an ares_channel_t *sortlist configuration</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ares.h&gt;
int ares_set_sortlist(ares_channel_t *channel, const char *sortstr)</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ares_set_sortlist(3)</b> function initializes an address sortlist configuration for the channel data identified by <i>channel</i>, so that addresses returned by <b><a href="/docs/linux/man/3-ares_gethostbyname/">ares_gethostbyname</a>(3)</b> are sorted according to the sortlist. The provided <i>sortstr</i> string that holds a space separated list of IP-address-netmask pairs. The netmask is optional but follows the address after a slash if present. For example, &quot;130.155.160.0/255.255.240.0 130.155.0.0&quot;.</p>
<p>This function replaces any potentially previously configured address sortlist with the ones given in the configuration string.</p>
 <h2>RETURN VALUES</h2>
<p><b>ares_set_sortlist(3)</b> may return any of the following values:</p>
<dl> 
<dt><b>ARES_SUCCESS</b></dt> 
<dd>The sortlist configuration was successfully initialized.</dd> 
<dt><b>ARES_ENOMEM</b></dt> 
<dd>The process's available memory was exhausted.</dd> 
<dt><b>ARES_ENODATA</b></dt> 
<dd>The channel data identified by <i>channel</i> was invalid.</dd> 
<dt><b>ARES_ENOTINITIALIZED</b></dt> 
<dd>c-ares library initialization not yet performed.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ares_init_options/">ares_init_options</a></b>(3), <b><a href="/docs/linux/man/3-ares_dup/">ares_dup</a></b>(3)</p> <h2>AVAILABILITY</h2>
<p>ares_set_sortlist(3) was added in c-ares 1.11.0</p>
