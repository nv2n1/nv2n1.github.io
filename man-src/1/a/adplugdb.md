---

title: "adplugdb(1)"
name: "adplugdb"
section: "1"
letter: "a"
url: "/docs/linux/man/1-adplugdb/"
description: "adplugdb – AdPlug database maintenance utility"
---

<p>adplugdb – AdPlug database maintenance utility</p> <h2>SYNOPSIS</h2>
<pre><code>adplugdb [OPTION]... COMMAND [ARGUMENT]...</code></pre><h2>DESCRIPTION</h2>
<p><b>adplugdb</b> maintains database files in AdPlug database format. It can <b>add</b>, <b>list</b> and <b>remove</b> records within a central database, or <b>merge</b> a set of databases together into one single database.</p>
<p><b>adplugdb</b> always operates on a central database file. The location of this database file is determined by first checking if the user has a home directory. If a home directory is present, the database file will be located in <b>~/.adplug/adplug.db</b>. If a home directory is not present, a database file <b>adplug.db</b> will be looked for in the current working directory.</p>
<p>A system-wide database file can be used instead, by specifying the <b>-s</b> commandline option. The system-wide database file is located in <b>/usr/com/adplug/adplug.db</b> and may only be manipulated as the superuser. An arbitrary database file might be used as well, by specifying the <b>-d</b> commandline parameter. Only one database file may be manipulated at a time.</p> <h2>EXIT STATUS</h2>
<p><b>adplugdb</b> returns with a successful exit status (<b>0</b> on most systems) on successful operation. An unsuccessful exit status (<b>1</b> on most systems) is returned otherwise.</p> <h2>COMMANDS</h2>
<p>Commands control the main operation mode of <b>adplugdb</b>. Commands can have a number of arguments. Only one command may be specified at a time.</p>
<dl> 
<dt><b>add</b></dt> 
<dd>This command takes a list of filenames, separated by spaces, as arguments. Each file is examined and a record is added to the database if the file is supported by AdPlug. By default, the record will be of type <b>Plain</b>, unless the <b>-t</b> commandline option is specified (see below). The default comment entry is the specified filename. If a record for a file is already in the database, it will be replaced by the new record.</dd> 
<dt><b>list</b></dt> 
<dd>This command takes an optional list of filenames or keys, separated by spaces, as arguments. Each file is examined and the corresponding record is looked up from the database and displayed on <b>stdout</b>, in a human-readable form. If no arguments are given, all records from the database are displayed.</dd> 
<dt><b>remove</b></dt> 
<dd>This command takes a list of filenames or keys, separated by spaces, as arguments. Each file is examined and the corresponding record is removed from the database.</dd> 
<dt><b>merge</b></dt> 
<dd>This command takes a list of database filenames, separated by spaces, as arguments. Each database file is loaded and the contents are merged and written to the central database file. The database files are processed in the order they are specified on the commandline. Records from databases that were specified earlier take precedence over records from databases that were specified later. Records from the central database take precedence over all other records. This means that only additional records from the other databases will be added to the central database and if a record is found that is not already in the central database, the version from the earliest specified database that contains this record will be taken. In no way will records ever be overwritten in the central database.</dd>
</dl> <h2>OPTIONS</h2>
<p>The order of the option commandline parameters is not important.</p> <h3>Database options:</h3>
<dl> 
<dt><b>-d &lt;file&gt;</b></dt> 
<dd>Specify an arbitrary file to use as the central database.</dd> 
<dt><b>-s</b></dt> 
<dd>Use the system-wide database file as the central database. This option is only present if <b>adplugdb</b> was compiled with system-wide database file support.</dd> 
<dt><b>-t &lt;type&gt;</b></dt> 
<dd>Specify a record type to be used as the type for all newly added records. Each record needs a special type to be useful to AdPlug's players. The commandline help, displayed using the <b>-h</b> commandline option, presents a list of types that may be specified.</dd> 
<dt><b>-c</b></dt> 
<dd>Prompt for record comment. If this option is given, the user will be prompted and asked for each newly added record's comment.</dd> 
<dt><b>-k</b></dt> 
<dd>Specify keys instead of filenames. If this option is given, all command arguments that normally are filenames are expected to be record keys instead. Each record in the database has a unique identifying key, generated from the corresponding file's contents. To manipulate a record entry, you either must have the exact same file and specify its name, or you specify the record's key, using this option. Keys are specified the same way they are displayed using the <b>list</b> command, as CRC16:CRC32 value in hexadecimal format.</dd>
</dl> <h3>Generic options:</h3>
<dl> 
<dt><b>-q, --quiet</b></dt> 
<dd>Be more quiet.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Be more verbose.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of commandline commands, arguments and options.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Show version and author information of the program.</dd>
</dl> <h2>AUTHOR</h2>
<p>Simon Peter &lt;dn.tlp@gmx.net&gt;</p>
