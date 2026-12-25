---
title: "create_trigger(7)"
name: "create_trigger"
section: "7"
letter: "c"
url: "/docs/linux/man/7-create_trigger/"
description: "create_trigger – define a new trigger"
---

<p>CREATE_TRIGGER – define a new trigger</p> <h2>SYNOPSIS</h2>
<pre><code>CREATE [ OR REPLACE ] [ CONSTRAINT ] TRIGGER name { BEFORE | AFTER | INSTEAD OF } { event [ OR ... ] }
    ON table_name
    [ FROM referenced_table_name ]
    [ NOT DEFERRABLE | [ DEFERRABLE ] [ INITIALLY IMMEDIATE | INITIALLY DEFERRED ] ]
    [ REFERENCING { { OLD | NEW } TABLE [ AS ] transition_relation_name } [ ... ] ]
    [ FOR [ EACH ] { ROW | STATEMENT } ]
    [ WHEN ( condition ) ]
    EXECUTE { FUNCTION | PROCEDURE } function_name ( arguments )
where event can be one of:
    INSERT
    UPDATE [ OF column_name [, ... ] ]
    DELETE
    TRUNCATE</code></pre><h2>DESCRIPTION</h2>
<p><b>CREATE TRIGGER</b> creates a new trigger. <b>CREATE OR REPLACE TRIGGER</b> will either create a new trigger, or replace an existing trigger. The trigger will be associated with the specified table, view, or foreign table and will execute the specified function <i>function_name</i> when certain operations are performed on that table.</p>
<p>To replace the current definition of an existing trigger, use <b>CREATE OR REPLACE TRIGGER</b>, specifying the existing trigger's name and parent table. All other properties are replaced.</p>
<p>The trigger can be specified to fire before the operation is attempted on a row (before constraints are checked and the <b>INSERT</b>, <b>UPDATE</b>, or <b>DELETE</b> is attempted); or after the operation has completed (after constraints are checked and the <b>INSERT</b>, <b>UPDATE</b>, or <b>DELETE</b> has completed); or instead of the operation (in the case of inserts, updates or deletes on a view). If the trigger fires before or instead of the event, the trigger can skip the operation for the current row, or change the row being inserted (for <b>INSERT</b> and <b>UPDATE</b> operations only). If the trigger fires after the event, all changes, including the effects of other triggers, are “visible” to the trigger.</p>
<p>A trigger that is marked FOR EACH ROW is called once for every row that the operation modifies. For example, a <b>DELETE</b> that affects 10 rows will cause any ON DELETE triggers on the target relation to be called 10 separate times, once for each deleted row. In contrast, a trigger that is marked FOR EACH STATEMENT only executes once for any given operation, regardless of how many rows it modifies (in particular, an operation that modifies zero rows will still result in the execution of any applicable FOR EACH STATEMENT triggers).</p>
<p>Triggers that are specified to fire INSTEAD OF the trigger event must be marked FOR EACH ROW, and can only be defined on views. BEFORE and AFTER triggers on a view must be marked as FOR EACH STATEMENT.</p>
<p>In addition, triggers may be defined to fire for <b>TRUNCATE</b>, though only FOR EACH STATEMENT.</p>
<p>The following table summarizes which types of triggers may be used on tables, views, and foreign tables:</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>When</b></td> <td><b>Event</b></td> <td><b>Row-level</b></td> <td><b>Statement-level</b></td> </tr> <tr> <td rowspan="2" style="text-align: center;">BEFORE</td> <td style="text-align: center;"><b>INSERT</b>/<b>UPDATE</b>/<b>DELETE</b></td> <td style="text-align: center;">Tables and foreign tables</td> <td style="text-align: center;">Tables, views, and foreign tables</td> </tr> <tr> <td style="text-align: center;"><b>TRUNCATE</b></td> <td style="text-align: center;">—</td> <td style="text-align: center;">Tables and foreign tables</td> </tr> <tr> <td rowspan="2" style="text-align: center;">AFTER</td> <td style="text-align: center;"><b>INSERT</b>/<b>UPDATE</b>/<b>DELETE</b></td> <td style="text-align: center;">Tables and foreign tables</td> <td style="text-align: center;">Tables, views, and foreign tables</td> </tr> <tr> <td style="text-align: center;"><b>TRUNCATE</b></td> <td style="text-align: center;">—</td> <td style="text-align: center;">Tables and foreign tables</td> </tr> <tr> <td rowspan="2" style="text-align: center;">INSTEAD OF</td> <td style="text-align: center;"><b>INSERT</b>/<b>UPDATE</b>/<b>DELETE</b></td> <td style="text-align: center;">Views</td> <td style="text-align: center;">—</td> </tr> <tr> <td style="text-align: center;"><b>TRUNCATE</b></td> <td style="text-align: center;">—</td> <td style="text-align: center;">—</td> </tr>
</table>

