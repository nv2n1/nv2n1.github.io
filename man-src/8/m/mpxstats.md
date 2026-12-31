---
title: "mpxstats(8)"
name: "mpxstats"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mpxstats/"
description: "mpxstats – Multiplexing Monitor Statistics daemon"
---

<p>mpxstats – Multiplexing Monitor Statistics daemon</p> <h2>SYNOPSIS</h2>
<pre><code>mpxstats [options] -p port</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mpxstats</b> daemon multiplexes xrootd and cmsd monitoring data streams into a single sequential format suitable for ingestion by a monitoring agent (e.g. ganglia, MonaLisa, nagios, etc.). Usage synopsis can be displayed by typing &quot;<b>mpxstats</b>&quot;. Complete HTML documentation can be found at</p>
<p> <br/> https://xrootd.web.cern.ch/doc/dev57/xrd_monitoring.htm <br/>
</p> <h2>NOTES</h2>
<p>Documentation for all components associated with <b>mpxstats</b> can be found at https://xrootd.org/docs.html</p> <h2>DIAGNOSTICS</h2>
<p>Errors yield an error message and a non-zero exit status. The program never exits upon success. Use the kill command to terminate the program.</p> <h2>LICENSE</h2>
<p>License terms can be displayed by typing &quot;<b>xrootd -H</b>&quot;.</p> <h2>SUPPORT LEVEL</h2>
<p>The <b>mpxstats</b> daemon is supported by the xrootd collaboration. Contact information can be found at <br/> https://xrootd.org/contact.html <br/>
</p>
