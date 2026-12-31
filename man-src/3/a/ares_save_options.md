---

title: "ares_save_options(3)"
name: "ares_save_options"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ares_save_options/"
description: "ares_save_options – Save configuration values obtained from initialized ares_channel"
---

<p>ares_save_options – Save configuration values obtained from initialized ares_channel</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ares.h&gt;
int ares_save_options(const ares_channel_t *channel,
                      struct ares_options *options, int *optmask)</code></pre><h2>DESCRIPTION</h2>
<p>The <b><a href="/docs/linux/man/3-ares_save_options/">ares_save_options</a>(3)</b> function saves the channel data identified by <i>channel</i>, into the options struct identified by <i>options</i>, and saves the mask of options which are set to the integer pointer (passed by reference) identified by <i>optmask</i>.</p>
<p>The resultant options and optmask are then able to be passed directly to ares_init_options. When the options are no longer needed, ares_destroy_options should be called to free any associated memory.</p> <h2>RETURN VALUES</h2>
<p><b><a href="/docs/linux/man/3-ares_save_options/">ares_save_options</a>(3)</b> can return any of the following values:</p>
<dl> 
<dt><b>ARES_SUCCESS</b></dt> 
<dd>The channel data was successfully stored</dd> 
<dt><b>ARES_ENOMEM</b></dt> 
<dd>The memory was exhausted</dd> 
<dt><b>ARES_ENODATA</b></dt> 
<dd>The channel data identified by <i>channel</i> were invalid.</dd>
</dl> <h2>NOTE</h2>
<p>Since c-ares 1.6.0 the ares_options struct has been &quot;locked&quot; meaning that it won't be extended to cover new functions. This function will remain functioning, but it can only return config data that can be represented in this config struct, which may no longer be the complete set of config options. <b><a href="/docs/linux/man/3-ares_dup/">ares_dup</a>(3)</b> will not have that restriction.</p>
<p>The ares_options struct can not handle potential IPv6 name servers the ares channel might be configured to use. The <b><a href="/docs/linux/man/3-ares_save_options/">ares_save_options</a>(3)</b> function will only return IPv4 servers, if any. In order to retrieve all name servers an ares channel might be using, the <b><a href="/docs/linux/man/3-ares_get_servers/">ares_get_servers</a>(3)</b> function must be used instead.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ares_destroy_options/">ares_destroy_options</a></b>(3), <b><a href="/docs/linux/man/3-ares_init_options/">ares_init_options</a></b>(3), <b><a href="/docs/linux/man/3-ares_get_servers/">ares_get_servers</a></b>(3), <b><a href="/docs/linux/man/3-ares_dup/">ares_dup</a></b>(3)</p> <h2>AVAILABILITY</h2>
<p><a href="/docs/linux/man/3-ares_save_options/">ares_save_options</a>(3) was added in c-ares 1.4.0</p>
