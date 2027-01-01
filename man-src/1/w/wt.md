---

title: "wt(1)"
name: "wt"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wt/"
description: "wtWiredTiger command line utility – WiredTiger includes a command line utility, wt."
---

<p>wtWiredTiger command line utility <br/> - WiredTiger includes a command line utility, wt.</p> <h2>SYNOPSIS</h2>
<pre><code>wt [-LRVv] [-C config] [-E secretkey ] [-h directory] command [command-specific arguments]</code></pre><h2>DESCRIPTION</h2>
<p>The wt tool is a command-line utility that provides access to various pieces of the WiredTiger functionality.</p> <h2>OPTIONS</h2>
<p>There are several global options:</p>
<p><b>-C config</b></p>
<p>Specify configuration strings for the <b>wiredtiger_open</b> function.</p>
<p><b>-E secretkey</b></p>
<p>Specify an encryption secret key for the <b>wiredtiger_open</b> function.</p>
<p><b>-h directory</b></p>
<p>Specify a database home directory.</p>
<p><b>-L</b></p>
<p>Forcibly turn off logging subsystem for debugging purposes.</p>
<p><b>-R</b></p>
<p>Run recovery if the underlying database is configured to do so.</p>
<p><b>-V</b></p>
<p>Display WiredTiger version and exit.</p>
<p><b>-v</b></p>
<p>Set verbose output.</p>
<p>Unless otherwise described by a wt<b> command, the wt</b> tool exits zero on success and non-zero on error.</p>
<p>The wt<b> tool supports several commands. If configured in the underlying database, some commands will run recovery when opening the database. If the user wants to force recovery on any command, use the -R</b> option. In general, commands that modify the database or tables will run recovery by default and commands that only read data will not run recovery.</p> <h2>wt alter</h2>
<p>Alter a table.</p> <h3>Synopsis</h3>
<p>wt [-RVv] [-C config] [-E secretkey ] [-h directory] alter uri configuration ...<b></b></p>
<p>The uri<b> and configuration</b> pairs may be specified to the alter<b> command. These configuration pairs can be used to modify the configuration values from those passed to the </b><b>WT_SESSION::create</b><b> call.</b></p>
<p>The uri<b> part of the configuration pair should match only one of the objects being altered, but may be a prefix of the object being matched. For example, the following two sets of configuration pairs are equivalent in the case of altering a single table named xxx</b>.</p>

<pre>table access_pattern_hint=sequential
table:xxx access_pattern_hint=sequential</pre>
<p>It's an error, however, to specify a matching prefix that matches more than a single object being altered.</p>
<p>Multiple configuration<b> arguments may be specified. For example, the following two sets of configuration pairs are equivalent:</b></p>

