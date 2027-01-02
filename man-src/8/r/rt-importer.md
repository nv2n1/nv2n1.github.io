---
title: "rt-importer(8)"
name: "rt-importer"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rt-importer/"
description: "rt-importer – Import a serialized RT database on top of the current one"
---

<p>rt-importer – Import a serialized RT database on top of the current one</p> <h2>SYNOPSIS</h2>
<pre><code>    rt-importer path/to/export/directory</code></pre><p>This script is used to import the contents of a dump created by "rt-serializer". It will create all of the objects in the dump in the current database; this may include users, queues, and tickets.</p><p>It is possible to stop the import process with ^C; it can be later resumed by re-running the importer.</p><p>Certain records (notably queues and groups) will have their original Organization name prepended to them on import. This is primarily to avoid duplicate names (for example importing a General queue into an RT that already has one would otherwise cause a name collision error). If you are confident you won't have any name collisions in queues or groups, you may suppress this behavior by passing the --exclude-organization flag to "rt-importer".</p><h3>OPTIONS</h3><dl> 
<dt><b>--list</b></dt> 
<dd>Print a summary of the data contained in the dump.</dd> 
<dt><b>--quiet</b></dt> 
<dd>Suppresses the display of progress bars during an import. This option is implied when the output isn't going directly to a terminal.</dd> 
<dt><b>--originalid</b> <i>cfname</i></dt> 
<dd>Places the original ticket organization and ID into a global custom field with the given name. If no global ticket custom field with that name is found in the current database, it will create one.</dd> 
<dt><b>--exclude-organization</b></dt> 
<dd>Ordinarily certain records (groups, queues, the <b>--originalid</b> custom field) include the organization name of the original RT instance. Use this option to suppress that behavior and use the original name directly.</dd> 
<dt><b>--ask</b></dt> 
<dd>Prompt for action when an error occurs inserting a record into the database. This can often happen when importing data from very old RTs where some attachments (usually spam) contain invalid UTF-8. <p>The importer will pause and ask if you want to ignore the error and continue on or abort (potentially to restart later). Ignoring errors will result in missing records in the database, which may cause database integrity problems later. If you ignored any errors, you should run &quot;rt-validator&quot; after import.</p> </dd> 
<dt><b>--ignore-errors</b></dt> 
<dd>Ignore all record creation errors and continue on when importing. This is equivalent to running with &quot;--ask&quot; and manually typing &quot;ignore&quot; at every prompt. You should always run &quot;rt-validator&quot; after importing with errors ignored. <p><b>This option can be dangerous and leave you with a broken RT!</b></p> </dd> 
<dt><b>--dump</b> <i>class</i>[,<i>class</i>]</dt> 
<dd>Prints Data::Dumper representations of the objects of type <i>class</i> in the serialized data. This is mostly useful for debugging. <p>Works only in conjunction with &quot;--list&quot;.</p> </dd> 
<dt><b>--no-auto-commit</b></dt> 
<dd>Don't auto commit to database. When this flag is used, it will commit only once for each data file. This could boost performance in some cases.</dd> 
<dt><b>--batch-user-principals</b> <i>NUMBER</i> =item <b>--batch-group-principals</b> <i>NUMBER</i></dt> 
<dd>The number of user/group principals to create in batch beforehand. Default is 0. This is to improve performance for not-cloned serialized data of big instances, usually you don't need to specify this.</dd> 
<dt><b>--batch-size</b> <i>BATCH_SIZE</i></dt> 
<dd>Create objects in batch. Default is 0, meaning batch processing is not enabled. This is for data serialized with &quot;--clone&quot; or &quot;--all&quot;. For cloned serialized data, each batch processing will also take place in a separate child process.</dd> 
<dt><b>--max-processes</b> <i>MAX_PROCESSES</i></dt> 
<dd>The number of max allowed child processes for batch processing. Default is 10. This is for cloned serialized data only.</dd>
</dl><h2>CLONED DATA</h2>
<p>Some dumps may have been taken as complete clones of the RT system, which are only suitable for inserting into a schema with no data in it. You can setup the required database state for the receiving RT instance by running:</p>

<pre>    /usr/sbin/rt-setup-database --action create,schema,acl --prompt-for-dba-password
</pre>
<p>The normal &quot;make initdb&quot; step will <b>not</b> work because it also inserts core system data.</p>
