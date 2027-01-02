---
title: "drs_checkthredds(1)"
name: "drs_checkthredds"
section: "1"
letter: "d"
url: "/docs/linux/man/1-drs_checkthredds/"
description: "drs_checkthredds – Check metadata in a THREDDS catalog is consistent with the DRS"
---

<p>drs_checkthredds - Check metadata in a THREDDS catalog is consistent with the DRS</p>
 <h2>DESCRIPTION</h2>
<p>Things to check:</p>
<p>1. All DRS components set as properties and validate with drslib 2. drs_id is consistent with properties 3. version is a date 4. dataset urlPath is consistent with the DRS directory structure. 5. Checksums are present and the right format (NOT 'MD5:...') 6. tracking_id is present 7. Check product assignement is right.</p>
<p>Currently implemented: 1-3</p>
 <h2>VERSION</h2>
<p>3.0.3.p1</p>
 <h2>BUGS</h2><p> No Known bugs. Please report bugs using <i>reportbug</i> on Debian systems.</p>  <h2>AUTHOR</h2>
<p>DRSLIB was written by Stephen Pascoe, STFC.SC.UK. This manual page was written by Alastair McKinstry.</p>