<pre>table:xxx access_pattern_hint=random,cache_resident=false
table:xxx access_pattern_hint=random table:xxx cache_resident=false</pre> <h2>wt backup</h2>
<p>Perform a backup of a database or set of data sources.</p>
<p>The backup<b> command performs a backup of the database, copying the underlying files to a specified</b> directory, which can be subsequently opened as a WiredTiger database. See <b>Backups</b> for more information, and <b>File permissions</b> for specifics on the copied file permissions.</p> <h3>Synopsis</h3>
<p>wt [-RVv] [-C config] [-E secretkey ] [-h directory] backup [-t uri] directory<b></b></p> <h3>Options</h3>
<p>The following are command-specific options for the backup<b> command:</b></p>
<p><b>-t uri</b></p>
<p>By default, the backup<b> command does a backup of the entire database; the -t</b> option changes the backup<b> command to do a backup of only the named data sources.</b></p> <h2>wt compact</h2>
<p>Compact a table.</p>
<p>The compact<b> command attempts to rewrite the specified table to consume less disk space.</b></p> <h3>Synopsis</h3>
<p>wt [-RVv] [-C config] [-E secretkey ] [-h directory] compact uri<b></b></p> <h3>Options</h3>
<p>The compact<b> command has no command-specific options.</b></p> <h2>wt create</h2>
<p>Create a table.</p>
<p>The create<b> command creates the specified uri</b> with the specified configuration. It is equivalent to a call to <b>WT_SESSION::create</b> with the specified string arguments.</p> <h3>Synopsis</h3>
<p>wt [-RVv] [-C config] [-E secretkey ] [-h directory] create [-c config] uri<b></b></p> <h3>Options</h3>
<p>The following are command-specific options for the create<b> command:</b></p>
<p><b>-c</b></p>
<p>Include a configuration string to be passed to <b>WT_SESSION::create</b>.</p> <h2>wt drop</h2>
<p>Drop a table.</p>
<p>The drop<b> command drops the specified uri</b>. It is equivalent to a call to <b>WT_SESSION::drop</b> with the 'force' configuration argument.</p> <h3>Synopsis</h3>
<p>wt [-RVv] [-C config] [-E secretkey ] [-h directory] drop uri<b></b></p> <h3>Options</h3>
<p>The drop<b> command has no command-specific options.</b></p> <h2>wt dump</h2>
<p>Export data in a text format.</p>
<p>The dump<b> command outputs the specified table in a portable format which can be re-loaded into a new table using the load</b> command.</p>
<p>See <b>Dump Formats</b> for details of the dump file formats.</p> <h3>Synopsis</h3>
<p>wt [-RVv] [-C config] [-E secretkey ] [-h directory] dump [-jrx] [-c checkpoint] [-f output] uri<b></b></p> <h3>Options</h3>
<p>The following are command-specific options for the dump<b> command:</b></p>
<p><b>-c</b></p>
<p>By default, the dump<b> command opens the most recent version of the data source; the -c</b> option changes the dump<b> command to open the named checkpoint.</b></p>
<p><b>-f</b></p>
<p>By default, the dump<b> command output is written to the standard output; the -f</b> option re-directs the output to the specified file.</p>
<p><b>-j</b></p>
<p>Dump in JSON (JavaScript Object Notation<b>) format.</b></p>
<p><b>-r</b></p>
<p>Dump in reverse order, from largest key to smallest.</p>
<p><b>-x</b></p>
<p>Dump all characters in a hexadecimal encoding (the default is to leave printable characters unencoded).</p> <h2>wt list</h2>
<p>List the tables in the database.</p>
<p>By default, the list<b> command prints out the tables stored in the database. If a URI is specified as an argument, only information about that data source is printed.</b></p> <h3>Synopsis</h3>
<p>wt [-RVv] [-C config] [-E secretkey ] [-h directory] list [-cv] [uri]<b></b></p> <h3>Options</h3>
<p>The following are command-specific options for the list<b> command:</b></p>
<p><b>-c</b></p>
<p>If the -c<b> option is specified, the data source's checkpoints are printed in a human-readable format.</b></p>
<p><b>-v</b></p>
<p>If the -v<b> option is specified, the data source's complete schema table value is printed.</b></p> <h2>wt load</h2>
<p>Load a table from dump output.</p>
<p>The load<b> command reads the standard input for data and loads it into a table, creating the table if it does not yet exist. The data should be the format produced by the dump</b> command; see <b>Dump Formats</b> for details.</p>
<p>By default, if the table already exists, data in the table will be overwritten by the new data (use the -n<b> option to make an attempt to overwrite existing data return an error).</b></p> <h3>Synopsis</h3>
<p>wt [-RVv] [-C config] [-E secretkey ] [-h directory] load [-ajn] [-f input] [-r name] [uri configuration ...]<b></b></p> <h3>Options</h3>
<p>The following are command-specific options for the load<b> command:</b></p>
<p><b>-a</b></p>
<p>If the -a<b> option is specified, record number keys in the input are ignored and the data is appended to the data source and assigned new record number keys. The -a</b> option is only applicable when loading into a column store.</p>
<p><b>-f</b></p>
<p>By default, the load<b> command reads from the standard input; the -f</b> option reads the input from the specified file.</p>
<p><b>-j</b></p>
<p>Load input in the JSON (JavaScript Object Notation<b>) format that was created by the dump -j</b> command.</p>
<p><b>-n</b></p>
<p>By default, input data will overwrite existing data where the key/value pair already exists in the data source; the -n<b> option causes the load</b> command to fail if there's an attempt to overwrite already existing data.</p>
<p><b>-r</b></p>
<p>By default, the load<b> command uses the table name taken from the input; the -r</b> option renames the data source.</p>
<p>Additionally, uri<b> and configuration</b> pairs may be specified to the load<b> command. These configuration pairs can be used to modify the configuration values from the dump header passed to the </b><b>WT_SESSION::create</b><b> call.</b></p>
<p>The uri<b> part of the configuration pair should match only one of the objects being loaded, but may be a prefix of the object being matched. For example, the following two sets of configuration pairs are equivalent in the case of loading a single table named xxx</b>.</p>

