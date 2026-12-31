---
title: "amcleanup(8)"
name: "amcleanup"
section: "8"
letter: "a"
url: "/docs/linux/man/8-amcleanup/"
description: "amcleanup – run the Amanda cleanup process after a failure"
---

<p>amcleanup – run the Amanda cleanup process after a failure</p> <h2>SYNOPSIS</h2>
<pre><code>amcleanup [-k] [-p] [-r] [-v] [--note string] config</code></pre><h2>DESCRIPTION</h2>
<p><b>Amcleanup</b> generates the <i>Amanda Mail Report</i> and updates the Amanda databases after a system failure on a tape server host. This cleanup process is normally done automatically as part of the <b>amdump</b> program, but if <b>amdump</b> cannot complete for some reason (usually because of a tape server host crash), <b>amcleanup</b> must be run some time later (usually during system boot).</p>
<p>The <b>amcleanupdisk</b> program is run with the same [<b>-r</b>] and [<b>-v</b>] options.</p>
<p>See the <b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8) man page for more details about Amanda.</p> <h2>OPTIONS</h2>
<p><b>-k</b></p>
<p>Kill all process listed in the log file are their child. if there is no log file, then kill all amdump, amflush and amvault process and their child.</p>
<p><b>-p</b></p>
<p>Do the cleanup only if all process listed in the log file are already terminated.</p>
<p><b>-r</b></p>
<p>Remove bad file in holding disk. This options is passed to amcleanupdisk.</p>
<p><b>-v</b></p>
<p>Generate verbose output. This options is passed to amcleanupdisk.</p>
<p><b>--note</b> <i>string</i></p>
<p>Add the <i>string</i> to the log files, it will show up in the NOTES section of the report.</p> <h2>EXAMPLES</h2>
<p>This example runs the Amanda cleanup process by hand after a failure.</p>
<pre>% amcleanup daily</pre>
<p>Putting the following line in a system boot script (e.g. /etc/rc.local) runs the Amanda cleanup process as part of the reboot, eliminating the need to run it by hand.</p>
<pre>/usr/local/sbin/amcleanup daily</pre>
<p>If nothing needs to be done, <b>amcleanup</b> exits normally with the message:</p>
<pre>amcleanup: no unprocessed logfile to clean up.</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/8-amdump/">amdump</a></b>(8)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHORS</h2>
<p><b>James da Silva</b> &lt;jds@amanda.org&gt;</p>
<p><b>Stefan G. Weichinger</b> &lt;sgw@amanda.org&gt;</p>
