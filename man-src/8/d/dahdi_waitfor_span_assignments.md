---
title: "dahdi_waitfor_span_assignments(8)"
name: "dahdi_waitfor_span_assignments"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dahdi_waitfor_span_assignments/"
description: "dahdi_waitfor_span_assignments – wait for DAHDI spans to get (un)assigned"
---

<p>dahdi_waitfor_span_assignments – wait for DAHDI spans to get (un)assigned</p> <h2>SYNOPSIS</h2>
<p>dahdi_span_assignments assigned</p><p>dahdi_span_assignments unassigned</p><h2>DESCRIPTION</h2>
<p>DAHDI spans get assigned / unassigned asynchronously.</p>
<p><b>dahdi_span_assignments</b> is a helper script that allows running commands after all the spans have been assigned or unassigned.</p>
<p>It takes a single command: <b>assigned</b> or <b>unassigned</b> and waits (up until a timeout of 5 seconds) for all the DAHDI spans in the system to do so.</p>
<p>Note that if the system has a span that will not get assigned automatically (e.g.: it's not in assigned-spans.conf), this program does not know and will wait until a timeout.</p>
 <h2>EXAMPLES</h2><p> modprobe wctdm24xxp <br/> dahdi_waitfor_span_assignments assigned <br/> do_something</p>
<p> <br/> dahdi_span_assignments add <br/> dahdi_waitfor_span_assignments assigned <br/> do_something_else</p>
<p> <br/> dahdi_span_assignments remove <br/> dahdi_span_assignments unassigned <br/> do_something_completely_different</p>
 <h2>SEE ALSO</h2>
<p>dahdi_span_assignments(8)</p>
 <h2>AUTHOR</h2>
<p>dahdi_waitfor_span_assignments was written by Oron Peled. This manual page was written by Tzafrir Cohen. Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>
