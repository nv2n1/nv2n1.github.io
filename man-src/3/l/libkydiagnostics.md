---
title: "libkydiagnostics(3)"
name: "libkydiagnostics"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libkydiagnostics/"
description: "libkydiagnostics – Used for uploading tracking data"
---

<p>libkydiagnostics – Used for uploading tracking data</p>
 <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>int kdk_buried_point (char *appName, char *messageType, KBuriedPoint *data, int length) Used for uploading tracking data</p><h2>DATA STRUCTURES</h2>
<p>Structure <b>KBuriedPoint</b> is an array of buried data:</p>
<p><b>typedef struct {</b> <br/> <b> const char *key;</b> <br/> <b> const char *value;</b> <br/> } KBuriedPoint;<b></b></p>
<p>There are other members not documented here, which are only meant for libkydiagnostics internal use.</p> <h2>Detailed Description</h2>
<p>Used for uploading tracking data</p> <h2>CONFORMING TO</h2>
<p>These functions are as per the withdrawn POSIX.1e draft specification. The following functions are Linux extensions: <b>kdk_buried_point</b>().</p> <h2>SEE ALSO</h2>
<p><b>kdk_buried_point</b>(3).</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libkydiagnostics.h from the source code.</p>
