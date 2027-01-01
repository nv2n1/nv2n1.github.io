---
title: "pcp-geolocate(1)"
name: "pcp-geolocate"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcp-geolocate/"
description: "pcp-geolocate – discover collector system geographical labels"
---

<p><b>pcp-geolocate</b> - discover collector system geographical labels</p> <h2>SYNOPSIS</h2>
<pre><code>pcp geolocate</code></pre><h2>DESCRIPTION</h2>
<p><b>pcp-geolocate</b> reports the latitude and longitude for the local Performance Co-Pilot collector host in JSON format. This geolocation information is sourced from the cache file <i>$PCP_SYSCONF_DIR/labels/optional/geolocate</i> if it exists, else an attempt is made to perform geolocation based on the host IP address, via several online sources (REST APIs).</p>
<p>The output from this command is suited for storing as metric labels by saving it to the cache file mentioned above.</p>
<p>The opt-in <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) service unit file for this command provides an automated location discovery for PCP metric labels.</p> <h2>METRIC LABELS</h2>
<p>The JSON output is the preferred format for storing geographical location as PCP metric labels. Every PCP metric available from this host will be tagged with the labels for latitude and longitude, enabling tools that make use of this such as the Grafana geomap panel.</p>
<p>For more information about metric labels refer to the <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pminfo/">pminfo</a></b>(1), <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) and <b>pmLookupLabels</b>(3) manual entries.</p> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pminfo/">pminfo</a></b>(1), <b>pmseries</b>(1), <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1), <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>pmLookupLabels</b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
