---
title: "create_foreign_data_wrapper(7)"
name: "create_foreign_data_wrapper"
section: "7"
letter: "c"
url: "/docs/linux/man/7-create_foreign_data_wrapper/"
description: "create_foreign_data_wrapper – define a new foreign-data wrapper"
---

<p>CREATE_FOREIGN_DATA_WRAPPER – define a new foreign-data wrapper</p> <h2>SYNOPSIS</h2>
<pre><code>CREATE FOREIGN DATA WRAPPER name
    [ HANDLER handler_function | NO HANDLER ]
    [ VALIDATOR validator_function | NO VALIDATOR ]
    [ OPTIONS ( option 'value' [, ... ] ) ]</code></pre><h2>DESCRIPTION</h2>
<p><b>CREATE FOREIGN DATA WRAPPER</b> creates a new foreign-data wrapper. The user who defines a foreign-data wrapper becomes its owner.</p>
<p>The foreign-data wrapper name must be unique within the database.</p>
<p>Only superusers can create foreign-data wrappers.</p> <h2>PARAMETERS</h2>
<p><i>name</i></p>
<p>The name of the foreign-data wrapper to be created.</p>
<p>HANDLER <i>handler_function</i></p>
<p><i>handler_function</i> is the name of a previously registered function that will be called to retrieve the execution functions for foreign tables. The handler function must take no arguments, and its return type must be fdw_handler.</p><p>It is possible to create a foreign-data wrapper with no handler function, but foreign tables using such a wrapper can only be declared, not accessed.</p> <p>VALIDATOR <i>validator_function</i></p>
<p><i>validator_function</i> is the name of a previously registered function that will be called to check the generic options given to the foreign-data wrapper, as well as options for foreign servers, user mappings and foreign tables using the foreign-data wrapper. If no validator function or NO VALIDATOR is specified, then options will not be checked at creation time. (Foreign-data wrappers will possibly ignore or reject invalid option specifications at run time, depending on the implementation.) The validator function must take two arguments: one of type text[], which will contain the array of options as stored in the system catalogs, and one of type oid, which will be the OID of the system catalog containing the options. The return type is ignored; the function should report invalid options using the <b>ereport(ERROR)</b> function.</p>
<p>OPTIONS ( <i>option</i> '<i>value</i>' [, ... ] )</p>
<p>This clause specifies options for the new foreign-data wrapper. The allowed option names and values are specific to each foreign data wrapper and are validated using the foreign-data wrapper's validator function. Option names must be unique.</p> <h2>NOTES</h2>
<p>PostgreSQL's foreign-data functionality is still under active development. Optimization of queries is primitive (and mostly left to the wrapper, too). Thus, there is considerable room for future performance improvements.</p> <h2>EXAMPLES</h2>
<p>Create a useless foreign-data wrapper dummy:</p>
 <pre>CREATE FOREIGN DATA WRAPPER dummy;</pre> <p>Create a foreign-data wrapper file with handler function file_fdw_handler:</p>
 <pre>CREATE FOREIGN DATA WRAPPER file HANDLER file_fdw_handler;</pre> <p>Create a foreign-data wrapper mywrapper with some options:</p>
 <pre>CREATE FOREIGN DATA WRAPPER mywrapper
    OPTIONS (debug 'true');</pre> <h2>COMPATIBILITY</h2>
<p><b>CREATE FOREIGN DATA WRAPPER</b> conforms to ISO/IEC 9075-9 (SQL/MED), with the exception that the HANDLER and VALIDATOR clauses are extensions and the standard clauses LIBRARY and LANGUAGE are not implemented in PostgreSQL.</p>
<p>Note, however, that the SQL/MED functionality as a whole is not yet conforming.</p> <h2>SEE ALSO</h2>
<p>ALTER FOREIGN DATA WRAPPER (<b><a href="/docs/linux/man/7-alter_foreign_data_wrapper/">ALTER_FOREIGN_DATA_WRAPPER</a></b>(7)), DROP FOREIGN DATA WRAPPER (<b><a href="/docs/linux/man/7-drop_foreign_data_wrapper/">DROP_FOREIGN_DATA_WRAPPER</a></b>(7)), CREATE SERVER (<b><a href="/docs/linux/man/7-create_server/">CREATE_SERVER</a></b>(7)), CREATE USER MAPPING (<b><a href="/docs/linux/man/7-create_user_mapping/">CREATE_USER_MAPPING</a></b>(7)), CREATE FOREIGN TABLE (<b><a href="/docs/linux/man/7-create_foreign_table/">CREATE_FOREIGN_TABLE</a></b>(7))</p>
