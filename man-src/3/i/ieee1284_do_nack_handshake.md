---

title: "ieee1284_do_nack_handshake(3)"
name: "ieee1284_do_nack_handshake"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ieee1284_do_nack_handshake/"
description: "ieee1284_read_control, ieee1284_write_control, ieee1284_frob_control, ieee1284_do_nack_handshake – manipulate control lines"
---

<p>ieee1284_read_control, ieee1284_write_control, ieee1284_frob_control, ieee1284_do_nack_handshake – manipulate control lines</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ieee1284.h&gt;
int ieee1284_read_control(struct parport *port);
void ieee1284_write_control(struct parport *port, unsigned char ct);
void ieee1284_frob_control(struct parport *port, unsigned char mask, unsigned char val);
int ieee1284_do_nack_handshake(struct parport *port, unsigned char ct_before, unsigned char ct_after, struct timeval *timeout);</code></pre><h2>DESCRIPTION</h2>
<p>There are four control lines, three of which are usually inverted on PC-style ports. Where they differ, libieee1284 operates on the IEEE 1284 values, not the PC-style inverted values. The control lines are represented by the following enumeration:</p>
 <pre>enum ieee1284_control_bits
{
  C1284_NSTROBE   = 0x01,
  C1284_NAUTOFD   = 0x02,
  C1284_NINIT     = 0x04,
  C1284_NSELECTIN = 0x08,
  /* To convert those values into PC-style register values, use this: */
  C1284_INVERTED = (C1284_NSTROBE|
                    C1284_NAUTOFD|
                    C1284_NSELECTIN),
};</pre> <p>These functions all act on the parallel port associated with <i>port</i>, which must be claimed.</p>
<p>The current values on the control lines are available by calling <b>ieee1284_read_control</b>, and may be set by calling <b>ieee1284_write_control</b>.</p>
<p>To adjust the values on a set of control lines, use <b>ieee1284_frob_control</b>. The effect of this can be expressed by: ctr = ((ctr &amp; ~mask) ^ val); that is, the bits in <i>mask</i> are unset, and then those in <i>val</i> are inverted.</p>
<p>The special function <b>ieee1284_do_nack_handshake</b> is for responding very quickly in a protocol where the peripheral sets nAck and the host must respond by setting a control line. Its operation, which relies on the host machine knowing which interrupt nAck generates, is as follows:</p>
<p>1.Set the control lines as indicated in <i>ct_before</i>.</p>
<p>2.Wait for nAck interrupt. If <i>timeout</i> elapses, return <b>E1284_TIMEDOUT</b>.</p>
<p>3.Set the control lines as indicated in <i>ct_after</i>.</p>
<p>On Linux using the ppdev driver, this is performed by the device driver in the kernel, and so is faster than normally possible in a user-space library.</p> <h2>RETURN VALUE</h2>
<p>The return value of <b>ieee1284_read_control</b>, if non-negative, is a number representing the value on the control lines.</p>
<p>Possible error codes for <b>ieee1284_read_control</b>:</p>
<p><b>E1284_NOTAVAIL</b></p>
<p>The control lines of this port are not accessible by the application.</p>
<p><b>E1284_INVALIDPORT</b></p>
<p>The <i>port</i> parameter is invalid (for instance, perhaps it is not claimed).</p>
<p>Possible error codes for <b>ieee1284_do_nack_handshake</b>:</p>
<p><b>E1284_OK</b></p>
<p>The handshake was successful.</p>
<p><b>E1284_NOTAVAIL</b></p>
<p>This operation is not available on this port type or system. This could be because port interrupts are not available, or because the underlying device driver does not support the operation.</p>
<p><b>E1284_INVALIDPORT</b></p>
<p>The <i>port</i> parameter is invalid (for instance, perhaps it is not claimed).</p> <h2>AUTHOR</h2>
<p><b>Tim Waugh</b> &lt;twaugh@redhat.com&gt;</p>

<dl> 
 
<dd>Author.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2003 Tim Waugh</p>
