---
title: "al_get_errno(3)"
name: "al_get_errno"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_errno/"
description: "al_get_errno – Allegro 5 API"
---

<p>al_get_errno – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>int al_get_errno(void)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Some Allegro functions will set an error number as well as returning an error code. Call this function to retrieve the last error number set for the calling thread.</p>
