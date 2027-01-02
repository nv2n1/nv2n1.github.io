---
title: "eoutil(1)"
name: "eoutil"
section: "1"
letter: "e"
url: "/docs/linux/man/1-eoutil/"
description: "eoutil – Command line utility to perform database and EOF oriented tasks."
---

<p>eoutil – Command line utility to perform database and EOF oriented tasks.</p> <h2>SYNOPSIS</h2>
<pre><code>eoutil command [command\-options]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page describes briefly the <i>eoutil</i> command.</p>
<p><i>eoutil</i> is a command line utility that performs database and Enterprise Objects Framework-related tasks. It allows one to connect to data sources, dump data from them or modify model features.</p>
<p><i>eoutil </i>supports the following commands, with the corresponding command-options:</p>
<dl> 
<dt>•</dt> 
<dd><i>dump &lt;model&gt; [\-source &lt;source&gt;</i> <i>[sourcefile]] \-dest &lt;dest&gt; [destfile] [\-schemaCreate</i> <i>&lt;options&gt;] [\-schemaDrop &lt;options&gt;] [\-postI\ nstall]</i> <i>[\-force] [\-connDict &lt;connection dictionary&gt;] [\-entities</i> <i>&lt;entities&gt;] [\-excludedEntities &lt;entities&gt;] [\-modelGroup</i> <i>&lt;modelGroup&gt;] [\-ascii]</i> <p>This command reads data from &lt;source&gt; and dumps it to &lt;dest&gt;. The dump may include bits of DML that create bits of database schema. The \-source flag is optional if only schema is to be created (i.e. no data is being dumped). The following is a list of possible values for each of the arguments in the command:</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><i>model</i> -- must be the name of an eomodel or eomodeld file</dd> 
<dt>•</dt> 
<dd><i>source</i> -- 'plist' (read from stdin unless source file is specified) or 'database' (uses model to connect)</dd> 
<dt>•</dt> 
<dd><i>sourcefile</i> -- name of file to read plist from</dd> 
<dt>•</dt> 
<dd><i>dest</i> -- 'plist' or 'script' (both are written to stdout unless destfile is specified) or 'database' (uses model to connect)</dd> 
<dt>•</dt> 
<dd><i>destfile</i> -- name of file to write plist or script</dd> 
<dt>•</dt> 
<dd><i>options</i> -- 'database', 'tables', 'primaryKeySupport', 'primaryKeyConstraints' or 'foreignKeyConstraints'</dd> 
<dt>•</dt> 
<dd><i>postInstall</i> -- looks in the userInfo dictionary for an array of SQL strings to process after any schema creation and data dumping is done</dd> 
<dt>•</dt> 
<dd><i>force</i> -- Do not quit processing after database error</dd> 
<dt>•</dt> 
<dd><i>connDict</i> -- A substitute connection dictionary</dd> 
<dt>•</dt> 
<dd><i>entities</i> -- a subset of the entities in the model (all are used by default)</dd> 
<dt>•</dt> 
<dd><i>excludedEntities</i> -- a subset of the entities in the model which shall not be used (all are used by default)</dd> 
<dt>•</dt> 
<dd><i>modelGroup</i> -- A list of models to create a model group. (Allows you to use models not in a framework. Model names must be absolute paths.)</dd> 
<dt>•</dt> 
<dd><i>ascii</i> -- Convert all non-ASCII characters to their nearest ASCII equivalents.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><i>convert &lt;model&gt; &lt;adaptorName&gt;</i> <i>&lt;connectionDictionary&gt; &lt;outFileName&gt;</i> <p>This command converts the type mapping in a model for the data source specified by the connection dictionary URL. The connection dictionary in the new model is set to connectionDictionary.</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><i>model</i> -- must be the name of an eomodel or eomodeld file</dd> 
<dt>•</dt> 
<dd><i>adaptorName</i> -- PostgreSQL, FlatFile, etc.</dd> 
<dt>•</dt> 
<dd><i>connectionDictionary</i> -- string in property list format representing a dictionary, specifying the database name for the data source (required) and username and password (if required by that data source).</dd> 
<dt>•</dt> 
<dd><i>outFileName</i> -- the name of a directory to write the converted model</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><i>connect (&lt;model&gt; | (&lt;adaptorName&gt;</i> <i>&lt;connectionDictionary&gt;))</i> <p>This command attempts to connect to a data source using the adaptor named adaptorName with connectionDictionary, or using the connection dictionary in model. It returns an exit status of 0 if successful and 1 otherwise. This is primarily useful for scripts.</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><i>model</i> -- must be the name of an eomodel or eomodeld file</dd> 
<dt>•</dt> 
<dd><i>adaptorName</i> -- PostgreSQL, FlatFile, etc.</dd> 
<dt>•</dt> 
<dd><i>connectionDictionary</i> -- string in property list format representing a dictionary, specifying the database name for the data source (required) and username and password (if required by that data source).</dd>
</dl> <h2>EXAMPLES</h2>
<p># eoutil dump Movies.eomodeld \-source plist \-dest database \-schemaCreate tables primaryKeySupport foreignKeyConstraints &lt; MovieData.plist</p>
<p>Creates the tables in the database, reads data in plist format from,stdin stores the data in the database listed in the connection dictionary of model, creates primary key support in the database, and creates foreign key constraints corresponding to the relationship definitions.</p>
<p># eoutil convert Movies.eomodeld PostgreSQL '{ databaseName = test; hostName = localhost; userName = postgres; password = postgres; }' M.eomodeld</p>
<p>Converts types in Movies.eomodeld file to PostgreSQL types and writes the converted model to ./M.eomodel</p>
<p># eoutil connect PostgreSQL '{ databaseName = test; hostName = localhost; userName = postgres; password = postgres; }'</p>
<p>Attempts to connect to a PostgreSQL database on host localhost.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-gnustep/">GNUstep</a></b>(7).</p> <h2>AUTHOR</h2>
<p>eoutil was written by Stephane Corthesy &lt;stephane@sente.ch&gt;.</p>
<p>This manual page was written by Federico Giménez Nieto &lt;fgimenez@coit.es&gt; for the Debian project (but may be used by others).</p>
