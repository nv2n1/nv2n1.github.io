---
title: "ntpdate-debian(8)"
name: "ntpdate-debian"
section: "8"
letter: "n"
url: "/docs/linux/man/8-ntpdate-debian/"
description: "ntpdate-debian – set the date and time via NTP"
---

<p>ntpdate-debian – set the date and time via NTP</p> <h2>SYNOPSIS</h2>
<pre><code>ntpdate-debian [-46bBdqsuv] [-a key] [-k keyfile] [-o version] [-t timeout] server [...]</code></pre><h2>DESCRIPTION</h2>
<p><b>ntpdate-debian</b> is identical to <b><a href="/docs/linux/man/8-ntpdate/">ntpdate</a></b>(8) except that it uses the configuration in <i>/etc/default/ntpsec-ntpdate</i> by default. <b>ntpdate</b> sets the local date and time by polling the Network Time Protocol (NTP) server(s) given as the <i>server</i> argument(s) to determine the correct time.</p>
