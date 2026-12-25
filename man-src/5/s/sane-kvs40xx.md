---
title: "sane-kvs40xx(5)"
name: "sane-kvs40xx"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sane-kvs40xx/"
description: "sane-kvs40xx – SANE backend for Panasonic KV-S40xxC USB/SCSI ADF scanners."
---

<p>sane-kvs40xx – SANE backend for Panasonic KV-S40xxC USB/SCSI ADF scanners.</p>
 <h2>DESCRIPTION</h2>
<p>The <b>sane-kvs40xx</b> library implements a SANE (Scanner Access Now Easy) backend which provides access to the Panasonic KV-S40xxC and KV-S70xxC scanners.</p>
 <h2>KNOWN ISSUES</h2>
<p>This document was written by the SANE project, which has no information regarding the capabilities or reliability of the backend. All information contained here is suspect.</p>
<p>The backend uses pthreads directly, and so requires pthreads to be enabled.</p>
 <h2>CREDITS</h2>
<p>The backend was written by Panasonic Russia Ltd.</p>
<p>The backend was ported to sane-backends 1.0.23 and downgraded to C89 by m. allan noah.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-sane/">sane</a></b>(7), <b><a href="/docs/linux/man/5-sane-usb/">sane-usb</a></b>(5), <b><a href="/docs/linux/man/5-sane-scsi/">sane-scsi</a></b>(5)</p>
 <h2>AUTHOR</h2>
<p>m. allan noah: &lt;<i>kitno455 a t gmail d o t com</i>&gt;</p>
