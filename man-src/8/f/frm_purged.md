---
title: "frm_purged(8)"
name: "frm_purged"
section: "8"
letter: "f"
url: "/docs/linux/man/8-frm_purged/"
description: "frm_purged – File Residency Manager purge daemon"
---

<p>frm_purged – File Residency Manager purge daemon</p> <h2>SYNOPSIS</h2>
<pre><code>frm_purged [options] [parameters]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>frm_purged</b> daemon automatically removes disk resident files based on a set of local rules. It is part of the File Residency Manager software suite. Usage synopsis can be displayed by typing &quot;<b>frm_purged -h</b>&quot;. Complete HTML documentation can be found at</p>
<p> <br/> https://xrootd.web.cern.ch/doc/dev50/frm_config.htm <br/>
</p> <h2>NOTES</h2>
<p>Documentation for all components associated with <b>frm_purged</b> can be found at https://xrootd.org/docs.html</p> <h2>DIAGNOSTICS</h2>
<p>Configuration errors yield an error message and a non-zero exit status. The program never exits upon success. Use the kill command or &quot;/etc/init.d/frm_purged stop&quot; to terminate the program.</p> <h2>LICENSE</h2>
<p>License terms can be displayed by typing &quot;<b>xrootd -H</b>&quot;.</p> <h2>SUPPORT LEVEL</h2>
<p>The <b>frm_purged</b> daemon is supported by the xrootd collaboration. Contact information can be found at <br/> https://xrootd.org/contact.html <br/>
</p>
