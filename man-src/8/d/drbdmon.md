---
title: "drbdmon(8)"
name: "drbdmon"
section: "8"
letter: "d"
url: "/docs/linux/man/8-drbdmon/"
description: "drbdmon – Monitor DRBD resources realtime"
---

<p>drbdmon – Monitor DRBD resources realtime</p> <h2>SYNOPSIS</h2>
<pre><code>drbdmon [options...] [-- [backend-options...]] {command} {context...}</code></pre><h2>DESCRIPTION</h2>
<p>The <b>drbdmon</b> utility is used for monitoring volumes and connections realtime, as defined in DRBD resource files. See <b>drbd.conf</b>(5) for more information.</p> <h2>OPTIONS</h2>
<p><b>-d</b>, <b>--dry-run</b></p>
<p>Show which commands <b>drbdmon</b> would execute instead of actually executing them (for example, <b>drbdmon -d up </b><b></b><i>resource</i>). This can be a useful way to learn how <b>drbdsetup</b> and <b>drbdmeta</b> are used.</p>
<p><b>--ascii</b></p>
<p>Use only ascii characters (no Unicode).</p>
<p><b>--no-header</b></p>
<p>Do not display the drbdmon header line</p>
<p><b>--no-hotkeys</b></p>
<p>Do not display the hotkeys line.</p> <h2>COMMANDS</h2>
<p>c {<i>device</i>}</p>
<p>Clear screen.</p>
<p>r</p>
<p>Repaint display.</p>
<p>q</p>
<p>Quit.</p> <h2>VERSION</h2>
<p>This document was revised for version 9.0.0 of the DRBD distribution.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;drbd-user@lists.linbit.com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2016-2017 LINBIT Information Technologies, Robert Altnoeder, Sam Leonard. This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>drbd.conf</b>(5), <b>drbd</b>(8), <b>drbddisk</b>(8), <b>drbdsetup</b>(8), <b>drbdmeta</b>(8) and the <b>DRBD project web site</b>[1]</p> <h2>AUTHORS</h2>
<p><b>Robert Altnoeder</b> &lt;robert.altnoeder@linbit.com&gt;</p>
<p>Primary author of drbdmon</p>
<p><b>Sam Leonard</b> &lt;sam@linbit.com&gt;</p>
<p>man page and build system integration</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>DRBD project web site</dd>
</dl>
<p>http://www.drbd.org/</p>
