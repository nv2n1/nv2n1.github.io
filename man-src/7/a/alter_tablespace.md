---
title: "alter_tablespace(7)"
name: "alter_tablespace"
section: "7"
letter: "a"
url: "/docs/linux/man/7-alter_tablespace/"
description: "alter_tablespace – change the definition of a tablespace"
---

<p>ALTER_TABLESPACE – change the definition of a tablespace</p> <h2>SYNOPSIS</h2>
<pre><code>ALTER TABLESPACE name RENAME TO new_name
ALTER TABLESPACE name OWNER TO { new_owner | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
ALTER TABLESPACE name SET ( tablespace_option = value [, ... ] )
ALTER TABLESPACE name RESET ( tablespace_option [, ... ] )</code></pre><h2>DESCRIPTION</h2>
<p><b>ALTER TABLESPACE</b> can be used to change the definition of a tablespace.</p>
<p>You must own the tablespace to change the definition of a tablespace. To alter the owner, you must also be able to SET ROLE to the new owning role. (Note that superusers have these privileges automatically.)</p> <h2>PARAMETERS</h2>
<p><i>name</i></p>
<p>The name of an existing tablespace.</p>
<p><i>new_name</i></p>
<p>The new name of the tablespace. The new name cannot begin with pg_, as such names are reserved for system tablespaces.</p>
<p><i>new_owner</i></p>
<p>The new owner of the tablespace.</p>
<p><i>tablespace_option</i></p>
<p>A tablespace parameter to be set or reset. Currently, the only available parameters are <i>seq_page_cost</i>, <i>random_page_cost</i>, <i>effective_io_concurrency</i> and <i>maintenance_io_concurrency</i>. Setting these values for a particular tablespace will override the planner's usual estimate of the cost of reading pages from tables in that tablespace, and how many concurrent I/Os are issued, as established by the configuration parameters of the same name (see seq_page_cost, random_page_cost, effective_io_concurrency, maintenance_io_concurrency). This may be useful if one tablespace is located on a disk which is faster or slower than the remainder of the I/O subsystem.</p> <h2>EXAMPLES</h2>
<p>Rename tablespace index_space to fast_raid:</p>
 <pre>ALTER TABLESPACE index_space RENAME TO fast_raid;</pre> <p>Change the owner of tablespace index_space:</p>
 <pre>ALTER TABLESPACE index_space OWNER TO mary;</pre> <h2>COMPATIBILITY</h2>
<p>There is no <b>ALTER TABLESPACE</b> statement in the SQL standard.</p> <h2>SEE ALSO</h2>
<p>CREATE TABLESPACE (<b><a href="/docs/linux/man/7-create_tablespace/">CREATE_TABLESPACE</a></b>(7)), DROP TABLESPACE (<b><a href="/docs/linux/man/7-drop_tablespace/">DROP_TABLESPACE</a></b>(7))</p>
