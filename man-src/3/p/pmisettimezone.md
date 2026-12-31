---
title: "pmisettimezone(3)"
name: "pmisettimezone"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmisettimezone/"
description: "pmiSetTimezone, pmiSetZoneinfo – set the source timezone for a LOGIMPORT archive"
---

<p><b>pmiSetTimezone</b>, <b>pmiSetZoneinfo</b> - set the source timezone for a LOGIMPORT archive</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/import.h&gt;</p>
<p>int pmiSetTimezone(const char *<i>value</i>); <br/> int pmiSetZoneinfo(const char *<i>value</i>);</p>
<p>cc ... -lpcp_import -lpcp</p> <h2>Perl SYNOPSIS</h2>
<p><b>use PCP::LogImport;</b></p>
<p>pmiSetTimezone($<i>value</i>);</p> <h2>Python SYNOPSIS</h2>
<p><b>from pcp import pmi</b></p>
<p>log.pmiSetTimezone(<i>value</i>)</p> <h2>DESCRIPTION</h2>
<p>As part of the Performance Co-Pilot Log Import API (see <b><a href="/docs/linux/man/3-logimport/">LOGIMPORT</a></b>(3)), <b>pmiSetTimezone</b> sets the POSIX timezone string in the current context to <i>value</i>, which is stored in the archive label. In the absence of a call to <b>pmiSetTimezone</b> the source timezone defaults to the timezone of the localhost.</p>
<p><b>pmiSetZoneinfo</b> sets the Olson (tzdata) timezone name for the archive, providing higher-fidelity timezone information than the POSIX string alone. If <i>value</i> is NULL, <b>pmiSetZoneinfo</b> auto-detects the Olson name for the current local timezone from the system timezone database; if no Olson name can be determined the call is a silent no-op. Passing an explicit Olson name such as <i>America/New_York</i> stores it directly without any lookup. The zoneinfo string is written into v3 archives alongside the POSIX timezone string.</p> <h2>DIAGNOSTICS</h2>
<p>Both functions return zero on success, or a negative value that can be turned into an error message by calling <b><a href="/docs/linux/man/3-pmierrstr/">pmiErrStr</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-logimport/">LOGIMPORT</a></b>(3), <b><a href="/docs/linux/man/3-pmierrstr/">pmiErrStr</a></b>(3), <b><a href="/docs/linux/man/3-pmisethostname/">pmiSetHostname</a></b>(3), <b>pmiSetVersion</b>(3) and <b><a href="/docs/linux/man/3-pmistart/">pmiStart</a></b>(3).</p>
