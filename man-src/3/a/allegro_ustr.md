---
title: "ALLEGRO_USTR(3)"
name: "allegro_ustr"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_ustr/"
description: "ALLEGRO_USTR – Allegro 5 API"
---

<p>ALLEGRO_USTR – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
typedef struct _al_tagbstring ALLEGRO_USTR;
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>An opaque type representing a string. ALLEGRO_USTRs normally contain UTF-8 encoded strings, but they may be used to hold any byte sequences, including NULs.</p>
