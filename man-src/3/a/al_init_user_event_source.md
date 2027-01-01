---
title: "al_init_user_event_source(3)"
name: "al_init_user_event_source"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_init_user_event_source/"
description: "al_init_user_event_source – Allegro 5 API"
---

<p>al_init_user_event_source – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_init_user_event_source(ALLEGRO_EVENT_SOURCE *src)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Initialise an event source for emitting user events. The space for the event source must already have been allocated.</p>
<p>One possible way of creating custom event sources is to derive other structures with ALLEGRO_EVENT_SOURCE at the head, e.g.</p>
<dl> 
 
<dd> <pre>typedef struct THING THING;
struct THING {
    ALLEGRO_EVENT_SOURCE event_source;
    int field1;
    int field2;
    /* etc. */
};
THING *create_thing(void)
{
    THING *thing = malloc(sizeof(THING));
    if (thing) {
        al_init_user_event_source(&amp;thing-&gt;event_source);
        thing-&gt;field1 = 0;
        thing-&gt;field2 = 0;
    }
    return thing;
}
    </pre> </dd>
</dl>
<p>The advantage here is that the THING pointer will be the same as the ALLEGRO_EVENT_SOURCE pointer. Events emitted by the event source will have the event source pointer as the source field, from which you can get a pointer to a THING by a simple cast (after ensuring checking the event is of the correct type).</p>
<p>However, it is only one technique and you are not obliged to use it.</p>
<p>The user event source will never be destroyed automatically. You must destroy it manually with al_destroy_user_event_source(3alleg5).</p> <h2>SEE ALSO</h2>
<p>ALLEGRO_EVENT_SOURCE(3alleg5), al_destroy_user_event_source(3alleg5), al_emit_user_event(3alleg5), ALLEGRO_USER_EVENT(3alleg5)</p>
