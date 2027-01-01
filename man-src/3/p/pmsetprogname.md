---
title: "pmSetProgname(3)"
name: "pmsetprogname"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmsetprogname/"
description: "pmSetProgname, pmGetProgname – application name services"
---

<p><b>pmSetProgname</b>, <b>pmGetProgname</b> - application name services</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>void pmSetProgname(const char *<i>program</i>); <br/> char *pmGetProgname(void);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>Within the Performance Co-Pilot (PCP) run-time libraries the name of a running application is maintained to be used in error and diagnostic messages.</p>
<p>The default application name is <b>pcp</b>.</p>
<p><b>pmSetProgname</b> may be used to set the application name to <i>program</i> after stripping any leading components that begin with the filesystem path name separator (``/'' for Unix-like systems).</p>
<p>It is the callers responsibility to ensure the memory pointed to by <i>program</i> remains available for the life of the application. Typically, the value passed as <i>program</i> for a C program would be <b>argv[0]</b>. If <i>program</i> is <b>NULL</b>, the default application name is restored.</p>
<p><b>pmGetProgname</b> may be used to return the current application name.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3).</p>
