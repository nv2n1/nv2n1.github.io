---

title: "libipmidetect(3)"
name: "libipmidetect"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libipmidetect/"
description: "libipmidetect – a library of functions to determine if a node is detected or undetected"
---

<p>libipmidetect – a library of functions to determine if a node is detected or undetected</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ipmidetect.h&gt;
ipmidetect_t ipmidetect_handle_create(void);
int ipmidetect_handle_destroy(ipmidetect_t handle);
int ipmidetect_load_data(ipmidetect_t handle, const char *hostname, int port, int timeout_len);
int ipmidetect_errnum(ipmidetect_t handle);
char *ipmidetect_strerror(int errnum);
char *ipmidetect_errormsg(int errnum);
void ipmidetect_perror(ipmidetect_t handle, const char *msg);
int ipmidetect_get_detected_nodes_string(ipmidetect_t handle, char *buf, int buflen);
int ipmidetect_get_undetected_nodes_string(ipmidetect_t handle, char *buf, int buflen);
int ipmidetect_is_node_detected(ipmidetect_t handle, const char *node);
int ipmidetect_is_node_undetected(ipmidetect_t handle, const char *node);</code></pre><h2>DESCRIPTION</h2>
<p><b>Libipmidetect</b> implements a high level API for determining which nodes in a cluster do or do-not support IPMI. This library is primarily useful for detecting when nodes are removed from a cluster for servicing, so that IPMI applications can avoid unnecessary timeouts. The library interacts with the <b><a href="/docs/linux/man/8-ipmidetectd/">ipmidetectd</a>(8)</b> daemon.</p> <h2>FILES</h2>
<p>/usr/include/ipmidetect.h</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;freeipmi-users@gnu.org&gt; or &lt;freeipmi-devel@gnu.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2007-2015 Lawrence Livermore National Security, LLC. <br/> Copyright (C) 2007 The Regents of the University of California.</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-ipmidetect/">ipmidetect</a>(8), <a href="/docs/linux/man/8-ipmidetectd/">ipmidetectd</a>(8)</p>
<p>http://www.gnu.org/software/freeipmi/</p>
