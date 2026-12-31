---

title: "ieee1284_open(3)"
name: "ieee1284_open"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ieee1284_open/"
description: "ieee1284_open – open a port"
---

<p>ieee1284_open – open a port</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ieee1284.h&gt;
int ieee1284_open(struct parport *port, int flags, int *capabilities);</code></pre><h2>DESCRIPTION</h2>
<p>In order to begin using a port it must be opened. Any initial set-up of the port is done at this stage. When an open port is no longer needed it should be closed with <b><a href="/docs/linux/man/3-ieee1284_close/">ieee1284_close</a></b>(3).</p>
<p>The possible <i>flags</i> are:</p>
<p><b>F1284_EXCL</b></p>
<p>This device cannot share the port with any other device. If this is the case it must be declared at this stage, so that other drivers trying to access the port know not to bother; otherwise they will wait until this driver releases the port, i.e. never.</p><p>The iopl/dev-port access methods don't support this yet, but the ppdev ones do.</p> <p>If <i>capabilities</i> is not <b>NULL</b> it must point to storage for an <b>int</b>, which will be treated as a set of flags, one per bit, which the library sets or clears as appropriate. If a capability is present it will be used when asked for. They are:</p>
<p><b>CAP1284_RAW</b></p>
<p>Pin-level access is available. If this capability is present then the following functions are effective: <b>ieee1284_write_data</b>, <b>ieee1284_read_status</b>, <b>ieee1284_wait_status</b>, <b>ieee1284_write_control</b>, <b>ieee1284_read_control</b>, <b>ieee1284_frob_control</b>.</p>
<p><b>CAP1284_NIBBLE</b></p>
<p>There is an implementation of nibble mode for this port.</p>
<p><b>CAP1284_BYTE</b></p>
<p>There is an implementation of byte mode for this port.</p>
<p><b>CAP1284_COMPAT</b></p>
<p>There is an implementation of compatibility mode for this port.</p>
<p><b>CAP1284_ECP</b></p>
<p>There is a hardware implementation of ECP mode for this port.</p>
<p><b>CAP1284_ECPRLE</b></p>
<p>There is an RLE-aware implementation of ECP mode for this port (the <b>F1284_RLE</b> flag is recognised by the ECP transfer functions).</p>
<p><b>CAP1284_ECPSWE</b></p>
<p>There is a software implementation of ECP mode for this port.</p>
<p><b>CAP1284_BECP</b></p>
<p>There is an implementation of bounded ECP mode for this port.</p>
<p><b>CAP1284_EPP</b></p>
<p>There is a hardware implementation of EPP mode for this port.</p>
<p><b>CAP1284_EPPSWE</b></p>
<p>There is a software implementation of EPP mode for this port.</p>
<p><b>CAP1284_IRQ</b></p>
<p>An interrupt line is configured for this port and interrupt notifications can be received using <b><a href="/docs/linux/man/3-ieee1284_get_irq_fd/">ieee1284_get_irq_fd</a></b>(3).</p>
<p><b>CAP1284_DMA</b></p>
<p>A DMA channel is configured for this port.</p> <h2>RETURN VALUE</h2>
<p><b>E1284_OK</b></p>
<p>The port is now opened.</p>
<p><b>E1284_INIT</b></p>
<p>There was a problem during port initialization. This could be because another driver has opened the port exclusively, or some other reason.</p>
<p><b>E1284_NOMEM</b></p>
<p>There is not enough memory.</p>
<p><b>E1284_NOTAVAIL</b></p>
<p>One or more of the supplied flags is not supported by this type of port.</p>
<p><b>E1284_INVALIDPORT</b></p>
<p>The <i>port</i> parameter is invalid (for instance, the <i>port</i> may already be open).</p>
<p><b>E1284_SYS</b></p>
<p>There was a problem at the operating system level. The global variable <i>errno</i> has been set appropriately.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ieee1284_close/">ieee1284_close</a></b>(3)</p> <h2>AUTHOR</h2>
<p><b>Tim Waugh</b> &lt;twaugh@redhat.com&gt;</p>

<dl> 
 
<dd>Author.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2003 Tim Waugh</p>
