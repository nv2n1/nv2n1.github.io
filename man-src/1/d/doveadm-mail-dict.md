---
title: "doveadm-mail-dict(1)"
name: "doveadm-mail-dict"
section: "1"
letter: "d"
url: "/docs/linux/man/1-doveadm-mail-dict/"
description: "doveadm-dict – Commands related to dictionary manipulation in user context"
---

<p><b>doveadm-dict</b> - Commands related to dictionary manipulation in user context</p> <h2>SYNOPSIS</h2>
<p>doveadm [GLOBAL OPTIONS] dict command [-u user] [OPTIONS] config-filter-name [args]</p><p>doveadm [GLOBAL OPTIONS] mail dict command [OPTIONS] config-filter-name [args]</p><h2>DESCRIPTION</h2>
<p><b>doveadm dict</b> and <b>doveadm mail dict</b> can be used to query and modify dictionary entries.</p>
<p>The <b>doveadm mail dict</b> command can be used within a specific user context. This may be useful if e.g. userdb lookup returns user-specific dict settings. Otherwise the commands behave identically.</p>
<p><i>config-filter-name</i></p> <p>Filter name to use when looking up the dict settings. For example <i>mail_attribute</i>, <i>quota_clone</i>. It's also possible to use an empty filter name and specify the dict settings using the <b>-o</b> parameters.</p> 
 <h2>GLOBAL OPTIONS</h2>
<p>Global <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) <i>options</i>:</p>
<p><b>-D</b></p> <p>Enables <i>verbosity</i> and debug messages.</p> 

<p><b>-O</b></p> <p>Do not read any config file, just use defaults. The <b>dovecot_storage_version</b> setting defaults to the latest version, but can be overridden with <b>-o</b>.</p> 

<p><b>-k</b></p> <p>Preserve entire environment for doveadm, not just <b>import_environment</b> setting.</p> 

<p><b>-v</b></p> <p>Enables verbosity, including progress counter.</p> 

<p><b>-i</b> <i>instance-name</i></p> <p>If using multiple Dovecot instances, choose the config file based on this instance name.</p>
<p>See <b>instance_name</b> setting for more information.</p> 

<p><b>-c</b> <i>config-file</i></p> <p>Read configuration from the given <i>config-file</i>. By default it first reads config socket, and then falls back to <i>/etc/dovecot/dovecot.conf</i>. You can also point this to config socket of some instance running compatible version.</p> 

<p><b>-o</b> <i>setting</i><b>=</b><i>value</i></p> <p>Overrides the configuration <i>setting</i> from <i>/etc/dovecot/dovecot.conf</i> and from the userdb with the given <i>value</i>. In order to override multiple settings, the <b>-o</b> option may be specified multiple times.</p> 

<p><b>-f</b> <i>formatter</i></p> <p>Specifies the <i>formatter</i> for formatting the output. Supported formatters are:</p>
<p><b>flow</b></p> <p>prints each line with <i>key</i><b>=</b><i>value</i> pairs.</p> 
<p><b>json</b></p> <p>prints a JSON array of JSON objects.</p> 
<p><b>pager</b></p> <p>prints each <i>key</i>: <i>value</i> pair on its own line and separates records with form feed character (<b>^L</b>).</p> 
<p><b>tab</b></p> <p>prints a table header followed by tab separated value lines.</p> 
<p><b>table</b></p> <p>prints a table header followed by adjusted value lines.</p> 

 <h2>OPTIONS</h2>
<p><b>doveadm dict</b> command-specific <i>options</i>:</p>
<p><b>-u</b> <i>user</i></p> <p>The user to use.</p> 

<p><b>doveadm mail dict</b> command-specific <i>options</i>:</p>
<p><b>-A</b></p> <p>If the <b>-A</b> option is present, the <i>command</i> will be performed for all users. Using this option in combination with system users from <b>userdb { driver = passwd }</b> is not recommended, because it contains also users with a lower UID than the one configured with the <b>first_valid_uid</b> setting.</p>
<p>When the SQL userdb module is used, make sure that the <b>userdb_sql_iterate_query</b> setting setting matches your database layout.</p>
<p>When using the LDAP userdb module, make sure that the <b>userdb_fields</b> setting and <b>userdb_ldap_iterate_fields</b> setting settings match your LDAP schema. Otherwise <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) will be unable to iterate over all users.</p> 

<p><b>-F</b> <i>file</i></p> <p>Execute the <i>command</i> for all the users in the <i>file</i>. This is similar to the <b>-A</b> option, but instead of getting the list of users from the userdb, they are read from the given <i>file</i>. The <i>file</i> contains one username per line.</p> 

