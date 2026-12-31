---
title: "cmsd(8)"
name: "cmsd"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cmsd/"
description: "cmsd – Cluster Management Services daemon"
---

<p>cmsd – Cluster Management Services daemon</p> <h2>SYNOPSIS</h2>
<pre><code>cmsd [options] -c configfile</code></pre><h2>DESCRIPTION</h2>
<p>The <b>cmsd</b> daemon provides cluster services to xrootd data servers. Usage synopsis can be displayed by typing &quot;<b>cmsd -h</b>&quot;. Complete HTML documentation can be found at</p>
<p> <br/> https://xrootd.web.cern.ch/doc/dev57/cms_config.htm <br/>
</p> <h2>NOTES</h2>
<p>Documentation for all components associated with <b>cmsd</b> can be found at https://xrootd.org/docs.html</p> <h2>DIAGNOSTICS</h2>
<p>Configuration errors yield an error message and a non-zero exit status. The program never exits upon success. Use the kill command or &quot;/etc/init.d/cmsd stop&quot; to terminate the program.</p> <h2>LICENSE</h2>
<p>License terms can be displayed by typing &quot;<b>cmsd -H</b>&quot;.</p> <h2>SUPPORT LEVEL</h2>
<p>The <b>cmsd</b> daemon is supported by the xrootd collaboration. Contact information can be found at <br/> https://xrootd.org/contact.html <br/>
</p>
