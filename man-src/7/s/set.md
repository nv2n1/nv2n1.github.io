---
title: "set(7)"
name: "set"
section: "7"
letter: "s"
url: "/docs/linux/man/7-set/"
description: "set – change a run-time parameter"
---

<p>SET – change a run-time parameter</p> <h2>SYNOPSIS</h2>
<pre><code>SET [ SESSION | LOCAL ] configuration_parameter { TO | = } { value | 'value' | DEFAULT }
SET [ SESSION | LOCAL ] TIME ZONE { value | 'value' | LOCAL | DEFAULT }</code></pre><h2>DESCRIPTION</h2>
<p>The <b>SET</b> command changes run-time configuration parameters. Many of the run-time parameters listed in Chapter 19 can be changed on-the-fly with <b>SET</b>. (Some parameters can only be changed by superusers and users who have been granted SET privilege on that parameter. There are also parameters that cannot be changed after server or session start.) <b>SET</b> only affects the value used by the current session.</p>
<p>If <b>SET</b> (or equivalently <b>SET SESSION</b>) is issued within a transaction that is later aborted, the effects of the <b>SET</b> command disappear when the transaction is rolled back. Once the surrounding transaction is committed, the effects will persist until the end of the session, unless overridden by another <b>SET</b>.</p>
<p>The effects of <b>SET LOCAL</b> last only till the end of the current transaction, whether committed or not. A special case is <b>SET</b> followed by <b>SET LOCAL</b> within a single transaction: the <b>SET LOCAL</b> value will be seen until the end of the transaction, but afterwards (if the transaction is committed) the <b>SET</b> value will take effect.</p>
<p>The effects of <b>SET</b> or <b>SET LOCAL</b> are also canceled by rolling back to a savepoint that is earlier than the command.</p>
<p>If <b>SET LOCAL</b> is used within a function that has a SET option for the same variable (see CREATE FUNCTION (<b><a href="/docs/linux/man/7-create_function/">CREATE_FUNCTION</a></b>(7))), the effects of the <b>SET LOCAL</b> command disappear at function exit; that is, the value in effect when the function was called is restored anyway. This allows <b>SET LOCAL</b> to be used for dynamic or repeated changes of a parameter within a function, while still having the convenience of using the SET option to save and restore the caller's value. However, a regular <b>SET</b> command overrides any surrounding function's SET option; its effects will persist unless rolled back.</p>

<p><br/>
<b>Note</b>
</p><p>In PostgreSQL versions 8.0 through 8.2, the effects of a <b>SET LOCAL</b> would be canceled by releasing an earlier savepoint, or by successful exit from a PL/pgSQL exception block. This behavior has been changed because it was deemed unintuitive.</p>
 <h2>PARAMETERS</h2>
<p>SESSION</p>
<p>Specifies that the command takes effect for the current session. (This is the default if neither SESSION nor LOCAL appears.)</p>
<p>LOCAL</p>
<p>Specifies that the command takes effect for only the current transaction. After <b>COMMIT</b> or <b>ROLLBACK</b>, the session-level setting takes effect again. Issuing this outside of a transaction block emits a warning and otherwise has no effect.</p>
<p><i>configuration_parameter</i></p>
<p>Name of a settable run-time parameter. Available parameters are documented in Chapter 19 and below.</p>
<p><i>value</i></p>
<p>New value of parameter. Values can be specified as string constants, identifiers, numbers, or comma-separated lists of these, as appropriate for the particular parameter. DEFAULT can be written to specify resetting the parameter to its default value (that is, whatever value it would have had if no <b>SET</b> had been executed in the current session).</p>
<p>Besides the configuration parameters documented in Chapter 19, there are a few that can only be adjusted using the <b>SET</b> command or that have a special syntax:</p>
<p>SCHEMA</p>
<p>SET SCHEMA '<i>value</i>' is an alias for SET search_path TO <i>value</i>. Only one schema can be specified using this syntax.</p>
<p>NAMES</p>
<p>SET NAMES '<i>value</i>' is an alias for SET client_encoding TO <i>value</i>.</p>
<p>SEED</p>
<p>Sets the internal seed for the random number generator (the function <b>random</b>). Allowed values are floating-point numbers between -1 and 1 inclusive.</p><p>The seed can also be set by invoking the function <b>setseed</b>:</p>
 <pre>SELECT setseed(<i>value</i>);</pre> <p>TIME ZONE</p>
<p>SET TIME ZONE '<i>value</i>' is an alias for SET timezone TO '<i>value</i>'. The syntax SET TIME ZONE allows special syntax for the time zone specification. Here are examples of valid values:</p><p>'America/Los_Angeles'</p>
<p>The time zone for Berkeley, California.</p>
<p>'Europe/Rome'</p>
<p>The time zone for Italy.</p>
<p>-7</p>
<p>The time zone 7 hours west from UTC (equivalent to PDT). Positive values are east from UTC.</p>
<p>INTERVAL '-08:00' HOUR TO MINUTE</p>
<p>The time zone 8 hours west from UTC (equivalent to PST).</p>
<p>LOCAL <br/> DEFAULT</p>
<p>Set the time zone to your local time zone (that is, the server's default value of <i>timezone</i>).</p>
<p>Timezone settings given as numbers or intervals are internally translated to POSIX timezone syntax. For example, after SET TIME ZONE -7, <b>SHOW TIME ZONE</b> would report &lt;-07&gt;+07.</p>
<p>Time zone abbreviations are not supported by <b>SET</b>; see Section 8.5.3 for more information about time zones.</p> <h2>NOTES</h2>
<p>The function <b>set_config</b> provides equivalent functionality; see Section 9.28.1. Also, it is possible to UPDATE the pg_settings system view to perform the equivalent of <b>SET</b>.</p> <h2>EXAMPLES</h2>
<p>Set the schema search path:</p>
 <pre>SET search_path TO my_schema, public;</pre> <p>Set the style of date to traditional POSTGRES with “day before month” input convention:</p>
 <pre>SET datestyle TO postgres, dmy;</pre> <p>Set the time zone for Berkeley, California:</p>
 <pre>SET TIME ZONE 'America/Los_Angeles';</pre> <p>Set the time zone for Italy:</p>
 <pre>SET TIME ZONE 'Europe/Rome';</pre> <h2>COMPATIBILITY</h2>
<p>SET TIME ZONE extends syntax defined in the SQL standard. The standard allows only numeric time zone offsets while PostgreSQL allows more flexible time-zone specifications. All other SET features are PostgreSQL extensions.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-reset/">RESET</a></b>(7), <b><a href="/docs/linux/man/7-show/">SHOW</a></b>(7)</p>
