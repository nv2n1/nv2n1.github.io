---
title: "pmEventFlagsStr_r(3)"
name: "pmeventflagsstr_r"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmeventflagsstr_r/"
description: "pmEventFlagsStr, pmEventFlagsStr_r – convert an event record flags value into a string"
---

<p><b>pmEventFlagsStr</b>, <b>pmEventFlagsStr_r</b> - convert an event record flags value into a string</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>const char *pmEventFlagsStr(int <i>flags</i>); <br/> char *pmEventFlagsStr_r(int <i>flags</i>, char *<i>buf</i>, int <i>buflen</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>For use in error and diagnostic messages, <b>pmEventFlagsStr</b> returns a `human readable' version of the value <i>flags</i>, assuming this to be the <b>er_flags</b> field of a <b>pmEventRecord</b> or <b>pmHighResEventRecord</b>. The <b>pmEventFlagsStr_r</b> function does the same, but stores the result in a user-supplied buffer <i>buf</i> of length <i>buflen</i>, which should have room for at least 64 bytes.</p>
<p>The string value result from <b>pmEventFlagsStr</b> is held in a single static buffer, so the returned value is only valid until the next call to <b>pmEventFlagsStr</b>.</p> <h2>NOTES</h2>
<p><b>pmEventFlagsStr</b> returns a pointer to a static buffer and hence is not thread-safe. Multi-threaded applications should use <b>pmEventFlagsStr_r</b> instead.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) and <b>pmdaEventAddRecord</b>(3).</p>