<p>Also, a trigger definition can specify a Boolean WHEN condition, which will be tested to see whether the trigger should be fired. In row-level triggers the WHEN condition can examine the old and/or new values of columns of the row. Statement-level triggers can also have WHEN conditions, although the feature is not so useful for them since the condition cannot refer to any values in the table.</p>
<p>If multiple triggers of the same kind are defined for the same event, they will be fired in alphabetical order by name.</p>
<p>When the CONSTRAINT option is specified, this command creates a constraint trigger. This is the same as a regular trigger except that the timing of the trigger firing can be adjusted using <b>SET CONSTRAINTS</b>. Constraint triggers must be AFTER ROW triggers on plain tables (not foreign tables). They can be fired either at the end of the statement causing the triggering event, or at the end of the containing transaction; in the latter case they are said to be deferred. A pending deferred-trigger firing can also be forced to happen immediately by using <b>SET CONSTRAINTS</b>. Constraint triggers are expected to raise an exception when the constraints they implement are violated.</p>
<p>The REFERENCING option enables collection of transition relations, which are row sets that include all of the rows inserted, deleted, or modified by the current SQL statement. This feature lets the trigger see a global view of what the statement did, not just one row at a time. This option is only allowed for an AFTER trigger on a plain table (not a foreign table). The trigger should not be a constraint trigger. Also, if the trigger is an UPDATE trigger, it must not specify a <i>column_name</i> list when using this option. OLD TABLE may only be specified once, and only for a trigger that can fire on UPDATE or DELETE; it creates a transition relation containing the before-images of all rows updated or deleted by the statement. Similarly, NEW TABLE may only be specified once, and only for a trigger that can fire on UPDATE or INSERT; it creates a transition relation containing the after-images of all rows updated or inserted by the statement.</p>
<p><b>SELECT</b> does not modify any rows so you cannot create <b>SELECT</b> triggers. Rules and views may provide workable solutions to problems that seem to need <b>SELECT</b> triggers.</p>
<p>Refer to Chapter 37 for more information about triggers.</p> <h2>PARAMETERS</h2>
<p><i>name</i></p>
<p>The name to give the new trigger. This must be distinct from the name of any other trigger for the same table. The name cannot be schema-qualified — the trigger inherits the schema of its table. For a constraint trigger, this is also the name to use when modifying the trigger's behavior using <b>SET CONSTRAINTS</b>.</p>
<p>BEFORE <br/> AFTER <br/> INSTEAD OF</p>
<p>Determines whether the function is called before, after, or instead of the event. A constraint trigger can only be specified as AFTER.</p>
<p><i>event</i></p>
<p>One of INSERT, UPDATE, DELETE, or TRUNCATE; this specifies the event that will fire the trigger. Multiple events can be specified using OR, except when transition relations are requested.</p><p>For UPDATE events, it is possible to specify a list of columns using this syntax:</p>
 <pre>UPDATE OF <i>column_name1</i> [, <i>column_name2</i> ... ]</pre> <p>The trigger will only fire if at least one of the listed columns is mentioned as a target of the <b>UPDATE</b> command or if one of the listed columns is a generated column that depends on a column that is the target of the <b>UPDATE</b>.</p>
