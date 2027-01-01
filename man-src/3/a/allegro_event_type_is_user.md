---
title: "ALLEGRO_EVENT_TYPE_IS_USER(3)"
name: "allegro_event_type_is_user"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_event_type_is_user/"
description: "ALLEGRO_EVENT_TYPE_IS_USER – Allegro 5 API"
---

<p>ALLEGRO_EVENT_TYPE_IS_USER – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
#define ALLEGRO_EVENT_TYPE_IS_USER(t)        ((t) &gt;= 512)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>A macro which evaluates to true if the event type is not a builtin event type, i.e. one of those described in ALLEGRO_EVENT_TYPE(3alleg5).</p>
