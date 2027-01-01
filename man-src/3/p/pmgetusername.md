---
title: "pmGetUsername(3)"
name: "pmgetusername"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmgetusername/"
description: "pmGetUsername – fetch special PCP username"
---

<p><b>pmGetUsername</b> - fetch special PCP username</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmGetUsername(char **<i>username</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>Within the Performance Co-Pilot (PCP) some applications use a special (non-root) username to allow access, e.g. to write log files into protected directories.</p>
<p><b>pmGetUsername</b> returns the name via <i>username</i>.</p>
<p>The variable name <b>PCP_USER</b> is fetched using <b>pmGetOptionalConfig</b>(3). If this succeeds, <b>pmGetUsername</b> returns 1. Otherwise. <i>username</i> is set to the default value of <b>pcp</b> and <b>pmGetUsername</b> returns 0.</p>
<p><b>pmGetUsername</b> is most often used in conjunction with <b>pmSetProcessIdentity</b>(3) at process start up.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b>pmGetOptionalConfig</b>(3) and <b>pmSetProcessIdentity</b>(3).</p>