<p>INSTEAD OF UPDATE events do not allow a list of columns. A column list cannot be specified when requesting transition relations, either.</p> <p><i>table_name</i></p>
<p>The name (optionally schema-qualified) of the table, view, or foreign table the trigger is for.</p>
<p><i>referenced_table_name</i></p>
<p>The (possibly schema-qualified) name of another table referenced by the constraint. This option is used for foreign-key constraints and is not recommended for general use. This can only be specified for constraint triggers.</p>
<p>DEFERRABLE <br/> NOT DEFERRABLE <br/> INITIALLY IMMEDIATE <br/> INITIALLY DEFERRED</p>
<p>The default timing of the trigger. See the CREATE TABLE (<b><a href="/docs/linux/man/7-create_table/">CREATE_TABLE</a></b>(7)) documentation for details of these constraint options. This can only be specified for constraint triggers.</p>
<p>REFERENCING</p>
<p>This keyword immediately precedes the declaration of one or two relation names that provide access to the transition relations of the triggering statement.</p>
<p>OLD TABLE <br/> NEW TABLE</p>
<p>This clause indicates whether the following relation name is for the before-image transition relation or the after-image transition relation.</p>
<p><i>transition_relation_name</i></p>
<p>The (unqualified) name to be used within the trigger for this transition relation.</p>
<p>FOR EACH ROW <br/> FOR EACH STATEMENT</p>
<p>This specifies whether the trigger function should be fired once for every row affected by the trigger event, or just once per SQL statement. If neither is specified, FOR EACH STATEMENT is the default. Constraint triggers can only be specified FOR EACH ROW.</p>
<p><i>condition</i></p>
<p>A Boolean expression that determines whether the trigger function will actually be executed. If WHEN is specified, the function will only be called if the <i>condition</i> returns true. In FOR EACH ROW triggers, the WHEN condition can refer to columns of the old and/or new row values by writing OLD.<i>column_name</i> or NEW.<i>column_name</i> respectively. Of course, INSERT triggers cannot refer to OLD and DELETE triggers cannot refer to NEW.</p><p>INSTEAD OF triggers do not support WHEN conditions.</p>
<p>Currently, WHEN expressions cannot contain subqueries.</p>
<p>Note that for constraint triggers, evaluation of the WHEN condition is not deferred, but occurs immediately after the row update operation is performed. If the condition does not evaluate to true then the trigger is not queued for deferred execution.</p> <p><i>function_name</i></p>
<p>A user-supplied function that is declared as taking no arguments and returning type trigger, which is executed when the trigger fires.</p><p>In the syntax of CREATE TRIGGER, the keywords FUNCTION and PROCEDURE are equivalent, but the referenced function must in any case be a function, not a procedure. The use of the keyword PROCEDURE here is historical and deprecated.</p> <p><i>arguments</i></p>
<p>An optional comma-separated list of arguments to be provided to the function when the trigger is executed. The arguments are literal string constants. Simple names and numeric constants can be written here, too, but they will all be converted to strings. Please check the description of the implementation language of the trigger function to find out how these arguments can be accessed within the function; it might be different from normal function arguments.</p> <h2>NOTES</h2>
<p>To create or replace a trigger on a table, the user must have the TRIGGER privilege on the table. The user must also have EXECUTE privilege on the trigger function.</p>
<p>Use <b>DROP TRIGGER</b> to remove a trigger.</p>
<p>Creating a row-level trigger on a partitioned table will cause an identical “clone” trigger to be created on each of its existing partitions; and any partitions created or attached later will have an identical trigger, too. If there is a conflictingly-named trigger on a child partition already, an error occurs unless <b>CREATE OR REPLACE TRIGGER</b> is used, in which case that trigger is replaced with a clone trigger. When a partition is detached from its parent, its clone triggers are removed.</p>
<p>A column-specific trigger (one defined using the UPDATE OF <i>column_name</i> syntax) will fire when any of its columns are listed as targets in the <b>UPDATE</b> command's SET list. It is possible for a column's value to change even when the trigger is not fired, because changes made to the row's contents by BEFORE UPDATE triggers are not considered. Conversely, a command such as UPDATE ... SET x = x ... will fire a trigger on column x, even though the column's value did not change.</p>
<p>In a BEFORE trigger, the WHEN condition is evaluated just before the function is or would be executed, so using WHEN is not materially different from testing the same condition at the beginning of the trigger function. Note in particular that the NEW row seen by the condition is the current value, as possibly modified by earlier triggers. Also, a BEFORE trigger's WHEN condition is not allowed to examine the system columns of the NEW row (such as ctid), because those won't have been set yet.</p>
<p>In an AFTER trigger, the WHEN condition is evaluated just after the row update occurs, and it determines whether an event is queued to fire the trigger at the end of statement. So when an AFTER trigger's WHEN condition does not return true, it is not necessary to queue an event nor to re-fetch the row at end of statement. This can result in significant speedups in statements that modify many rows, if the trigger only needs to be fired for a few of the rows.</p>
<p>In some cases it is possible for a single SQL command to fire more than one kind of trigger. For instance an <b>INSERT</b> with an ON CONFLICT DO UPDATE clause may cause both insert and update operations, so it will fire both kinds of triggers as needed. The transition relations supplied to triggers are specific to their event type; thus an <b>INSERT</b> trigger will see only the inserted rows, while an <b>UPDATE</b> trigger will see only the updated rows.</p>
<p>Row updates or deletions caused by foreign-key enforcement actions, such as ON UPDATE CASCADE or ON DELETE SET NULL, are treated as part of the SQL command that caused them (note that such actions are never deferred). Relevant triggers on the affected table will be fired, so that this provides another way in which an SQL command might fire triggers not directly matching its type. In simple cases, triggers that request transition relations will see all changes caused in their table by a single original SQL command as a single transition relation. However, there are cases in which the presence of an AFTER ROW trigger that requests transition relations will cause the foreign-key enforcement actions triggered by a single SQL command to be split into multiple steps, each with its own transition relation(s). In such cases, any statement-level triggers that are present will be fired once per creation of a transition relation set, ensuring that the triggers see each affected row in a transition relation once and only once.</p>
<p>Statement-level triggers on a view are fired only if the action on the view is handled by a row-level INSTEAD OF trigger. If the action is handled by an INSTEAD rule, then whatever statements are emitted by the rule are executed in place of the original statement naming the view, so that the triggers that will be fired are those on tables named in the replacement statements. Similarly, if the view is automatically updatable, then the action is handled by automatically rewriting the statement into an action on the view's base table, so that the base table's statement-level triggers are the ones that are fired.</p>
<p>Modifying a partitioned table or a table with inheritance children fires statement-level triggers attached to the explicitly named table, but not statement-level triggers for its partitions or child tables. In contrast, row-level triggers are fired on the rows in affected partitions or child tables, even if they are not explicitly named in the query. If a statement-level trigger has been defined with transition relations named by a REFERENCING clause, then before and after images of rows are visible from all affected partitions or child tables. In the case of inheritance children, the row images include only columns that are present in the table that the trigger is attached to.</p>
<p>Currently, row-level triggers with transition relations cannot be defined on partitions or inheritance child tables. Also, triggers on partitioned tables may not be INSTEAD OF.</p>
<p>Currently, the OR REPLACE option is not supported for constraint triggers.</p>
<p>Replacing an existing trigger within a transaction that has already performed updating actions on the trigger's table is not recommended. Trigger firing decisions, or portions of firing decisions, that have already been made will not be reconsidered, so the effects could be surprising.</p>
<p>There are a few built-in trigger functions that can be used to solve common problems without having to write your own trigger code; see Section 9.29.</p> <h2>EXAMPLES</h2>
<p>Execute the function <b>check_account_update</b> whenever a row of the table accounts is about to be updated:</p>
 <pre>CREATE TRIGGER check_update
    BEFORE UPDATE ON accounts
    FOR EACH ROW
    EXECUTE FUNCTION check_account_update();</pre> <p>Modify that trigger definition to only execute the function if column balance is specified as a target in the <b>UPDATE</b> command:</p>
 <pre>CREATE OR REPLACE TRIGGER check_update
    BEFORE UPDATE OF balance ON accounts
    FOR EACH ROW
    EXECUTE FUNCTION check_account_update();</pre> <p>This form only executes the function if column balance has in fact changed value:</p>
 <pre>CREATE TRIGGER check_update
    BEFORE UPDATE ON accounts
    FOR EACH ROW
    WHEN (OLD.balance IS DISTINCT FROM NEW.balance)
    EXECUTE FUNCTION check_account_update();</pre> <p>Call a function to log updates of accounts, but only if something changed:</p>
 <pre>CREATE TRIGGER log_update
    AFTER UPDATE ON accounts
    FOR EACH ROW
    WHEN (OLD.* IS DISTINCT FROM NEW.*)
    EXECUTE FUNCTION log_account_update();</pre> <p>Execute the function <b>view_insert_row</b> for each row to insert rows into the tables underlying a view:</p>
 <pre>CREATE TRIGGER view_insert
    INSTEAD OF INSERT ON my_view
    FOR EACH ROW
    EXECUTE FUNCTION view_insert_row();</pre> <p>Execute the function <b>check_transfer_balances_to_zero</b> for each statement to confirm that the transfer rows offset to a net of zero:</p>
 <pre>CREATE TRIGGER transfer_insert
    AFTER INSERT ON transfer
    REFERENCING NEW TABLE AS inserted
    FOR EACH STATEMENT
    EXECUTE FUNCTION check_transfer_balances_to_zero();</pre> <p>Execute the function <b>check_matching_pairs</b> for each row to confirm that changes are made to matching pairs at the same time (by the same statement):</p>
 <pre>CREATE TRIGGER paired_items_update
    AFTER UPDATE ON paired_items
    REFERENCING NEW TABLE AS newtab OLD TABLE AS oldtab
    FOR EACH ROW
    EXECUTE FUNCTION check_matching_pairs();</pre> <p>Section 37.4 contains a complete example of a trigger function written in C.</p> <h2>COMPATIBILITY</h2>
