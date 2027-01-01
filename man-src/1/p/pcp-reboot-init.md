---
title: "pcp-reboot-init(1)"
name: "pcp-reboot-init"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcp-reboot-init/"
description: "pcp-reboot-init – Performance Co-Pilot helper script after system reboot"
---

<p><b>pcp-reboot-init</b> - Performance Co-Pilot helper script after system reboot</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_BINADM_DIR/reboot-init</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pcp-reboot-init</b> service performs ``one-trip'' initialization after system reboot for the various components of the Performance Co-Pilot (PCP).</p>
<p>The script is normally called from <b><a href="/docs/linux/man/1-init/">init</a></b>(1) or <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) scripts prior to starting other PCP components. It should not need to be run at other times, but is idempotent so repeated execution is harmless, but useless.</p>
<p>The <b>reboot-init</b> script is intended to be run as the ``root'' user, and will fail otherwise.</p> <h2>PCP ENVIRONMENT</h2>
<p>The file <b>/etc/pcp.conf</b> contains the local values for PCP_ variables used in this script.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-init/">init</a></b>(1), <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
