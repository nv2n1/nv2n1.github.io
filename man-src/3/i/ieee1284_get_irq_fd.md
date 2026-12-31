---

title: "ieee1284_get_irq_fd(3)"
name: "ieee1284_get_irq_fd"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ieee1284_get_irq_fd/"
description: "ieee1284_get_irq_fd, ieee1284_clear_irq – interrupt notification"
---

<p>ieee1284_get_irq_fd, ieee1284_clear_irq – interrupt notification</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ieee1284.h&gt;
int ieee1284_get_irq_fd(struct parport *port);
int ieee1284_clear_irq(struct parport *port, unsigned int *count);</code></pre><h2>DESCRIPTION</h2>
<p>If the <i>port</i> has a configured interrupt line and the port type supports interrupt notification, it is possible to obtain a file descriptor that may be used for <b><a href="/docs/linux/man/2-select/">select</a></b>(2) or <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2). Any event (readable, writable or exception) means that an interrupt has been triggered. No operations other than <b>select</b> or <b>poll</b> may be performed on the file descriptor.</p>
<p>The port must be open in order to call <b>ieee1284_get_irq_fd</b>, and must be claimed when using <b>select</b> or <b>poll</b>.</p>
<p>The caller must not close the file descriptor, and may not use it at all when the port is not claimed.</p>
<p>When an interrupt has been detected, the caller must call <b>ieee1284_clear_irq</b> to clear the interrupt condition, at which point the number of interrupts raised can be obtained by supplying a non-<b>NULL</b> <i>count</i>.</p> <h2>RETURN VALUE</h2>
<p>For <b>ieee1284_get_irq_fd</b>: If the return value is negative then it is an error code listed below. Otherwise it is a valid file descriptor.</p>
<p><b>E1284_NOTAVAIL</b></p>
<p>No such file descriptor is available.</p>
<p><b>E1284_INVALIDPORT</b></p>
<p>The <i>port</i> parameter is invalid (for instance, perhaps the <i>port</i> is not open).</p>
<p>For <b>ieee1284_clear_irq</b>:</p>
<p><b>E1284_OK</b></p>
<p>The interrupt has been cleared. If <i>count</i> was not <b>NULL</b> the count of interrupts has been atomically stored to <i>count</i> and reset.</p>
<p><b>E1284_NOTAVAIL</b></p>
<p>The <i>count</i> parameter was not <b>NULL</b> but interrupt counting is not supported on this type of port. The interrupt has been cleared.</p>
<p><b>E1284_SYS</b></p>
<p>There was a problem clearing the interrupt.</p>
<p><b>E1284_INVALIDPORT</b></p>
<p>The <i>port</i> parameter is invalid (for instance, perhaps the <i>port</i> is not claimed).</p> <h2>AUTHOR</h2>
<p><b>Tim Waugh</b> &lt;twaugh@redhat.com&gt;</p>

<dl> 
 
<dd>Author.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2003 Tim Waugh</p>
