---
title: "arpa_inet.h(7)"
name: "arpa_inet-h"
section: "7"
letter: "a"
url: "/docs/linux/man/7-arpa_inet-h/"
description: "arpa/inet.h – definitions for internet operations"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>arpa/inet.h – definitions for internet operations</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;arpa/inet.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>&lt;arpa/inet.h&gt;</i> header shall define the <b>in_port_t</b> and <b>in_addr_t</b> types as described in <i>&lt;netinet/in.h&gt;</i>.</p>
<p>The <i>&lt;arpa/inet.h&gt;</i> header shall define the <b>in_addr</b> structure as described in <i>&lt;netinet/in.h&gt;</i>.</p>
<p>The <i>&lt;arpa/inet.h&gt;</i> header shall define the INET_ADDRSTRLEN and INET6_ADDRSTRLEN macros as described in <i>&lt;netinet/in.h&gt;</i>.</p>
<p>The following shall be declared as functions, or defined as macros, or both. If functions are declared, function prototypes shall be provided.</p>
 <pre>uint32_t htonl(uint32_t);
uint16_t htons(uint16_t);
uint32_t ntohl(uint32_t);
uint16_t ntohs(uint16_t);</pre> <p>The <i>&lt;arpa/inet.h&gt;</i> header shall define the <b>uint32_t</b> and <b>uint16_t</b> types as described in <i>&lt;inttypes.h&gt;</i>.</p>
<p>The following shall be declared as functions and may also be defined as macros. Function prototypes shall be provided.</p>
 <pre>in_addr_t    inet_addr(const char *);
char        *inet_ntoa(struct in_addr);
const char  *inet_ntop(int, const void *restrict, char *restrict,
                 socklen_t);
int          inet_pton(int, const char *restrict, void *restrict);</pre> <p>Inclusion of the <i>&lt;arpa/inet.h&gt;</i> header may also make visible all symbols from <i>&lt;netinet/in.h&gt;</i> and <i>&lt;inttypes.h&gt;</i>.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><b>&lt;inttypes.h&gt;</b></i>, <i><b>&lt;netinet_in.h&gt;</b></i></p>
<p>The System Interfaces volume of POSIX.1‐2017, <i><i>htonl</i>()</i>, <i><i>inet_addr</i>()</i>, <i><i>inet_ntop</i>()</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
