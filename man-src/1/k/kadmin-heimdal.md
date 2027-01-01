---
title: "kadmin.heimdal(1)"
name: "kadmin-heimdal"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kadmin-heimdal/"
description: "kadmin – Kerberos administration utility"
---

<p><code>kadmin</code> – Kerberos administration utility</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>kadmin</code></td> <td>[<code>-p</code> <var>string</var> | <code>--principal=</code><var>string</var>] [<code>-K</code> <var>string</var> | <code>--keytab=</code><var>string</var>] [<code>-c</code> <var>file</var> | <code>--config-file=</code><var>file</var>] [<code>-k</code> <var>file</var> | <code>--key-file=</code><var>file</var>] [<code>-r</code> <var>realm</var> | <code>--realm=</code><var>realm</var>] [<code>-a</code> <var>host</var> | <code>--admin-server=</code><var>host</var>] [<code>-s</code> <var>port number</var> | <code>--server-port=</code><var>port number</var>] [<code>-l</code> | <code>--local</code>] [<code>-h</code> | <code>--help</code>] [<code>-v</code> | <code>--version</code>] [<var>command</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>kadmin</code> program is used to make modifications to the Kerberos database, either remotely via the <a href="/docs/linux/man/8-kadmind/">kadmind</a>(8) daemon, or locally (with the <code>-l</code> option).</p>
<p>Supported options:</p>
<dl> 
<dt><code>-p</code> <var>string</var>, <code>--principal=</code><var>string</var></dt> 
<dd>principal to authenticate as</dd> 
<dt><code>-K</code> <var>string</var>, <code>--keytab=</code><var>string</var></dt> 
<dd>keytab for authentication principal</dd> 
<dt><code>-c</code> <var>file</var>, <code>--config-file=</code><var>file</var></dt> 
<dd>location of config file</dd> 
<dt><code>-k</code> <var>file</var>, <code>--key-file=</code><var>file</var></dt> 
<dd>location of master key file</dd> 
<dt><code>-r</code> <var>realm</var>, <code>--realm=</code><var>realm</var></dt> 
<dd>realm to use</dd> 
<dt><code>-a</code> <var>host</var>, <code>--admin-server=</code><var>host</var></dt> 
<dd>server to contact</dd> 
<dt><code>-s</code> <var>port number</var>, <code>--server-port=</code><var>port number</var></dt> 
<dd>port to use</dd> 
<dt><code>-l</code>, <code>--local</code></dt> 
<dd>local admin mode</dd>
</dl>
<p>If no <var>command</var> is given on the command line, <code>kadmin</code> will prompt for commands to process. Some of the commands that take one or more principals as argument (<code>delete</code>, <code>ext_keytab</code>, <code>get</code>, <code>modify</code>, and <code>passwd</code>) will accept a glob style wildcard, and perform the operation on all matching principals.</p>
<p>Commands include:</p>
<p><code>add</code> [<code>-r</code> | <code>--random-key</code>] [<code>--random-password</code>] [<code>-p</code> <var>string</var> | <code>--password=</code><var>string</var>] [<code>--key=</code><var>string</var>] [<code>--max-ticket-life=</code><var>lifetime</var>] [<code>--max-renewable-life=</code><var>lifetime</var>] [<code>--attributes=</code><var>attributes</var>] [<code>--expiration-time=</code><var>time</var>] [<code>--pw-expiration-time=</code><var>time</var>] [<code>--policy=</code><var>policy-name</var>] <var>principal...</var></p>
<p>Adds a new principal to the database. The options not passed on the command line will be promped for. The only policy supported by Heimdal servers is ‘<code>default</code>’.</p>
<p><code>add_enctype</code> [<code>-r</code> | <code>--random-key</code>] <var>principal enctypes...</var></p>
<p>Adds a new encryption type to the principal, only random key are supported.</p>
<p><code>delete</code> <var>principal...</var></p>
<p>Removes a principal.</p>
<p><code>del_enctype</code> <var>principal enctypes...</var></p>
<p>Removes some enctypes from a principal; this can be useful if the service belonging to the principal is known to not handle certain enctypes.</p>
<p><code>ext_keytab</code> [<code>-k</code> <var>string</var> | <code>--keytab=</code><var>string</var>] <var>principal...</var></p>
<p>Creates a keytab with the keys of the specified principals. Requires get-keys rights, otherwise the principal's keys are changed and saved in the keytab.</p>
<p><code>get</code> [<code>-l</code> | <code>--long</code>] [<code>-s</code> | <code>--short</code>] [<code>-t</code> | <code>--terse</code>] [<code>-o</code> <var>string</var> | <code>--column-info=</code><var>string</var>] <var>principal...</var></p>
<p>Lists the matching principals, short prints the result as a table, while long format produces a more verbose output. Which columns to print can be selected with the <code>-o</code> option. The argument is a comma separated list of column names optionally appended with an equal sign (‘=’) and a column header. Which columns are printed by default differ slightly between short and long output.</p><p>The default terse output format is similar to <code>-s</code> <code>-o</code> <var>principal=</var>, just printing the names of matched principals.</p>
<p>Possible column names include: <code>principal</code>, <code>princ_expire_time</code>, <code>pw_expiration</code>, <code>last_pwd_change</code>, <code>max_life</code>, <code>max_rlife</code>, <code>mod_time</code>, <code>mod_name</code>, <code>attributes</code>, <code>kvno</code>, <code>mkvno</code>, <code>last_success</code>, <code>last_failed</code>, <code>fail_auth_count</code>, <code>policy</code>, and <code>keytypes</code>.</p> <p><code>modify</code> [<code>-a</code> <var>attributes</var> | <code>--attributes=</code><var>attributes</var>] [<code>--max-ticket-life=</code><var>lifetime</var>] [<code>--max-renewable-life=</code><var>lifetime</var>] [<code>--expiration-time=</code><var>time</var>] [<code>--pw-expiration-time=</code><var>time</var>] [<code>--kvno=</code><var>number</var>] [<code>--policy=</code><var>policy-name</var>] <var>principal...</var></p>
<p>Modifies certain attributes of a principal. If run without command line options, you will be prompted. With command line options, it will only change the ones specified.</p><p>Only policy supported by Heimdal is ‘<code>default</code>’.</p>
<p>Possible attributes are: <code>new-princ</code>, <code>support-desmd5</code>, <code>pwchange-service</code>, <code>disallow-svr</code>, <code>requires-pw-change</code>, <code>requires-hw-auth</code>, <code>requires-pre-auth</code>, <code>disallow-all-tix</code>, <code>disallow-dup-skey</code>, <code>disallow-proxiable</code>, <code>disallow-renewable</code>, <code>disallow-tgt-based</code>, <code>disallow-forwardable</code>, <code>disallow-postdated</code></p>
<p>Attributes may be negated with a &quot;-&quot;, e.g.,</p>
<p>kadmin -l modify -a -disallow-proxiable user</p> <p><code>passwd</code> [<code>--keepold</code>] [<code>-r</code> | <code>--random-key</code>] [<code>--random-password</code>] [<code>-p</code> <var>string</var> | <code>--password=</code><var>string</var>] [<code>--key=</code><var>string</var>] <var>principal...</var></p>
<p>Changes the password of an existing principal.</p>
<p><code>verify-password-quality</code> <var>principal</var> <var>password</var></p>
<p>Run the password quality check function locally. You can run this on the host that is configured to run the kadmind process to verify that your configuration file is correct. The verification is done locally, if kadmin is run in remote mode, no rpc call is done to the server. NOTE: if the environment has verify-password-quality configured to use a back-end that stores password history (such as heimdal-history), running verify-quality-password will cause an update to the password database meaning that merely verifying the quality of the password using verify-quality-password invalidates the use of that principal/password in the future.</p>
<p><code>privileges</code></p>
<p>Lists the operations you are allowed to perform. These include <code>add</code>, <code>add_enctype</code>, <code>change-password</code>, <code>delete</code>, <code>del_enctype</code>, <code>get</code>, <code>get-keys</code>, <code>list</code>, and <code>modify</code>.</p>
<p><code>rename</code> <var>from to</var></p>
<p>Renames a principal. This is normally transparent, but since keys are salted with the principal name, they will have a non-standard salt, and clients which are unable to cope with this will fail. Kerberos 4 suffers from this.</p>
<p><code>check</code> [<var>realm</var>]</p>
<p>Check database for strange configurations on important principals. If no realm is given, the default realm is used.</p>
<p>When running in local mode, the following commands can also be used:</p>
<p><code>dump</code> [<code>-d</code> | <code>--decrypt</code>] [<code>-f</code><var>format</var> | <code>--format=</code><var>format</var>] [<var>dump-file</var>]</p>
<p>Writes the database in “machine readable text” form to the specified file, or standard out. If the database is encrypted, the dump will also have encrypted keys, unless <code>--decrypt</code> is used. If <code>--format=MIT</code> is used then the dump will be in MIT format. Otherwise it will be in Heimdal format.</p>
<p><code>init</code> [<code>--realm-max-ticket-life=</code><var>string</var>] [<code>--realm-max-renewable-life=</code><var>string</var>] <var>realm</var></p>
<p>Initializes the Kerberos database with entries for a new realm. It's possible to have more than one realm served by one server.</p>
<p><code>load</code> <var>file</var></p>
<p>Reads a previously dumped database, and re-creates that database from scratch.</p>
<p><code>merge</code> <var>file</var></p>
<p>Similar to <code>load</code> but just modifies the database with the entries in the dump file.</p>
<p><code>stash</code> [<code>-e</code> <var>enctype</var> | <code>--enctype=</code><var>enctype</var>] [<code>-k</code> <var>keyfile</var> | <code>--key-file=</code><var>keyfile</var>] [<code>--convert-file</code>] [<code>--master-key-fd=</code><var>fd</var>]</p>
<p>Writes the Kerberos master key to a file used by the KDC.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-kadmind/">kadmind</a>(8), <a href="/docs/linux/man/8-kdc/">kdc</a>(8)</p>
