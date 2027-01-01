---
title: "gpsdebuginfo(1)"
name: "gpsdebuginfo"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpsdebuginfo/"
description: "gpsdebuginfo – Generate a gpsd debug dump of your host."
---

<p>gpsdebuginfo – Generate a gpsd debug dump of your host.</p> <h2>SYNOPSIS</h2>
<pre><code>gpsdebuginfo</code></pre><h2>DESCRIPTION</h2>
<p><b>gpsdebuginfo</b> is a shell script to run a series of short tests to see the state of <b>gpsd</b> on you machine. Run it, and send the complete output, without change, when you request support help.</p>
<p>The script should not collect any Personally Identifiable Information (PII). You may wish to study the output before sending it to verify that.</p>
<p><b>gpsdebuginfo</b> should be run as root. It may be run as a normal user, but with loss of functionality. Running under <b>sudo</b> may cause misleading results.</p> <h2>OPTIONS</h2>
<p>None.</p> <h2>ENVIRONMENT</h2>
<p>This script depends on the following environment variables:</p>
<p>PATH</p>
<p>To find <b>gpsd</b>, <b>gpspipe</b>, and other installed <b>gpsd</b> parts.</p>
<p>PYTHONPATH</p>
<p>To find the <b>gps</b> Python module.</p> <h2>RETURN VALUES</h2>
<p><b>0</b></p>
<p>on success.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-gpsd/">gpsd</a></b>(8), <b><a href="/docs/linux/man/1-cgps/">cgps</a></b>(1), <b><a href="/docs/linux/man/1-gps/">gps</a></b>(1), <b><a href="/docs/linux/man/1-gpspipe/">gpspipe</a></b>(1)</p> <h2>RESOURCES</h2>
<p><b>Project web site:</b> <i></i> &lt;https://gpsd.io/&gt;</p> <h2>COPYING</h2>
<p>This file is Copyright 2021 by the GPSD project <br/> SPDX-License-Identifier: BSD-2-clause</p> <h2>AUTHOR</h2>
<p>Gary E. Miller</p>
