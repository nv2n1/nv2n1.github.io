---
title: "alter_foreign_data_wrapper(7)"
name: "alter_foreign_data_wrapper"
section: "7"
letter: "a"
url: "/docs/linux/man/7-alter_foreign_data_wrapper/"
description: "alter_foreign_data_wrapper – change the definition of a foreign-data wrapper"
---

<p>ALTER_FOREIGN_DATA_WRAPPER – change the definition of a foreign-data wrapper</p> <h2>SYNOPSIS</h2>
<pre><code>ALTER FOREIGN DATA WRAPPER name
    [ HANDLER handler_function | NO HANDLER ]
    [ VALIDATOR validator_function | NO VALIDATOR ]
    [ OPTIONS ( [ ADD | SET | DROP ] option ['value'] [, ... ]) ]
ALTER FOREIGN DATA WRAPPER name OWNER TO { new_owner | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
ALTER FOREIGN DATA WRAPPER name RENAME TO new_name</code></pre><h2>DESCRIPTION</h2>
<p><b>ALTER FOREIGN DATA WRAPPER</b> changes the definition of a foreign-data wrapper. The first form of the command changes the support functions or the generic options of the foreign-data wrapper (at least one clause is required). The second form changes the owner of the foreign-data wrapper.</p>
<p>Only superusers can alter foreign-data wrappers. Additionally, only superusers can own foreign-data wrappers.</p> <h2>PARAMETERS</h2>
<p><i>name</i></p>
<p>The name of an existing foreign-data wrapper.</p>
<p>HANDLER <i>handler_function</i></p>
<p>Specifies a new handler function for the foreign-data wrapper.</p>
<p>NO HANDLER</p>
<p>This is used to specify that the foreign-data wrapper should no longer have a handler function.</p><p>Note that foreign tables that use a foreign-data wrapper with no handler cannot be accessed.</p> <p>VALIDATOR <i>validator_function</i></p>
<p>Specifies a new validator function for the foreign-data wrapper.</p><p>Note that it is possible that pre-existing options of the foreign-data wrapper, or of dependent servers, user mappings, or foreign tables, are invalid according to the new validator. PostgreSQL does not check for this. It is up to the user to make sure that these options are correct before using the modified foreign-data wrapper. However, any options specified in this <b>ALTER FOREIGN DATA WRAPPER</b> command will be checked using the new validator.</p> <p>NO VALIDATOR</p>
<p>This is used to specify that the foreign-data wrapper should no longer have a validator function.</p>
<p>OPTIONS ( [ ADD | SET | DROP ] <i>option</i> ['<i>value</i>'] [, ... ] )</p>
<p>Change options for the foreign-data wrapper. ADD, SET, and DROP specify the action to be performed. ADD is assumed if no operation is explicitly specified. Option names must be unique; names and values are also validated using the foreign data wrapper's validator function, if any.</p>
<p><i>new_owner</i></p>
<p>The user name of the new owner of the foreign-data wrapper.</p>
<p><i>new_name</i></p>
<p>The new name for the foreign-data wrapper.</p> <h2>EXAMPLES</h2>
<p>Change a foreign-data wrapper dbi, add option foo, drop bar:</p>
 <pre>ALTER FOREIGN DATA WRAPPER dbi OPTIONS (ADD foo '1', DROP bar);</pre> <p>Change the foreign-data wrapper dbi validator to bob.myvalidator:</p>
 <pre>ALTER FOREIGN DATA WRAPPER dbi VALIDATOR bob.myvalidator;</pre> <h2>COMPATIBILITY</h2>
<p><b>ALTER FOREIGN DATA WRAPPER</b> conforms to ISO/IEC 9075-9 (SQL/MED), except that the HANDLER, VALIDATOR, OWNER TO, and RENAME clauses are extensions.</p> <h2>SEE ALSO</h2>
<p>CREATE FOREIGN DATA WRAPPER (<b><a href="/docs/linux/man/7-create_foreign_data_wrapper/">CREATE_FOREIGN_DATA_WRAPPER</a></b>(7)), DROP FOREIGN DATA WRAPPER (<b><a href="/docs/linux/man/7-drop_foreign_data_wrapper/">DROP_FOREIGN_DATA_WRAPPER</a></b>(7))</p>
