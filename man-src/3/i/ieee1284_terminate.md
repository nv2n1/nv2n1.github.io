---

title: "ieee1284_terminate(3)"
name: "ieee1284_terminate"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ieee1284_terminate/"
description: "ieee1284_negotiate, ieee1284_terminate – IEEE 1284 negotiation"
---

<p>ieee1284_negotiate, ieee1284_terminate – IEEE 1284 negotiation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ieee1284.h&gt;
int ieee1284_negotiate(struct parport *port, int mode);
void ieee1284_terminate(struct parport *port);</code></pre><h2>DESCRIPTION</h2>
<p>These functions are for negotiating to and terminating from IEEE 1284 data transfer modes. The default mode is called compatibility mode, or in other words normal printer protocol. It is a host-to-peripheral mode only. There are special modes that allow peripheral-to-host transfer as well, which may be negotiated to using <b>ieee1284_negotiate</b>. IEEE 1284 negotiation is a process by which the host requests a transfer mode and the peripheral accepts or rejects it. An IEEE 1284-compliant device will require a successful negotiation to a particular mode before it is used for data transfer (but simpler devices may not if they only speak one transfer mode).</p>
<p>To terminate the special mode and go back to compatilibity mode use <b>ieee1284_terminate</b>.</p>
<p>These functions act on the parallel port associated with <i>port</i>, which must be claimed.</p>
<p>With a device strictly complying to IEEE 1284 you will need to call <b>ieee1284_terminate</b> in between any two calls to <b>ieee1284_negotiate</b> for modes other than <b>M1284_COMPAT</b>.</p> <h2>AVAILABLE MODES</h2> <h3>Uni-directional modes</h3>
<p>•<b>M1284_COMPAT</b>: Compatibility mode. Normal printer protocol. This is not a negotiated mode, but is the default mode in absence of negotiation. <b>ieee1284_negotiate(port, M1284_COMPAT)</b> is equivalent to <b>ieee1284_terminate(port)</b>. This host-to-peripheral mode is used for sending data to printers, and is historically the mode that has been used for that before IEEE 1284.</p>
<p>•<b>M1284_NIBBLE</b>: Nibble mode. This peripheral-to-host mode uses the status lines to read data from the peripheral four bits at a time.</p>
<p>•<b>M1284_BYTE</b>: Byte mode. This peripheral-to-host mode uses the data lines in reverse mode to read data from the peripheral a byte at a time.</p> <h3>Bi-directional modes</h3>
<p>•<b>M1284_ECP</b>: ECP mode. On entry to ECP mode it is a host-to-peripheral (i.e. forward) mode, but it may be set to reverse mode using <b><a href="/docs/linux/man/3-ieee1284_ecp_fwd_to_rev/">ieee1284_ecp_fwd_to_rev</a></b>(3). It is common for PC hardware to provide assistance with this mode by the use of a FIFO which the host (or, in reverse mode, the peripheral) may fill, so that the hardware can do the handshaking itself.</p>
<p>•<b>M1284_EPP</b>: EPP mode. In this bi-directional mode the direction of data transfer is signalled at each byte.</p> <h3>Mode variations</h3>
<p>•<b>M1284_FLAG_DEVICEID</b>: Device ID retrieval. This flag may be combined with a nibble, byte, or ECP mode to notify the device that it should send its IEEE 1284 Device ID when asked for data.</p>
<p>•<b>M1284_BECP</b>: Bounded ECP is a modification to ECP that makes it more robust at the point that the direction is changed. (Unfortunately it is not yet implemented in the Linux kernel driver.)</p>
<p>•<b>M1284_ECPRLE</b>: ECP with run length encoding. In this mode, consecutive data bytes of the same value may be transferred in only a few cycles.</p> <h2>RETURN VALUE</h2>
<p><b>E1284_OK</b></p>
<p>The negotiation was successful.</p>
<p><b>E1284_NOTAVAIL</b></p>
<p>Negotiation is not available with this port type.</p>
<p><b>E1284_REJECTED</b></p>
<p>Negotiation was rejected by the peripheral.</p>
<p><b>E1284_NEGFAILED</b></p>
<p>Negotiation failed for some reason. Perhaps the device is not IEEE 1284 compliant.</p>
<p><b>E1284_SYS</b></p>
<p>A system error occured during negotiation.</p>
<p><b>E1284_INVALIDPORT</b></p>
<p>The <i>port</i> parameter is invalid (for instance, perhaps the <i>port</i> is not claimed).</p> <h2>AUTHOR</h2>
<p><b>Tim Waugh</b> &lt;twaugh@redhat.com&gt;</p>

<dl> 
 
<dd>Author.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2003 Tim Waugh</p>
