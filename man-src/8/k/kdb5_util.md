---
title: "kdb5_util(8)"
name: "kdb5_util"
section: "8"
letter: "k"
url: "/docs/linux/man/8-kdb5_util/"
description: "kdb5_util – Kerberos database maintenance utility"
---

<p>kdb5_util – Kerberos database maintenance utility</p> <h2>SYNOPSIS</h2>
<pre><code>kdb5_util [-r realm] [-d dbname] [-k mkeytype] [-kv mkeyVNO] [-M mkeyname] [-m] [-sf stashfilename] [-P password] [-x db_args] command [command_options]</code></pre><h2>DESCRIPTION</h2>
<p>kdb5_util allows an administrator to perform maintenance procedures on the KDC database. Databases can be created, destroyed, and dumped to or loaded from ASCII files. kdb5_util can create a Kerberos master key stash file or perform live rollover of the master key.</p>
<p>When kdb5_util is run, it attempts to acquire the master key and open the database. However, execution continues regardless of whether or not kdb5_util successfully opens the database, because the database may not exist yet or the stash file may be corrupt.</p>
<p>Note that some KDC database modules may not support all kdb5_util commands.</p> <h2>COMMAND-LINE OPTIONS</h2> <dl> 
<dt><b>-r</b> <i>realm</i></dt> 
<dd>specifies the Kerberos realm of the database.</dd> 
<dt><b>-d</b> <i>dbname</i></dt> 
<dd>specifies the name under which the principal database is stored; by default the database is that listed in <i>kdc.conf</i>. The password policy database and lock files are also derived from this value.</dd> 
<dt><b>-k</b> <i>mkeytype</i></dt> 
<dd>specifies the key type of the master key in the database. The default is given by the <b>master_key_type</b> variable in <i>kdc.conf</i>.</dd> 
<dt><b>-kv</b> <i>mkeyVNO</i></dt> 
<dd>Specifies the version number of the master key in the database; the default is 1. Note that 0 is not allowed.</dd> 
<dt><b>-M</b> <i>mkeyname</i></dt> 
<dd>principal name for the master key in the database. If not specified, the name is determined by the <b>master_key_name</b> variable in <i>kdc.conf</i>.</dd> 
<dt><b>-m</b></dt> 
<dd>specifies that the master database password should be read from the keyboard rather than fetched from a file on disk.</dd> 
<dt><b>-sf</b> <i>stash_file</i></dt> 
<dd>specifies the stash filename of the master database password. If not specified, the filename is determined by the <b>key_stash_file</b> variable in <i>kdc.conf</i>.</dd> 
<dt><b>-P</b> <i>password</i></dt> 
<dd>specifies the master database password. Using this option may expose the password to other users on the system via the process list.</dd> 
<dt><b>-x</b> <i>db_args</i></dt> 
<dd>specifies database-specific options. See <i>kadmin</i> for supported options.</dd>
</dl><h2>COMMANDS</h2> <h3>create</h3> <p><b>create</b> [<b>-s</b>]</p><p>Creates a new database. If the <b>-s</b> option is specified, the stash file is also created. This command fails if the database already exists. If the command is successful, the database is opened just as if it had already existed when the program was first run.</p> <h3>destroy</h3> <p><b>destroy</b> [<b>-f</b>]</p><p>Destroys the database, first overwriting the disk sectors and then unlinking the files, after prompting the user for confirmation. With the <b>-f</b> argument, does not prompt the user.</p> <h3>stash</h3> <p><b>stash</b> [<b>-f</b> <i>keyfile</i>]</p><p>Stores the master principal's keys in a stash file. The <b>-f</b> argument can be used to override the <i>keyfile</i> specified in <i>kdc.conf</i>.</p> <h3>dump</h3> <p><b>dump</b> [<b>-b7</b>|<b>-r13</b>|<b>-r18</b>] [<b>-verbose</b>] [<b>-mkey_convert</b>] [<b>-new_mkey_file</b> <i>mkey_file</i>] [<b>-rev</b>] [<b>-recurse</b>] [<i>filename</i> [<i>principals</i>...]]</p><p>Dumps the current Kerberos and KADM5 database into an ASCII file. By default, the database is dumped in current format, &quot;kdb5_util load_dump version 7&quot;. If filename is not specified, or is the string &quot;-&quot;, the dump is sent to standard output. Options:</p> <dl> 
<dt><b>-b7</b></dt> 
<dd>causes the dump to be in the Kerberos 5 Beta 7 format (&quot;kdb5_util load_dump version 4&quot;). This was the dump format produced on releases prior to 1.2.2.</dd> 
<dt><b>-r13</b></dt> 
<dd>causes the dump to be in the Kerberos 5 1.3 format (&quot;kdb5_util load_dump version 5&quot;). This was the dump format produced on releases prior to 1.8.</dd> 
<dt><b>-r18</b></dt> 
<dd>causes the dump to be in the Kerberos 5 1.8 format (&quot;kdb5_util load_dump version 6&quot;). This was the dump format produced on releases prior to 1.11.</dd> 
<dt><b>-verbose</b></dt> 
<dd>causes the name of each principal and policy to be printed as it is dumped.</dd> 
<dt><b>-mkey_convert</b></dt> 
<dd>prompts for a new master key. This new master key will be used to re-encrypt principal key data in the dumpfile. The principal keys themselves will not be changed.</dd> 
<dt><b>-new_mkey_file</b> <i>mkey_file</i></dt> 
<dd>the filename of a stash file. The master key in this stash file will be used to re-encrypt the key data in the dumpfile. The key data in the database will not be changed.</dd> 
<dt><b>-rev</b></dt> 
<dd>dumps in reverse order. This may recover principals that do not dump normally, in cases where database corruption has occurred.</dd> 
<dt><b>-recurse</b></dt> 
<dd>causes the dump to walk the database recursively (btree only). This may recover principals that do not dump normally, in cases where database corruption has occurred. In cases of such corruption, this option will probably retrieve more principals than the <b>-rev</b> option will. <p>Changed in version 1.15: Release 1.15 restored the functionality of the <b>-recurse</b> option.</p>  <p>Changed in version 1.5: The <b>-recurse</b> option ceased working until release 1.15, doing a normal dump instead of a recursive traversal.</p>  </dd>
</dl><h3>load</h3> <p><b>load</b> [<b>-b7</b>|<b>-r13</b>|<b>-r18</b>] [<b>-hash</b>] [<b>-verbose</b>] [<b>-update</b>] <i>filename</i></p><p>Loads a database dump from the named file into the named database. If no option is given to determine the format of the dump file, the format is detected automatically and handled as appropriate. Unless the <b>-update</b> option is given, <b>load</b> creates a new database containing only the data in the dump file, overwriting the contents of any previously existing database. Note that when using the LDAP KDC database module, the <b>-update</b> flag is required.</p>
<p>Options:</p> <dl> 
<dt><b>-b7</b></dt> 
<dd>requires the database to be in the Kerberos 5 Beta 7 format (&quot;kdb5_util load_dump version 4&quot;). This was the dump format produced on releases prior to 1.2.2.</dd> 
<dt><b>-r13</b></dt> 
<dd>requires the database to be in Kerberos 5 1.3 format (&quot;kdb5_util load_dump version 5&quot;). This was the dump format produced on releases prior to 1.8.</dd> 
<dt><b>-r18</b></dt> 
<dd>requires the database to be in Kerberos 5 1.8 format (&quot;kdb5_util load_dump version 6&quot;). This was the dump format produced on releases prior to 1.11.</dd> 
<dt><b>-hash</b></dt> 
<dd>stores the database in hash format, if using the DB2 database type. If this option is not specified, the database will be stored in btree format. This option is not recommended, as databases stored in hash format are known to corrupt data and lose principals.</dd> 
<dt><b>-verbose</b></dt> 
<dd>causes the name of each principal and policy to be printed as it is dumped.</dd> 
<dt><b>-update</b></dt> 
<dd>records from the dump file are added to or updated in the existing database. Otherwise, a new database is created containing only what is in the dump file and the old one destroyed upon successful completion.</dd>
</dl><h3>ark</h3> <p><b>ark</b> [<b>-e</b> <i>enc</i>:<i>salt</i>,...] <i>principal</i></p><p>Adds new random keys to <i>principal</i> at the next available key version number. Keys for the current highest key version number will be preserved. The <b>-e</b> option specifies the list of encryption and salt types to be used for the new keys.</p> <h3>add_mkey</h3> <p><b>add_mkey</b> [<b>-e</b> <i>etype</i>] [<b>-s</b>]</p><p>Adds a new master key to the master key principal, but does not mark it as active. Existing master keys will remain. The <b>-e</b> option specifies the encryption type of the new master key; see <i>Encryption types</i> in <i>kdc.conf</i> for a list of possible values. The <b>-s</b> option stashes the new master key in the stash file, which will be created if it doesn't already exist.</p>
<p>After a new master key is added, it should be propagated to replica servers via a manual or periodic invocation of <i>kprop</i>. Then, the stash files on the replica servers should be updated with the kdb5_util <b>stash</b> command. Once those steps are complete, the key is ready to be marked active with the kdb5_util <b>use_mkey</b> command.</p> <h3>use_mkey</h3> <p><b>use_mkey</b> <i>mkeyVNO</i> [<i>time</i>]</p><p>Sets the activation time of the master key specified by <i>mkeyVNO</i>. Once a master key becomes active, it will be used to encrypt newly created principal keys. If no <i>time</i> argument is given, the current time is used, causing the specified master key version to become active immediately. The format for <i>time</i> is <i>getdate time</i> string.</p>
<p>After a new master key becomes active, the kdb5_util <b>update_princ_encryption</b> command can be used to update all principal keys to be encrypted in the new master key.</p> <h3>list_mkeys</h3> <p><b>list_mkeys</b></p><p>List all master keys, from most recent to earliest, in the master key principal. The output will show the kvno, enctype, and salt type for each mkey, similar to the output of <i>kadmin</i> <b>getprinc</b>. A <b>*</b> following an mkey denotes the currently active master key.</p> <h3>purge_mkeys</h3> <p><b>purge_mkeys</b> [<b>-f</b>] [<b>-n</b>] [<b>-v</b>]</p><p>Delete master keys from the master key principal that are not used to protect any principals. This command can be used to remove old master keys all principal keys are protected by a newer master key.</p> <dl> 
<dt><b>-f</b></dt> 
<dd>does not prompt for confirmation.</dd> 
<dt><b>-n</b></dt> 
<dd>performs a dry run, showing master keys that would be purged, but not actually purging any keys.</dd> 
<dt><b>-v</b></dt> 
<dd>gives more verbose output.</dd>
</dl><h3>update_princ_encryption</h3> <p><b>update_princ_encryption</b> [<b>-f</b>] [<b>-n</b>] [<b>-v</b>] [<i>princ-pattern</i>]</p><p>Update all principal records (or only those matching the <i>princ-pattern</i> glob pattern) to re-encrypt the key data using the active database master key, if they are encrypted using a different version, and give a count at the end of the number of principals updated. If the <b>-f</b> option is not given, ask for confirmation before starting to make changes. The <b>-v</b> option causes each principal processed to be listed, with an indication as to whether it needed updating or not. The <b>-n</b> option performs a dry run, only showing the actions which would have been taken.</p> <h3>tabdump</h3> <p><b>tabdump</b> [<b>-H</b>] [<b>-c</b>] [<b>-e</b>] [<b>-n</b>] [<b>-o</b> <i>outfile</i>] <i>dumptype</i></p><p>Dump selected fields of the database in a tabular format suitable for reporting (e.g., using traditional Unix text processing tools) or importing into relational databases. The data format is tab-separated (default), or optionally comma-separated (CSV), with a fixed number of columns. The output begins with a header line containing field names, unless suppression is requested using the <b>-H</b> option.</p>
<p>The <i>dumptype</i> parameter specifies the name of an output table (see below).</p>
<p>Options:</p> <dl> 
<dt><b>-H</b></dt> 
<dd>suppress writing the field names in a header line</dd> 
<dt><b>-c</b></dt> 
<dd>use comma separated values (CSV) format, with minimal quoting, instead of the default tab-separated (unquoted, unescaped) format</dd> 
<dt><b>-e</b></dt> 
<dd>write empty hexadecimal string fields as empty fields instead of as &quot;-1&quot;.</dd> 
<dt><b>-n</b></dt> 
<dd>produce numeric output for fields that normally have symbolic output, such as enctypes and flag names. Also requests output of time stamps as decimal POSIX time_t values.</dd> 
<dt><b>-o</b> <i>outfile</i></dt> 
<dd>write the dump to the specified output file instead of to standard output</dd>
</dl><p>Dump types:</p> <dl> 
<dt><b>alias</b></dt> 
<dd>principal alias information</dd>
</dl> <dl> 
<dt><b>aliasname</b></dt> 
<dd>the name of the alias</dd> 
<dt><b>targetname</b></dt> 
<dd>the target of the alias</dd>
</dl>
<dl> 
<dt><b>keydata</b></dt> 
<dd>principal encryption key information, including actual key data (which is still encrypted in the master key)</dd>
</dl> <dl> 
<dt><b>name</b></dt> 
<dd>principal name</dd> 
<dt><b>keyindex</b></dt> 
<dd>index of this key in the principal's key list</dd> 
<dt><b>kvno</b></dt> 
<dd>key version number</dd> 
<dt><b>enctype</b></dt> 
<dd>encryption type</dd> 
<dt><b>key</b></dt> 
<dd>key data as a hexadecimal string</dd> 
<dt><b>salttype</b></dt> 
<dd>salt type</dd> 
<dt><b>salt</b></dt> 
<dd>salt data as a hexadecimal string</dd>
</dl>
<dl> 
<dt><b>keyinfo</b></dt> 
<dd>principal encryption key information (as in <b>keydata</b> above), excluding actual key data</dd> 
<dt><b>princ_flags</b></dt> 
<dd>principal boolean attributes. Flag names print as hexadecimal numbers if the <b>-n</b> option is specified, and all flag positions are printed regardless of whether or not they are set. If <b>-n</b> is not specified, print all known flag names for each principal, but only print hexadecimal flag names if the corresponding flag is set.</dd>
</dl> <dl> 
<dt><b>name</b></dt> 
<dd>principal name</dd> 
<dt><b>flag</b></dt> 
<dd>flag name</dd> 
<dt><b>value</b></dt> 
<dd>boolean value (0 for clear, or 1 for set)</dd>
</dl>
<dl> 
<dt><b>princ_lockout</b></dt> 
<dd>state information used for tracking repeated password failures</dd>
</dl> <dl> 
<dt><b>name</b></dt> 
<dd>principal name</dd> 
<dt><b>last_success</b></dt> 
<dd>time stamp of most recent successful authentication</dd> 
<dt><b>last_failed</b></dt> 
<dd>time stamp of most recent failed authentication</dd> 
<dt><b>fail_count</b></dt> 
<dd>count of failed attempts</dd>
</dl>
<dl> 
<dt><b>princ_meta</b></dt> 
<dd>principal metadata</dd>
</dl> <dl> 
<dt><b>name</b></dt> 
<dd>principal name</dd> 
<dt><b>modby</b></dt> 
<dd>name of last principal to modify this principal</dd> 
<dt><b>modtime</b></dt> 
<dd>timestamp of last modification</dd> 
<dt><b>lastpwd</b></dt> 
<dd>timestamp of last password change</dd> 
<dt><b>policy</b></dt> 
<dd>policy object name</dd> 
<dt><b>mkvno</b></dt> 
<dd>key version number of the master key that encrypts this principal's key data</dd> 
<dt><b>hist_kvno</b></dt> 
<dd>key version number of the history key that encrypts the key history data for this principal</dd>
</dl>
<dl> 
<dt><b>princ_stringattrs</b></dt> 
<dd>string attributes (key/value pairs)</dd>
</dl> <dl> 
<dt><b>name</b></dt> 
<dd>principal name</dd> 
<dt><b>key</b></dt> 
<dd>attribute name</dd> 
<dt><b>value</b></dt> 
<dd>attribute value</dd>
</dl>
<dl> 
<dt><b>princ_tktpolicy</b></dt> 
<dd>per-principal ticket policy data, including maximum ticket lifetimes</dd>
</dl> <dl> 
<dt><b>name</b></dt> 
<dd>principal name</dd> 
<dt><b>expiration</b></dt> 
<dd>principal expiration date</dd> 
<dt><b>pw_expiration</b></dt> 
<dd>password expiration date</dd> 
<dt><b>max_life</b></dt> 
<dd>maximum ticket lifetime</dd> 
<dt><b>max_renew_life</b></dt> 
<dd>maximum renewable ticket lifetime</dd>
</dl>
<p>Examples:</p> 
<pre>$ kdb5_util tabdump -o keyinfo.txt keyinfo
$ cat keyinfo.txt
name        keyindex        kvno    enctype salttype        salt
K/M@EXAMPLE.COM     0       1       aes256-cts-hmac-sha384-192      normal  -1
foo@EXAMPLE.COM     0       1       aes128-cts-hmac-sha1-96 normal  -1
bar@EXAMPLE.COM     0       1       aes128-cts-hmac-sha1-96 normal  -1
$ sqlite3
sqlite&gt; .mode tabs
sqlite&gt; .import keyinfo.txt keyinfo
sqlite&gt; select * from keyinfo where enctype like 'aes256-%';
K/M@EXAMPLE.COM     1       1       aes256-cts-hmac-sha384-192      normal  -1
sqlite&gt; .quit
$ awk -F'\t' '$4 ~ /aes256-/ { print }' keyinfo.txt
K/M@EXAMPLE.COM     1       1       aes256-cts-hmac-sha384-192      normal  -1
</pre>
<h2>ENVIRONMENT</h2>
<p>See <i>kerberos</i> for a description of Kerberos environment variables.</p> <h2>SEE ALSO</h2>
<p><i>kadmin</i>, <i>kerberos</i></p> <h2>AUTHOR</h2>
<p>MIT</p> <h2>COPYRIGHT</h2>
<p>1985-2025, MIT</p>
