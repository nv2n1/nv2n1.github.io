---
title: "rlm_chap(5)"
name: "rlm_chap"
section: "5"
letter: "r"
url: "/docs/linux/man/5-rlm_chap/"
description: "rlm_chap – FreeRADIUS Module"
---

<p>rlm_chap – FreeRADIUS Module</p> <h2>DESCRIPTION</h2>
<p>The <i>rlm_chap</i> module provides CHAP functionality.</p>
<p>This module validates a user with CHAP authentication. If called in Authorize, it will look for CHAP-Password attribute in the Access-Request and adds an Auth-Type attribute set to CHAP if the Config-Items list unless Auth-Type has already set.</p>
<p>CHAP authentication requires access to the clear-text password for the user. Standard Unix system authentication or passwords encrypted via crypt() are not compatible with CHAP.</p> <h2>SECTIONS</h2>
<p><b>authorization,</b> <b>authentication</b></p> <h2>FILES</h2>
<p><i>/etc/freeradius/3.0/radiusd.conf</i></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-radiusd/">radiusd</a></b>(8), <b><a href="/docs/linux/man/5-radiusd-conf/">radiusd.conf</a></b>(5)</p> <h2>AUTHOR</h2>
<p>Chris Parker, cparker@segv.org</p>
