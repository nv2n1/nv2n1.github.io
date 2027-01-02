---
title: "vde_datafd(3)"
name: "vde_datafd"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vde_datafd/"
description: "vde_open, vde_recv, vde_send, vde_send, vde_recv, vde_close – connect clients to a VDE (virtual distributed ethernet) network"
---

<p>vde_open, vde_recv, vde_send, vde_send, vde_recv, vde_close – connect clients to a VDE (virtual distributed ethernet) network</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libvdeplug.h&gt;
VDECONN *vde_open(char *vde_url,char *descr, struct vde_open_args *open_args);
ssize_t vde_recv(VDECONN *conn,void *buf,size_t len,int flags);
ssize_t vde_send(VDECONN *conn,const void *buf,size_t len,int flags);
int vde_datafd(VDECONN *conn);
int vde_ctlfd(VDECONN *conn);
int vde_close(VDECONN *conn);</code></pre><p>These functions are provided by libvdeplug. Link with -lvdeplug.</p><h2>DESCRIPTION</h2>
<p>Libvdeplug is the library used by clients to join a VDE network. It is a generic library which can use several different implementations for virtual distributed networks. In fact <i>vde_url</i> has the syntax <i>module</i><b>://</b><i>specific_address</i>. e.g. <b>vde:///home/user/myswitch</b> or <b>vxvde://239.0.0.1</b>. The default module is <b>libvdeplug_vde(1)</b> (connection to a <b>vde_switch(1)</b>) and can be omitted. e.g. <b>/home/user/myswitch</b> means <b>vde:///home/user/myswitch</b></p>
<p><b>vde_open</b> opens a VDE connection: <i>vde_url</i> is the vde network identifier as described here above and <i>descr</i> is a description of this connection (it can be useful to identify this connection in the port list of a switch). open_args has been left for backwards compatibility but can be safely set to NULL as all the options previosly defined as fields of <i>struct vde_open_args</i> are now parameters of the VDE modules (can be defined using a module specific syntax in vde_url).</p>
<p><b>vde_recv</b> receives a packet from the VDE connection.</p>
<p><b>vde_send</b> sends a packet to the VDE connection.</p>
<p><b>vde_datafd</b> returns the data file descriptor of the connection: this descriptor can be used in <b><a href="/docs/linux/man/2-poll/">poll</a>(2)</b> or <b><a href="/docs/linux/man/2-select/">select</a>(2)</b> (or similar) system calls. When this descriptor signals data available for reading <b>vde_recv</b> will not block.</p>
<p><b>vde_ctlfd</b> returns the control file descriptor of the connection. Not all the modules support control descritors, but when it is valid descriptor (greater or equal than 0) can be used to check if the remote endpoint (switch or peer) hanged up. No data can be sent or received using the control file descriptor, it returns an end-of-file condition when the connection get closed (zero length on reading).</p>
<p><b>vde_close</b> closes a vde connections.</p>
 <h2>RETURN VALUE</h2>
<p><b>vde_open</b> returns the descriptor of the VDE connection which is used as a parameter of all the other functions. NULL is returned in case of error.</p>
<p><b>vde_recv</b> returns the length of the packet received. It should never be less then 14 bytes (the length of 		an ethernet header). It returns -1 in case of error, it may return 1 to notify that a packet has been received but it must be dropped (e.g. the sender was not allowed to send that packet).</p>
<p><b>vde_send</b> returns the number of bytes sent. It returns -1 in case of error.</p>
<p><b>vde_datafd</b> and <b>vde_ctlfd</b> returns a file descriptor and -1 in case of error.</p>
<p><b>vde_datafd</b> returns 0 in case of success and -1 in case of error.</p>
 <h2>NOTICE</h2>
<p>Virtual Distributed Ethernet is not related in any way with www.vde.com (&quot;Verband der Elektrotechnik, Elektronik und Informationstechnik&quot; i.e. the German &quot;Association for Electrical, Electronic &amp; Information Technologies&quot;).</p>
 <h2>SEE ALSO</h2>
<p><b>vde_plug</b>(1), <b>vde_switch</b>(1)</p>
 <h2>BUGS</h2>
<p>Bug reports should be addressed to &lt;info@virtualsquare.org&gt;</p> <h2>AUTHOR</h2>
<p>Renzo Davoli &lt;renzo@cs.unibo.it&gt;</p>
