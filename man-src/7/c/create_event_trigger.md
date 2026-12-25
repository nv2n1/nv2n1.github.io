---
title: "CREATE_EVENT_TRIGGER(7)"
name: "create_event_trigger"
section: "7"
letter: "c"
url: "/docs/linux/man/7-create_event_trigger/"
description: "create_event_trigger – define a new event trigger"
---

<p>CREATE_EVENT_TRIGGER – define a new event trigger</p> <h2>SYNOPSIS</h2>
<pre><code>CREATE EVENT TRIGGER name
    ON event
    [ WHEN filter_variable IN (filter_value [, ... ]) [ AND ... ] ]
    EXECUTE { FUNCTION | PROCEDURE } function_name()</code></pre><h2>DESCRIPTION</h2>
<p><b>CREATE EVENT TRIGGER</b> creates a new event trigger. Whenever the designated event occurs and the WHEN condition associated with the trigger, if any, is satisfied, the trigger function will be executed. For a general introduction to event triggers, see Chapter 38. The user who creates an event trigger becomes its owner.</p> <h2>PARAMETERS</h2>
<p><i>name</i></p>
<p>The name to give the new trigger. This name must be unique within the database.</p>
<p><i>event</i></p>
<p>The name of the event that triggers a call to the given function. See Section 38.1 for more information on event names.</p>
<p><i>filter_variable</i></p>
<p>The name of a variable used to filter events. This makes it possible to restrict the firing of the trigger to a subset of the cases in which it is supported. Currently the only supported <i>filter_variable</i> is TAG.</p>
<p><i>filter_value</i></p>
<p>A list of values for the associated <i>filter_variable</i> for which the trigger should fire. For TAG, this means a list of command tags (e.g., 'DROP FUNCTION').</p>
<p><i>function_name</i></p>
<p>A user-supplied function that is declared as taking no argument and returning type event_trigger.</p><p>In the syntax of CREATE EVENT TRIGGER, the keywords FUNCTION and PROCEDURE are equivalent, but the referenced function must in any case be a function, not a procedure. The use of the keyword PROCEDURE here is historical and deprecated.</p> <h2>NOTES</h2>
<p>Only superusers can create event triggers.</p>
<p>Event triggers are disabled in single-user mode (see <b><a href="/docs/linux/man/1-postgres/">postgres</a></b>(1)) as well as when event_triggers is set to false. If an erroneous event trigger disables the database so much that you can't even drop the trigger, restart with event_triggers set to false to temporarily disable event triggers, or in single-user mode, and you'll be able to do that.</p> <h2>EXAMPLES</h2>
<p>Forbid the execution of any DDL command:</p>
 <pre>CREATE OR REPLACE FUNCTION abort_any_command()
  RETURNS event_trigger
 LANGUAGE plpgsql
  AS $$
BEGIN
  RAISE EXCEPTION 'command % is disabled', tg_tag;
END;
$$;
CREATE EVENT TRIGGER abort_ddl ON ddl_command_start
   EXECUTE FUNCTION abort_any_command();</pre> <h2>COMPATIBILITY</h2>
<p>There is no <b>CREATE EVENT TRIGGER</b> statement in the SQL standard.</p> <h2>SEE ALSO</h2>
<p>ALTER EVENT TRIGGER (<b><a href="/docs/linux/man/7-alter_event_trigger/">ALTER_EVENT_TRIGGER</a></b>(7)), DROP EVENT TRIGGER (<b><a href="/docs/linux/man/7-drop_event_trigger/">DROP_EVENT_TRIGGER</a></b>(7)), CREATE FUNCTION (<b><a href="/docs/linux/man/7-create_function/">CREATE_FUNCTION</a></b>(7))</p>
