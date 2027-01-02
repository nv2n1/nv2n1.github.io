---
title: "lcmaps_dummy_bad.mod(8)"
name: "lcmaps_dummy_bad-mod"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lcmaps_dummy_bad-mod/"
description: "lcmaps_dummy_bad.mod – dummy LCMAPS plugin that always returns failure"
---

<p>lcmaps_dummy_bad.mod – dummy LCMAPS plugin that always returns failure</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>lcmaps_dummy_bad.mod</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p>LCMAPS plug-in that always fails. This plugin should be configured in the <b>lcmaps.db</b>(5) file, following the specific syntax as described in the documentation.</p> <h2>OPTIONS</h2>
<p>There are no options.</p> <h2>RETURN VALUE</h2>
<p>This plug-in always returns <b>LCMAPS_MOD_FAIL</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-lcmaps/">lcmaps</a></b>(3), <b>lcmaps.db</b>(5). More information can be found on-line at <a href="https://wiki.nikhef.nl/grid/Site_Access_Control">the Nikhef Wiki on Site Access Control</a>.</p> <h2>BUGS</h2>
<p>Failure is not an option.</p>
<p>Please report any errors to the Nikhef Grid Middleware Security Team &lt;grid-mw-security-support@nikhef.nl&gt;.</p> <h2>AUTHOR</h2>
<p>LCMAPS and the LCMAPS plug-ins were written by the Grid Middleware Security Team &lt;grid-mw-security@nikhef.nl&gt;.</p>
