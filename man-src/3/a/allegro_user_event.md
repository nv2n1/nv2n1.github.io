---
title: "ALLEGRO_USER_EVENT(3)"
name: "allegro_user_event"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_user_event/"
description: "ALLEGRO_USER_EVENT – Allegro 5 API"
---

<p>ALLEGRO_USER_EVENT – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
typedef struct ALLEGRO_USER_EVENT ALLEGRO_USER_EVENT;
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>An event structure that can be emitted by user event sources. These are the public fields:</p>
<dl> 
<dt>•</dt> 
<dd>ALLEGRO_EVENT_SOURCE *source;</dd> 
<dt>•</dt> 
<dd>intptr_t data1;</dd> 
<dt>•</dt> 
<dd>intptr_t data2;</dd> 
<dt>•</dt> 
<dd>intptr_t data3;</dd> 
<dt>•</dt> 
<dd>intptr_t data4;</dd>
</dl>
<p>Like all other event types this structure is a part of the ALLEGRO_EVENT union. To access the fields in an ALLEGRO_EVENT variable ev, you would use:</p>
<dl> 
<dt>•</dt> 
<dd>ev.user.source</dd> 
<dt>•</dt> 
<dd>ev.user.data1</dd> 
<dt>•</dt> 
<dd>ev.user.data2</dd> 
<dt>•</dt> 
<dd>ev.user.data3</dd> 
<dt>•</dt> 
<dd>ev.user.data4</dd>
</dl>
<p>To create a new user event you would do this:</p>
<dl> 
 
<dd> <pre>ALLEGRO_EVENT_SOURCE my_event_source;
ALLEGRO_EVENT my_event;
float some_var;
al_init_user_event_source(&amp;my_event_source);
my_event.user.type = ALLEGRO_GET_EVENT_TYPE('M','I','N','E');
my_event.user.data1 = 1;
my_event.user.data2 = &amp;some_var;
al_emit_user_event(&amp;my_event_source, &amp;my_event, NULL);
    </pre> </dd>
</dl>
<p>Event type identifiers for user events are assigned by the user. Please see the documentation for ALLEGRO_GET_EVENT_TYPE(3alleg5) for the rules you should follow when assigning identifiers.</p> <h2>SEE ALSO</h2>
<p>al_emit_user_event(3alleg5), ALLEGRO_GET_EVENT_TYPE(3alleg5), al_init_user_event_source(3alleg5)</p>
