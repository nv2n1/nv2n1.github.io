---
title: "DROP_EVENT_TRIGGER(7)"
name: "drop_event_trigger"
section: "7"
letter: "d"
url: "/docs/linux/man/7-drop_event_trigger/"
description: "drop_event_trigger – remove an event trigger"
---

<p>DROP_EVENT_TRIGGER – remove an event trigger</p> <h2>SYNOPSIS</h2>
<pre><code>DROP EVENT TRIGGER [ IF EXISTS ] name [ CASCADE | RESTRICT ]</code></pre><h2>DESCRIPTION</h2>
<p><b>DROP EVENT TRIGGER</b> removes an existing event trigger. To execute this command, the current user must be the owner of the event trigger.</p> <h2>PARAMETERS</h2>
<p>IF EXISTS</p>
<p>Do not throw an error if the event trigger does not exist. A notice is issued in this case.</p>
<p><i>name</i></p>
<p>The name of the event trigger to remove.</p>
<p>CASCADE</p>
<p>Automatically drop objects that depend on the trigger, and in turn all objects that depend on those objects (see Section 5.15).</p>
<p>RESTRICT</p>
<p>Refuse to drop the trigger if any objects depend on it. This is the default.</p> <h2>EXAMPLES</h2>
<p>Destroy the trigger snitch:</p>
 <pre>DROP EVENT TRIGGER snitch;</pre> <h2>COMPATIBILITY</h2>
<p>There is no <b>DROP EVENT TRIGGER</b> statement in the SQL standard.</p> <h2>SEE ALSO</h2>
<p>CREATE EVENT TRIGGER (<b><a href="/docs/linux/man/7-create_event_trigger/">CREATE_EVENT_TRIGGER</a></b>(7)), ALTER EVENT TRIGGER (<b><a href="/docs/linux/man/7-alter_event_trigger/">ALTER_EVENT_TRIGGER</a></b>(7))</p>
