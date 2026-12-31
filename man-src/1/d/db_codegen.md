---

title: "db_codegen(1)"
name: "db_codegen"
section: "1"
letter: "d"
url: "/docs/linux/man/1-db_codegen/"
description: "db5.3_codegen – generate application code for Berkeley DB"
---

<p><code>db5.3_codegen</code> – generate application code for Berkeley DB</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>db5.3_codegen</code></td> <td>[<code>-Vv</code>] [<code>-a</code> <var>api</var>] [<code>-i</code> <var>file</var>] [<code>-o</code> <var>prefix</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>db5.3_codegen</code> utility generates application code to create and configure Berkeley DB database environments and databases based on a simple description language and writes it to one or more output files. The generated code may need modification, in the case of complicated applications, but will usually significantly reduce the time required to create Berkeley DB applications.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-a</code> <var>api</var></dt> 
<dd>Generate code for the specified API (currently, only “c” is accepted).</dd> 
<dt><code>-i</code> <var>file</var></dt> 
<dd>Specify an input <var>file</var>; by default, standard input is used.</dd> 
<dt><code>-o</code> <var>prefix</var></dt> 
<dd>Specify an output file <var>prefix</var>; by default, “application” is used.</dd> 
<dt><code>-V</code></dt> 
<dd>Write the library version number to standard output and exit.</dd> 
<dt><code>-v</code></dt> 
<dd>Run in verbose mode.</dd>
</dl>
<p>The <code>db5.3_codegen</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>C Language Specific Information</h2>
<p>By default, when the <code>db5.3_codegen</code> utility generates C-language code, the output file is named “application.c”. The output filename can be specified with the <code>-o</code> option.</p>
<p>At the beginning of the output file is a list of public database environment (<var>DB_ENV</var>) handles and database (<var>DB</var>) handles, as specified by the description language. The database environment handle variables are named “<var>XXX</var>_dbenv”, where “<var>XXX</var>” is the name of the environment in the input specification. For databases associated with a database environment, the database handle variables are named “<var>XXX</var>_<var>YYY</var>”, where “<var>XXX</var>” is the name of the environment, and “<var>YYY</var>” is the name of the database. For standalone databases, the database handle variables are named “<var>XXX</var>”, where “<var>XXX</var>” is the name of the database.</p>
<p>There are two public functions in the output file: <code>bdb_startup</code>() and <code>bdb_shutdown</code>(). The <code>bdb_startup</code>() function should be called to create and configure the database environments and databases, and the <code>bdb_shutdown</code>() function should be called to gracefully shut down the environments and databases.</p> <h2>Specification Language</h2>
<p>The <code>db5.3_codegen</code> uses a simple description language:</p>

<ul> <li>Lines in the input consist of white-space separated tokens.</li> <li>Tokens are case-insensitive.</li> <li>Empty lines and lines where the first non-space character is a hash mark (“#”) are ignored. In addition, hash marks may appear in lines, in which case the content of the line from the hash mark to the end of the line is ignored.</li>
</ul>
<p>There are two top-level objects: “environment” and “database”, which correspond to database environments and databases, respectively. These top-level objects can be associated with keywords to describe their configuration and relationships.</p>
<p>For example, the following input would create two standalone databases:</p> <pre>database data_one {
    type btree
}
database data_two {
    type btree
}</pre> <p>In this case, there would be no <var>DB_ENV</var> handle, and the public <var>DB</var> handles would be:</p> <pre>DB      *data_one;
DB      *data_two;</pre> <p>For example, the following input would create a database environment which contains three databases:</p> <pre>environment myenv {
    database data_one {
        type btree
    }
    database data_two {
        type btree
    }
    database data_three {
        type btree
    }
}</pre> <p>In this case, the public <var>DB_ENV</var> and <var>DB</var> handles would be:</p> <pre>DB_ENV  *myenv_dbenv;
DB      *myenv_data_one;
DB      *myenv_data_two;
DB      *myenv_data_three;</pre> <p>A variety of keywords can be specified for the databases and the environments. For example, the cache size can be specified for the database environment, and the page size can be specified for the database, as well as for secondary relationships:</p> <pre>environment myenv {
    cachesize 2 0 10
    database data_one {
        type btree
        pagesize 1024
    }
    database data_two {
        primary data_one
        secondary_offset 10 15
        type btree
        pagesize 32768
    }
    database data_three {
        type btree
        pagesize 512
    }
}</pre> <h3>Environment Keywords</h3>
<dl> 
<dt><code>environment</code></dt> 
<dd>Start a database environment block. <p>There must be three tokens on the line: the keyword, the name of the environment and an opening brace (“{”).</p> </dd> 
<dt><code>home</code></dt> 
<dd>Specify the database environment home directory. <p>There must be two tokens on the line: the keyword and the home directory.</p> </dd> 
<dt><code>cachesize</code></dt> 
<dd>Specify the database environment cache size. <p>There must be two tokens on the line: the keyword, the gigabytes of cache, the bytes of cache, and the number of caches (the number of underlying physical areas into which the cache is logically divided).</p> </dd> 
<dt><code>private</code></dt> 
<dd>Specify the database environment is private. <p>There must be one token on the line: the keyword by itself.</p> </dd> 
<dt><code>}</code></dt> 
<dd>End the database environment block. <p>There must be one token on the line: the keyword by itself.</p> </dd>
</dl> <h3>Database Keywords</h3>
<dl> 
<dt><code>database</code></dt> 
<dd>Start a database block. <p>There must be three tokens on the line: the keyword, the name of the database and an opening brace (“{”).</p> </dd> 
<dt><code>custom</code></dt> 
<dd>Specify a custom key-comparison routine. This is used when the Btree database requires a specific sort that <code>db5.3_codegen</code> cannot generate. A stub key comparison routine will be created and configured for the database which should be modified as necessary. See the “<code>key_type</code>” keyword for more information. <p>There must be one token on the line: the keyword by itself.</p> </dd> 
<dt><code>dupsort</code></dt> 
<dd>Configure the database to support sorted duplicates. <p>There must be one token on the line: the keyword by itself.</p> </dd> 
<dt><code>extentsize</code></dt> 
<dd>Configure the size of the Queue database extent files. <p>There must be two tokens on the line: the keyword and the extent file size, as a number of pages.</p> </dd> 
<dt><code>key_type</code></dt> 
<dd>Configure a integral type key-comparison routine. This is used when the Btree database key is an integral type (such as “<var>unsigned int</var>” or “<var>u_int32_t</var>”). Any C-language integral type may be specified. See the “<code>custom</code>” keyword for more information. A Btree comparison routine based on the type of the key will be created and configured. <p>There must be two tokens on the line: the keyword and the type.</p> </dd> 
<dt><code>pagesize</code></dt> 
<dd>Configure the database page size. <p>There must be two tokens on the line: the keyword and the page size in bytes.</p> </dd> 
<dt><code>primary</code></dt> 
<dd>Configure the database as a secondary index. A stub secondary callback routine will be created and configured for the database, which should be modified as necessary. See the “<code>secondary_offset</code>” keyword for more information. <p>There must be two tokens on the line: the keyword and the name of the primary database for which this database is a secondary.</p> </dd> 
<dt><code>recnum</code></dt> 
<dd>Configure the Btree database to support record number access. <p>There must be one token on the line: the keyword by itself.</p> </dd> 
<dt><code>re_len</code></dt> 
<dd>Configure the record length for a Queue database or a fixed-length Recno database. <p>There must be two tokens on the line: the keyword and the length of a record, in bytes.</p> </dd> 
<dt><code>secondary_offset</code></dt> 
<dd>Configure a secondary callback routine based on a byte string found in the primary database's data item. <p>There must be three tokens on the line: the keyword, the byte offset from the beginning of the primary data item where the secondary key occurs, and the length of the secondary key in bytes.</p> </dd> 
<dt><code>transaction</code></dt> 
<dd>Configure the database (and, by extension, the database environment), to be transactional. <p>There must be one token on the line: the keyword by itself.</p> </dd> 
<dt><code>type</code></dt> 
<dd>Configure the database type. <p>There must be two tokens on the line: the keyword and the type, where the type is one of “btree”, “hash”, “queue” or “recno”.</p> </dd> 
<dt><code>}</code></dt> 
<dd>End the database environment block. <p>There must be one token on the line: the keyword by itself.</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>Thorsten Glaser ⟨tg@debian.org⟩ wrote this manual page for the Debian project (but may be used by others) after the original HTML format documentation Copyright © 1996,2008 Oracle. All rights reserved.</p>
