---
title: "discard(7)"
name: "discard"
section: "7"
letter: "d"
url: "/docs/linux/man/7-discard/"
description: "discard – discard session state"
---

<p>DISCARD – discard session state</p> <h2>SYNOPSIS</h2>
<pre><code>DISCARD { ALL | PLANS | SEQUENCES | TEMPORARY | TEMP }</code></pre><h2>DESCRIPTION</h2>
<p><b>DISCARD</b> releases internal resources associated with a database session. This command is useful for partially or fully resetting the session's state. There are several subcommands to release different types of resources; the <b>DISCARD ALL</b> variant subsumes all the others, and also resets additional state.</p> <h2>PARAMETERS</h2>
<p>PLANS</p>
<p>Releases all cached query plans, forcing re-planning to occur the next time the associated prepared statement is used.</p>
<p>SEQUENCES</p>
<p>Discards all cached sequence-related state, including <b>currval()</b>/<b>lastval()</b> information and any preallocated sequence values that have not yet been returned by <b>nextval()</b>. (See CREATE SEQUENCE (<b><a href="/docs/linux/man/7-create_sequence/">CREATE_SEQUENCE</a></b>(7)) for a description of preallocated sequence values.)</p>
<p>TEMPORARY or TEMP</p>
<p>Drops all temporary tables created in the current session.</p>
<p>ALL</p>
<p>Releases all temporary resources associated with the current session and resets the session to its initial state. Currently, this has the same effect as executing the following sequence of statements:</p> <pre>CLOSE ALL;
SET SESSION AUTHORIZATION DEFAULT;
RESET ALL;
DEALLOCATE ALL;
UNLISTEN *;
SELECT pg_advisory_unlock_all();
DISCARD PLANS;
DISCARD TEMP;
DISCARD SEQUENCES;</pre> <h2>NOTES</h2>
<p><b>DISCARD ALL</b> cannot be executed inside a transaction block.</p> <h2>COMPATIBILITY</h2>
<p><b>DISCARD</b> is a PostgreSQL extension.</p>
