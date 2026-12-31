---
title: "frm_xfrd(8)"
name: "frm_xfrd"
section: "8"
letter: "f"
url: "/docs/linux/man/8-frm_xfrd/"
description: "frm_xfrd – File Residency Manager transfer daemon"
---

<p>frm_xfrd – File Residency Manager transfer daemon</p> <h2>SYNOPSIS</h2>
<pre><code>frm_xfrd [options]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>frm_xfrd</b> daemon automatically copies files in and out of the data server. It is part of the File Residency Manager software suite. Usage synopsis can be displayed by typing &quot;<b>frm_xfrd -h</b>&quot;. Complete HTML documentation can be found at</p>
<p> <br/> https://xrootd.web.cern.ch/doc/dev50/frm_config.htm <br/>
</p> <h2>NOTES</h2>
<p>Documentation for all components associated with <b>frm_xfrd</b> can be found at https://xrootd.org/docs.html</p> <h2>DIAGNOSTICS</h2>
<p>Configuration errors yield an error message and a non-zero exit status. The program never exits upon success. Use the kill command or &quot;/etc/init.d/frm_xfrd stop&quot; to terminate the program.</p> <h2>LICENSE</h2>
<p>License terms can be displayed by typing &quot;<b>xrootd -H</b>&quot;.</p> <h2>SUPPORT LEVEL</h2>
<p>The <b>frm_xfrd</b> daemon is supported by the xrootd collaboration. Contact information can be found at <br/> https://xrootd.org/contact.html <br/>
</p>