<pre>table block_allocation=first
table:xxx block_allocation=first</pre>
<p>It's an error, however, to specify a matching prefix that matches more than a single object being loaded.</p>
<p>Multiple configuration<b> arguments may be specified. For example, the following two sets of configuration pairs are equivalent:</b></p>

<pre>table:xxx block_allocation=first,prefix_compress=false
table:xxx block_allocation=first table:xxx prefix_compress=false</pre> <h2>wt loadtext</h2>
<p>Load text into a table.</p>
<p>The loadtext<b> command reads the standard input for text and loads it into a table. The input data should be printable characters, with newline delimiters for each key or value.</b></p>
<p>The loadtext<b> command does not create the object if it does not yet exist.</b></p>
<p>In the case of inserting values into a column-store table, each value is appended to the table; in the case of inserting values into a row-store table, lines are handled in pairs, where the first line is the key and the second line is the value. If the row-store table already exists, data in the table will be overwritten by the new data.</p> <h3>Synopsis</h3>
<p>wt [-RVv] [-C config] [-E secretkey ] [-h directory] loadtext [-f input] uri<b></b></p> <h3>Options</h3>
<p>The following are command-specific options for the loadtext<b> command:</b></p>
<p><b>-f</b></p>
<p>By default, the loadtext<b> command reads from the standard input; the -f</b> option reads the input from the specified file.</p> <h2>wt printlog</h2>
<p>Display the database log.</p>
<p>The printlog<b> command outputs the database log.</b></p> <h3>Synopsis</h3>
<p>wt [-RVv] [-C config] [-E secretkey ] [-h directory] printlog [-x] [-f output]<b></b></p> <h3>Options</h3>
<p>The following are command-specific options for the printlog<b> command:</b></p>
<p><b>-f</b></p>
<p>By default, the printlog<b> command output is written to the standard output; the -f</b> option re-directs the output to the specified file.</p>
<p><b>-x</b></p>
<p>Keys and value items in the log are printed in hex format in addition to the default string format.</p> <h2>wt read</h2>
<p>Read records from a table.</p>
<p>The read<b> command prints out the records associated with the specified keys from the specified data source. The data source must be configured with string or record number keys and string values.</b></p>
<p>The read<b> command exits non-zero if a specified record is not found.</b></p> <h3>Synopsis</h3>
<p>wt [-RVv] [-C config] [-E secretkey ] [-h directory] read uri key ...<b></b></p> <h3>Options</h3>
<p>The read<b> command has no command-specific options.</b></p> <h2>wt rename</h2>
<p>Rename a table.</p>
<p>The rename<b> command renames the specified table.</b></p> <h3>Synopsis</h3>
<p>wt [-RVv] [-C config] [-E secretkey ] [-h directory] rename uri name<b></b></p> <h3>Options</h3>
<p>The rename<b> command has no command-specific options.</b></p> <h2>wt salvage</h2>
<p>Recover data from a corrupted table.</p>
<p>The salvage<b> command salvages the specified data source, discarding any data that cannot be recovered. Underlying files are re-written in place, overwriting the original file contents.</b></p> <h3>Synopsis</h3>
<p>wt [-RVv] [-C config] [-E secretkey ] [-h directory] salvage [-F] uri<b></b></p> <h3>Options</h3>
<p>The following are command-specific options for the salvage<b> command:</b></p>
<p><b>-F</b></p>
<p>By default, salvage will refuse to salvage tables that fail basic tests (for example, tables that don't appear to be in a WiredTiger format). The -F<b> option forces the salvage of the table, regardless.</b></p> <h2>wt stat</h2>
<p>Display database or data source statistics.</p>
<p>The stat<b> command outputs run-time statistics for the WiredTiger engine, or, if specified, for the URI on the command-line.</b></p> <h3>Synopsis</h3>
<p>wt [-RVv] [-C config] [-E secretkey ] [-h directory] stat [-f] [uri]<b></b></p> <h3>Options</h3>
<p>The following are command-specific options for the stat<b> command:</b></p>
<p><b>-f</b></p>
<p>Include only 'fast' statistics in the output (equivalent to passing statistics=(fast)<b>) to </b><b>WT_SESSION::open_cursor</b><b>.</b></p> <h2>wt truncate</h2>
<p>Truncate a table, removing all data.</p>
<p>The truncate<b> command truncates the specified uri</b>. It is equivalent to a call to <b>WT_SESSION::truncate</b> with no start or stop specified.</p> <h3>Synopsis</h3>
<p>wt [-RVv] [-C config] [-E secretkey ] [-h directory] truncate uri<b></b></p> <h3>Options</h3>
<p>The truncate<b> command has no command-specific options.</b></p> <h2>wt upgrade</h2>
<p>Upgrade a table.</p>
<p>The upgrade<b> command upgrades the specified table, exiting success if the data source is up-to-date, and failure if the data source cannot be upgraded.</b></p> <h3>Synopsis</h3>
<p>wt [-RVv] [-C config] [-E secretkey ] [-h directory] upgrade uri<b></b></p> <h3>Options</h3>
<p>The upgrade<b> command has no command-specific options.</b></p> <h2>wt verify</h2>
<p>Check the structural integrity of a table.</p>
<p>The verify<b> command verifies the specified table, exiting success if the data source is correct, and failure if the data source is corrupted.</b></p> <h3>Synopsis</h3>
<p>wt [-RVv] [-C config] [-E secretkey ] [-h directory] verify uri<b></b></p> <h3>Options</h3>
<p>The verify<b> command has no command-specific options.</b></p> <h2>wt write</h2>
<p>Write records to a table.</p>
<p>The write<b> command stores records into the specified data source. The data source must be configured with string or record number keys and string values.</b></p>
<p>If the write<b> command is called with the -a</b> option, each command-line argument is a single value to be appended to the specified column-store data source. If the write<b> command is not called with the -a</b> option, the command-line arguments are key/value pairs.</p>
<p>Attempting to overwrite an already existing record will fail.</p> <h3>Synopsis</h3>
<p> wt [-RVv] [-C config] [-E secretkey ] [-h directory] write -a uri value ... <br/> wt [-RVv] [-C config] [-E secretkey ] [-h directory] write [-o] uri key value ... <b></b></p> <h3>Options</h3>
<p>The following are command-specific options for the write<b> command:</b></p>
<p><b>-a</b></p>
<p>Append each value as a new record in the data source.</p>
<p><b>-o</b></p>
<p>By default, attempting to overwrite an already existing record will fail. The -o<b> option changes write</b> to overwrite previously existing records.</p>