<p>The <b>CREATE TRIGGER</b> statement in PostgreSQL implements a subset of the SQL standard. The following functionalities are currently missing:</p>

<p>•While transition table names for AFTER triggers are specified using the REFERENCING clause in the standard way, the row variables used in FOR EACH ROW triggers may not be specified in a REFERENCING clause. They are available in a manner that is dependent on the language in which the trigger function is written, but is fixed for any one language. Some languages effectively behave as though there is a REFERENCING clause containing OLD ROW AS OLD NEW ROW AS NEW.</p>

<p>•The standard allows transition tables to be used with column-specific UPDATE triggers, but then the set of rows that should be visible in the transition tables depends on the trigger's column list. This is not currently implemented by PostgreSQL.</p>

<p>•PostgreSQL only allows the execution of a user-defined function for the triggered action. The standard allows the execution of a number of other SQL commands, such as <b>CREATE TABLE</b>, as the triggered action. This limitation is not hard to work around by creating a user-defined function that executes the desired commands.</p>
<p>SQL specifies that multiple triggers should be fired in time-of-creation order. PostgreSQL uses name order, which was judged to be more convenient.</p>
<p>SQL specifies that BEFORE DELETE triggers on cascaded deletes fire <i>after</i> the cascaded DELETE completes. The PostgreSQL behavior is for BEFORE DELETE to always fire before the delete action, even a cascading one. This is considered more consistent. There is also nonstandard behavior if BEFORE triggers modify rows or prevent updates during an update that is caused by a referential action. This can lead to constraint violations or stored data that does not honor the referential constraint.</p>
<p>The ability to specify multiple actions for a single trigger using OR is a PostgreSQL extension of the SQL standard.</p>
<p>The ability to fire triggers for <b>TRUNCATE</b> is a PostgreSQL extension of the SQL standard, as is the ability to define statement-level triggers on views.</p>
<p><b>CREATE CONSTRAINT TRIGGER</b> is a PostgreSQL extension of the SQL standard. So is the OR REPLACE option.</p> <h2>SEE ALSO</h2>
<p>ALTER TRIGGER (<b><a href="/docs/linux/man/7-alter_trigger/">ALTER_TRIGGER</a></b>(7)), DROP TRIGGER (<b><a href="/docs/linux/man/7-drop_trigger/">DROP_TRIGGER</a></b>(7)), CREATE FUNCTION (<b><a href="/docs/linux/man/7-create_function/">CREATE_FUNCTION</a></b>(7)), SET CONSTRAINTS (<b><a href="/docs/linux/man/7-set_constraints/">SET_CONSTRAINTS</a></b>(7))</p>
