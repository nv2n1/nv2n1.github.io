---
title: "net_if.h(7)"
name: "net_if-h"
section: "7"
letter: "n"
url: "/docs/linux/man/7-net_if-h/"
description: "net/if.h – sockets local interfaces"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>net/if.h – sockets local interfaces</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;net/if.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>&lt;net/if.h&gt;</i> header shall define the <b>if_nameindex</b> structure, which shall include at least the following members:</p>
 <pre>unsigned  if_index  Numeric index of the interface.
char     *if_name   Null-terminated name of the interface.</pre> <p>The <i>&lt;net/if.h&gt;</i> header shall define the following symbolic constant for the length of a buffer containing an interface name (including the terminating NULL character):</p>
<dl> 
<dt>IF_NAMESIZE</dt> 
<dd>Interface name length.</dd>
</dl>
<p>The following shall be declared as functions and may also be defined as macros. Function prototypes shall be provided.</p>
 <pre>void                  if_freenameindex(struct if_nameindex *);
char                 *if_indextoname(unsigned, char *);
struct if_nameindex  *if_nameindex(void);
unsigned              if_nametoindex(const char *);</pre> <p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>The System Interfaces volume of POSIX.1‐2017, <i><i>if_freenameindex</i>()</i>, <i><i>if_indextoname</i>()</i>, <i><i>if_nameindex</i>()</i>, <i><i>if_nametoindex</i>()</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
