---

title: "ldb(3)"
name: "ldb"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldb/"
description: "ldb – A light-weight database library"
---

<p>ldb – A light-weight database library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ldb.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>ldb is a light weight embedded database library and API. With a programming interface that is very similar to LDAP, ldb can store its data either in a tdb(3) database or in a real LDAP database.</p>
<p>When used with the tdb backend ldb does not require any database daemon. Instead, ldb function calls are processed immediately by the ldb library, which does IO directly on the database, while allowing multiple readers/writers using operating system byte range locks. This leads to an API with very low overheads, often resulting in speeds of more than 10x what can be achieved with a more traditional LDAP architecture.</p>
<p>In a taxonomy of databases ldb would sit half way between key/value pair databases (such as berkeley db or tdb) and a full LDAP database. With a structured attribute oriented API like LDAP and good indexing capabilities, ldb can be used for quite sophisticated applications that need a light weight database, without the administrative overhead of a full LDAP installation.</p>
<p>Included with ldb are a number of useful command line tools for manipulating a ldb database. These tools are similar in style to the equivalent ldap command line tools.</p>
<p>In its default mode of operation with a tdb backend, ldb can also be seen as a &quot;schema-less LDAP&quot;. By default ldb does not require a schema, which greatly reduces the complexity of getting started with ldb databases. As the complexity of you application grows you can take advantage of some of the optional schema-like attributes that ldb offers, or you can migrate to using the full LDAP api while keeping your exiting ldb code.</p>
<p>If you are new to ldb, then I suggest starting with the manual pages for <a href="/docs/linux/man/1-ldbsearch/">ldbsearch</a>(1) and <a href="/docs/linux/man/1-ldbedit/">ldbedit</a>(1), and experimenting with a local database. Then I suggest you look at the ldb_connect(3) and <a href="/docs/linux/man/3-ldb_search/">ldb_search</a>(3) manual pages.</p> <h2>TOOLS</h2>
<p>•<a href="/docs/linux/man/1-ldbsearch/">ldbsearch</a>(1) - command line ldb search utility</p>

<p>•<a href="/docs/linux/man/1-ldbedit/">ldbedit</a>(1) - edit all or part of a ldb database using your favourite editor</p>

<p>•<a href="/docs/linux/man/1-ldbadd/">ldbadd</a>(1) - add records to a ldb database using LDIF formatted input</p>

<p>•<a href="/docs/linux/man/1-ldbdel/">ldbdel</a>(1) - delete records from a ldb database</p>

<p>•<a href="/docs/linux/man/1-ldbmodify/">ldbmodify</a>(1) - modify records in a ldb database using LDIF formatted input</p> <h2>FUNCTIONS</h2>
<p>•<b>ldb_connect(3)</b> - connect to a ldb backend</p>

<p>•<b><a href="/docs/linux/man/3-ldb_search/">ldb_search</a>(3)</b> - perform a database search</p>

<p>•<b><a href="/docs/linux/man/3-ldb_add/">ldb_add</a>(3)</b> - add a record to the database</p>

<p>•<b><a href="/docs/linux/man/3-ldb_delete/">ldb_delete</a>(3)</b> - delete a record from the database</p>

<p>•<b><a href="/docs/linux/man/3-ldb_modify/">ldb_modify</a>(3)</b> - modify a record in the database</p>

<p>•<b>ldb_errstring(3)</b> - retrieve extended error information from the last operation</p>

<p>•<b>ldb_ldif_write(3)</b> - write a LDIF formatted message</p>

<p>•<b>ldb_ldif_write_file(3)</b> - write a LDIF formatted message to a file</p>

<p>•<b>ldb_ldif_read(3)</b> - read a LDIF formatted message</p>

<p>•<b>ldb_ldif_read_free(3)</b> - free the result of a ldb_ldif_read()</p>

<p>•<b>ldb_ldif_read_file(3)</b> - read a LDIF message from a file</p>

<p>•<b>ldb_ldif_read_string(3)</b> - read a LDIF message from a string</p>

<p>•<b>ldb_msg_find_element(3)</b> - find an element in a ldb_message</p>

<p>•<b>ldb_val_equal_exact(3)</b> - compare two ldb_val structures</p>

<p>•<b>ldb_msg_find_val(3)</b> - find an element by value</p>

<p>•<b>ldb_msg_add_empty(3)</b> - add an empty message element to a ldb_message</p>

<p>•<b>ldb_msg_add(3)</b> - add a non-empty message element to a ldb_message</p>

<p>•<b>ldb_msg_element_compare(3)</b> - compare two ldb_message_element structures</p>

<p>•<b>ldb_msg_find_int(3)</b> - return an integer value from a ldb_message</p>

<p>•<b>ldb_msg_find_uint(3)</b> - return an unsigned integer value from a ldb_message</p>

<p>•<b>ldb_msg_find_double(3)</b> - return a double value from a ldb_message</p>

<p>•<b>ldb_msg_find_string(3)</b> - return a string value from a ldb_message</p>

<p>•<b>ldb_set_alloc(3)</b> - set the memory allocation function to be used by ldb</p>

<p>•<b>ldb_set_debug(3)</b> - set a debug handler to be used by ldb</p>

<p>•<b>ldb_set_debug_stderr(3)</b> - set a debug handler for stderr output</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>•<b>LDB_URL</b> - connect to the provided URL (cmdline tools only)</p>

<p>•<b>LDB_MODULES_PATH</b> - path where to load ldb modules from</p>

<p>•<b>LDB_MODULES_ENABLE_DEEPBIND</b> - enable RTLD_DEEPBIND when loading ldb modules</p> <h2>AUTHOR</h2>
<p>ldb was written by <b>Andrew Tridgell</b>[1].</p>
<p>If you wish to report a problem or make a suggestion then please see the <b>http://ldb.samba.org/</b> web site for current contact and maintainer information.</p>
<p>ldb is released under the GNU Lesser General Public License version 2 or later. Please see the file COPYING for license details.</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Andrew Tridgell</dd>
</dl>
<p>https://www.samba.org/~tridge/</p>
