---
title: "gensio_acc_control(3)"
name: "gensio_acc_control"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gensio_acc_control/"
description: "gensio_acc_control – Perform gensio accepter specific actions"
---

<p>gensio_acc_control – Perform gensio accepter specific actions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gensio/gensio.h&gt;</code></pre><dl> 
<dt><b>int gensio_acc_control(struct gensio_accepter *acc, int depth,</b></dt> 
<dd><b>bool get, unsigned int option,</b> <br/> <b>char *data, gensiods *datalen);</b></dd>
</dl><h2>DESCRIPTION</h2>
<p><b>gensio_acc_control</b> performs a gensio accepter specific operation on the gensio accepter. This works exactly like gensio_control(3), see that for details on get, depth, and how the data and datalen work.</p>
<p>gensio control operations in <i>option</i> depend on the particular gensio. Below some are documented, but there may be other controls available. See the gensio documentation in gensio(5) for details.</p> <h3>GENSIO_ACC_CONTROL_LADDR</h3>
<p>Return the given local address for the given gensio. Since a single gensio may have more than one local address, this control provides a means to tell which one. The <i>data</i> string passed in should be the string representation of a the number (like created with snprintf()) for the particular index you want to fetch. If you specify a number larger than the number of open listen sockets, <i>GE_NOTFOUND</i> is returned. The return data is a string holding the address.</p>
<p>Note that a single fetched string may contain more than one address. These will be separated by semicolons. In some cases addresses may change dynamically (like with SCTP), so you get a single set of addresses.</p> <h3>GENSIO_ACC_CONTROL_LPORT</h3>
<p>Return the port for the given local address for the given gensio. Since a single gensio may have more than one local address, this control provides a means to tell which one. The <i>data</i> string passed in should be the string representation of a the number (like created with snprintf()) for the particular index you want to fetch. If you specify a number larger than the number of open listen sockets, <i>GE_NOTFOUND</i> is returned. The return data is a string holding the port number.</p> <h3>GENSIO_ACC_CONTROL_TCPDNAME</h3>
<p>Get or set the TCPD name for the gensio, only for TCP gensios.</p>
 <h2>RETURN VALUES</h2>
<p>Zero is returned on success, or a gensio error on failure.</p> <h2>SEE ALSO</h2>
<p>gensio_err(3), gensio(5), gensio_control(3)</p>
