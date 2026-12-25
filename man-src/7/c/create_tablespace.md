---
title: "create_tablespace(7)"
name: "create_tablespace"
section: "7"
letter: "c"
url: "/docs/linux/man/7-create_tablespace/"
description: "create_tablespace – define a new tablespace"
---

<p>CREATE_TABLESPACE – define a new tablespace</p> <h2>SYNOPSIS</h2>
<pre><code>CREATE TABLESPACE tablespace_name
    [ OWNER { new_owner | CURRENT_ROLE | CURRENT_USER | SESSION_USER } ]
    LOCATION 'directory'
    [ WITH ( tablespace_option = value [, ... ] ) ]</code></pre><h2>DESCRIPTION</h2>
<p><b>CREATE TABLESPACE</b> registers a new cluster-wide tablespace. The tablespace name must be distinct from the name of any existing tablespace in the database cluster.</p>
<p>A tablespace allows superusers to define an alternative location on the file system where the data files containing database objects (such as tables and indexes) can reside.</p>
<p>A user with appropriate privileges can pass <i>tablespace_name</i> to <b>CREATE DATABASE</b>, <b>CREATE TABLE</b>, <b>CREATE INDEX</b> or <b>ADD CONSTRAINT</b> to have the data files for these objects stored within the specified tablespace.</p>

<p><br/>
<b>Warning</b>
</p><p>A tablespace cannot be used independently of the cluster in which it is defined; see Section 22.6.</p>
 <h2>PARAMETERS</h2>
<p><i>tablespace_name</i></p>
<p>The name of a tablespace to be created. The name cannot begin with pg_, as such names are reserved for system tablespaces.</p>
<p><i>user_name</i></p>
<p>The name of the user who will own the tablespace. If omitted, defaults to the user executing the command. Only superusers can create tablespaces, but they can assign ownership of tablespaces to non-superusers.</p>
<p><i>directory</i></p>
<p>The directory that will be used for the tablespace. The directory must exist (<b>CREATE TABLESPACE</b> will not create it), should be empty, and must be owned by the PostgreSQL system user. The directory must be specified by an absolute path name.</p>
<p><i>tablespace_option</i></p>
<p>A tablespace parameter to be set or reset. Currently, the only available parameters are <i>seq_page_cost</i>, <i>random_page_cost</i>, <i>effective_io_concurrency</i> and <i>maintenance_io_concurrency</i>. Setting these values for a particular tablespace will override the planner's usual estimate of the cost of reading pages from tables in that tablespace, and how many concurrent I/Os are issued, as established by the configuration parameters of the same name (see seq_page_cost, random_page_cost, effective_io_concurrency, maintenance_io_concurrency). This may be useful if one tablespace is located on a disk which is faster or slower than the remainder of the I/O subsystem.</p> <h2>NOTES</h2>
<p><b>CREATE TABLESPACE</b> cannot be executed inside a transaction block.</p> <h2>EXAMPLES</h2>
<p>To create a tablespace dbspace at file system location /data/dbs, first create the directory using operating system facilities and set the correct ownership:</p>
 <pre>mkdir /data/dbs
chown postgres:postgres /data/dbs</pre> <p>Then issue the tablespace creation command inside PostgreSQL:</p>
 <pre>CREATE TABLESPACE dbspace LOCATION '/data/dbs';</pre> <p>To create a tablespace owned by a different database user, use a command like this:</p>
 <pre>CREATE TABLESPACE indexspace OWNER genevieve LOCATION '/data/indexes';</pre> <h2>COMPATIBILITY</h2>
<p><b>CREATE TABLESPACE</b> is a PostgreSQL extension.</p> <h2>SEE ALSO</h2>
<p>CREATE DATABASE (<b><a href="/docs/linux/man/7-create_database/">CREATE_DATABASE</a></b>(7)), CREATE TABLE (<b><a href="/docs/linux/man/7-create_table/">CREATE_TABLE</a></b>(7)), CREATE INDEX (<b><a href="/docs/linux/man/7-create_index/">CREATE_INDEX</a></b>(7)), DROP TABLESPACE (<b><a href="/docs/linux/man/7-drop_tablespace/">DROP_TABLESPACE</a></b>(7)), ALTER TABLESPACE (<b><a href="/docs/linux/man/7-alter_tablespace/">ALTER_TABLESPACE</a></b>(7))</p>