<p><b>-S</b> <i>socket_path</i></p> <p>The option's argument is either an absolute path to a local UNIX domain socket, or a hostname and port (<i>hostname</i>:<i>port</i>), in order to connect a remote host via a TCP socket.</p>
<p>This allows an administrator to execute <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) mail commands through the given socket.</p> 

<p><b>-u</b> <i>user/mask</i></p> <p>Run the <i>command</i> only for the given <i>user</i>. It's also possible to use '<b>*</b>' and '<b>?</b>' wildcards (e.g. -u *@example.org).</p> 
 <h2>COMMANDS</h2> <h3>get</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] dict get [<b>-u</b> <i>user</i>] <i>config-filter-name</i> <i>key</i></p>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] mail dict get [<b>-A</b> | <b>-u</b> <i>user</i> | <b>-F</b> <i>file</i>] [<b>-S</b> <i>socket_path</i>] <i>config-filter-name</i> <i>key</i></p>
<p>Fetch a key from a dictionary.</p>
<p><i>key</i></p> <p>The key to fetch.</p> 
 <h3>iter</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] dict iter [<b>-u</b> <i>user</i>] [<b>-1RV</b>] <i>config-filter-name</i> <i>prefix</i></p>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] mail dict iter [<b>-A</b> | <b>-u</b> <i>user</i> | <b>-F</b> <i>file</i>] [<b>-S</b> <i>socket_path</i>] [<b>-1RV</b>] <i>config-filter-name</i> <i>prefix</i></p>
<p>Find the keys matching the a prefix in a dictionary.</p>
<p><b>-1</b></p> <p>Exact match.</p> 

<p><b>-R</b></p> <p>Recurse.</p> 

<p><b>-V</b></p> <p>Don't print values, just key names</p> 

<p><i>prefix</i></p> <p>The key prefix to look for.</p> 

<p>List keys into the dictionary.</p> <h3>inc</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] dict inc [<b>-u</b> <i>user</i>] [<b>-t</b> <i>timestamp-msecs</i>] <i>config-filter-name</i> <i>key</i> <i>diff</i></p>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] mail dict inc [<b>-A</b> | <b>-u</b> <i>user</i> | <b>-F</b> <i>file</i>] [<b>-S</b> <i>socket_path</i>] [<b>-t</b> <i>timestamp-msecs</i>] <i>config-filter-name</i> <i>key</i> <i>diff</i></p>
<p>Increment the value of a numeric key in the keys into the dictionary.</p>
<p><b>-t</b> <i>timestamp-msecs</i></p> <p>Set the timestamp also.</p> 

<p><i>key</i></p> <p>The key to increment.</p> 

<p><i>diff</i></p> <p>The amount of the increment.</p> 
 <h3>set</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] dict set [<b>-u</b> <i>user</i>] [<b>-t</b> <i>timestamp-msecs</i>] [<b>-e</b> <i>expire-secs</i>] <i>config-filter-name</i> <i>key</i> <i>value</i></p>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] mail dict set [<b>-A</b> | <b>-u</b> <i>user</i> | <b>-F</b> <i>file</i>] [<b>-S</b> <i>socket_path</i>] [<b>-t</b> <i>timestamp-msecs</i>] [<b>-e</b> <i>expire-secs</i>] <i>config-filter-name</i> <i>key</i> <i>value</i></p>
<p>Set/create keys into the dictionary.</p>
<p><b>-t</b> <i>timestamp-msecs</i></p> <p>Set the timestamp also.</p> 

<p><b>-e</b> <i>expire-secs</i></p> <p>Set the key duration also.</p> 

<p><i>key</i></p> <p>The key to set.</p> 

<p><i>value</i></p> <p>The value to set.</p> 
 <h3>unset</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] dict unset [<b>-u</b> <i>user</i>] [<b>-t</b> <i>timestamp-msecs</i>] <i>config-filter-name</i> <i>key</i></p>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] mail dict unset [<b>-A</b> | <b>-u</b> <i>user</i> | <b>-F</b> <i>file</i>] [<b>-S</b> <i>socket_path</i>] [<b>-t</b> <i>timestamp-msecs</i>] <i>config-filter-name</i> <i>key</i></p>
<p>Remove a key from the dictionary.</p>
<p><b>-t</b> <i>timestamp-msecs</i></p> <p>Set the timestamp also.</p> 

<p><i>key</i></p> <p>The key to unset.</p> 
 <h2>REPORTING BUGS</h2>
<p>Report bugs, including <i>doveconf -n</i> output, to the Dovecot Mailing List <i>⟨dovecot@dovecot.org⟩</i>. Information about reporting bugs is available at: <i>⟨https://dovecot.org/bugreport.html⟩</i></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-doveadm/">doveadm</a>(1)</p>
