---
title: "ALTER_EVENT_TRIGGER(7)"
name: "alter_event_trigger"
section: "7"
letter: "a"
url: "/docs/linux/man/7-alter_event_trigger/"
description: "alter_event_trigger – change the definition of an event trigger"
---

<p>ALTER_EVENT_TRIGGER – change the definition of an event trigger</p> <h2>SYNOPSIS</h2>
<pre><code>ALTER EVENT TRIGGER name DISABLE
ALTER EVENT TRIGGER name ENABLE [ REPLICA | ALWAYS ]
ALTER EVENT TRIGGER name OWNER TO { new_owner | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
ALTER EVENT TRIGGER name RENAME TO new_name</code></pre><h2>DESCRIPTION</h2>
<p><b>ALTER EVENT TRIGGER</b> changes properties of an existing event trigger.</p>
<p>You must be superuser to alter an event trigger.</p> <h2>PARAMETERS</h2>
<p><i>name</i></p>
<p>The name of an existing trigger to alter.</p>
<p><i>new_owner</i></p>
<p>The user name of the new owner of the event trigger.</p>
<p><i>new_name</i></p>
<p>The new name of the event trigger.</p>
<p>DISABLE/ENABLE [ REPLICA | ALWAYS ]</p>
<p>These forms configure the firing of event triggers. A disabled trigger is still known to the system, but is not executed when its triggering event occurs. See also session_replication_role.</p> <h2>COMPATIBILITY</h2>
<p>There is no <b>ALTER EVENT TRIGGER</b> statement in the SQL standard.</p> <h2>SEE ALSO</h2>
<p>CREATE EVENT TRIGGER (<b><a href="/docs/linux/man/7-create_event_trigger/">CREATE_EVENT_TRIGGER</a></b>(7)), DROP EVENT TRIGGER (<b><a href="/docs/linux/man/7-drop_event_trigger/">DROP_EVENT_TRIGGER</a></b>(7))</p>
