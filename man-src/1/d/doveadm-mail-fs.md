---
title: "doveadm-mail-fs(1)"
name: "doveadm-mail-fs"
section: "1"
letter: "d"
url: "/docs/linux/man/1-doveadm-mail-fs/"
description: "doveadm-mail-fs – Interact with the abstract mail storage filesystem in user context"
---

<p><b>doveadm-mail-fs</b> - Interact with the abstract mail storage filesystem in user context</p> <h2>SYNOPSIS</h2>
<p>doveadm [GLOBAL OPTIONS] fs command config-filter-name [ARGUMENTS]</p><p>doveadm [GLOBAL OPTIONS] mail fs command [OPTIONS] config-filter-name [ARGUMENTS]</p><h2>DESCRIPTION</h2>
<p>The <b>doveadm fs</b> <i>commands</i> are used to abstractly interact with the storage driver defined in the Dovecot configuration. It allows access to the mailbox structure without needing to know details of how the storage driver is designed.</p>
<p><i>config-filter-name</i></p> <p>Filter name to use when looking up the fs settings. For example <i>mail_attachments</i>, <i>obox</i>, <i>metacache</i>, <i>fts/dovecot</i>. It's also possible to use an empty filter name and specify the fs settings using the <b>-o</b> parameter.</p> 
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
<p><b>-A</b></p> <p>If the <b>-A</b> option is present, the <i>command</i> will be performed for all users. Using this option in combination with system users from <b>userdb { driver = passwd }</b> is not recommended, because it contains also users with a lower UID than the one configured with the <b>first_valid_uid</b> setting.</p>
<p>When the SQL userdb module is used, make sure that the <b>userdb_sql_iterate_query</b> setting setting matches your database layout.</p>
<p>When using the LDAP userdb module, make sure that the <b>userdb_fields</b> setting and <b>userdb_ldap_iterate_fields</b> setting settings match your LDAP schema. Otherwise <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) will be unable to iterate over all users.</p> 

<p><b>-u</b> <i>user/mask</i></p> <p>Run the <i>command</i> only for the given <i>user</i>. It's also possible to use '<b>*</b>' and '<b>?</b>' wildcards (e.g. -u *@example.org).</p> 

<p><b>-F</b> <i>file</i></p> <p>Execute the <i>command</i> for all the users in the <i>file</i>. This is similar to the <b>-A</b> option, but instead of getting the list of users from the userdb, they are read from the given <i>file</i>. The <i>file</i> contains one username per line.</p> 

<p><b>-S</b> <i>socket_path</i></p> <p>The option's argument is either an absolute path to a local UNIX domain socket, or a hostname and port (<i>hostname</i>:<i>port</i>), in order to connect a remote host via a TCP socket.</p>
<p>This allows an administrator to execute <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) mail commands through the given socket.</p> 
 <h2>COMMANDS</h2> <h3>copy</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] fs copy <i>config-filter-name</i> <i>source-path</i> <i>dest-path</i></p>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] mail fs copy [<b>-A</b> | <b>-u</b> <i>user</i> | <b>-F</b> <i>file</i>] [<b>-S</b> <i>socket_path</i>] <i>config-filter-name</i> <i>source-path</i> <i>dest-path</i></p>
<p>Copy source path to the destination path.</p> <h3>delete</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] fs delete [<b>-R</b>] [<b>-n</b> <i>count</i>] <i>config-filter-name</i> <i>path</i> [<i>path</i> ...]</p>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] mail fs delete [<b>-A</b> | <b>-u</b> <i>user</i> | <b>-F</b> <i>file</i>] [<b>-S</b> <i>socket_path</i>] [<b>-R</b>] [<b>-n</b> <i>count</i>] <i>config-filter-name</i> <i>path</i> [<i>path</i> ...]</p>
<p>Delete all data associated with the path provided.</p>
<p><b>-R</b></p> <p>Recursively delete files.</p> 

<p><b>-n</b> <i>count</i></p> <p>Maximum number of parallel operations to perform.</p> 
 <h3>get</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] fs get <i>config-filter-name</i> <i>path</i></p>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] mail fs get [<b>-A</b> | <b>-u</b> <i>user</i> | <b>-F</b> <i>file</i>] [<b>-S</b> <i>socket_path</i>] <i>config-filter-name</i> <i>path</i></p>
<p>Retrieve data associated with the path provided.</p> <h3>iter</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] fs iter <i>config-filter-name</i> <i>path</i></p>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] mail fs iter [<b>-A</b> | <b>-u</b> <i>user</i> | <b>-F</b> <i>file</i>] [<b>-S</b> <i>socket_path</i>] <i>config-filter-name</i> <i>path</i></p>
<p>Iterate through all data files in the path provided.</p> <h3>iter-dirs</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] fs iter-dirs <i>config-filter-name</i> <i>path</i></p>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] mail fs iter-dirs [<b>-A</b> | <b>-u</b> <i>user</i> | <b>-F</b> <i>file</i>] [<b>-S</b> <i>socket_path</i>] <i>config-filter-name</i> <i>path</i></p>
<p>Iterate through all directories in the path provided.</p> <h3>put</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] fs put [<b>-h</b> <i>hash</i>] [<b>-m</b> <i>key</i>=<i>value</i>] <i>config-filter-name</i> <i>input_path</i> <i>path</i></p>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] mail fs put [<b>-A</b> | <b>-u</b> <i>user</i> | <b>-F</b> <i>file</i>] [<b>-S</b> <i>socket_path</i>] [<b>-h</b> <i>hash</i>] [<b>-m</b> <i>key</i>=<i>value</i>] <i>config-filter-name</i> <i>path</i></p>
<p>Store data at the path provided.</p>
<p><b>-h</b> <i>hash</i></p> <p>Save provided hash as content hash. Must be either MD5 or SHA256 in hexdigits.</p> 

<p><b>-m</b> <i>key=value</i></p> <p>Assign a value to a metadata. Can be provided as many times as needed. Requires either metawrap as driver or metadata capable FS-driver.</p> 
 <h3>stat</h3>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] fs stat <i>config-filter-name</i> <i>path</i></p>
<p><b>doveadm</b> [<i>GLOBAL OPTIONS</i>] mail fs stat [<b>-A</b> | <b>-u</b> <i>user</i> | <b>-F</b> <i>file</i>] [<b>-S</b> <i>socket_path</i>] <i>config-filter-name</i> <i>path</i></p>
<p>Retrieve files status for the path provided. Currently, only the total size (in bytes) of the item is returned.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs, including <i>doveconf -n</i> output, to the Dovecot Mailing List <i>⟨dovecot@dovecot.org⟩</i>. Information about reporting bugs is available at: <i>⟨https://dovecot.org/bugreport.html⟩</i></p> <h2>EXAMPLE</h2>
<p>How to decompress a file.</p>
 <pre>doveadm -o fs=compress,posix -o fs/compress/fs_driver=compress -o fs/posix/fs_driver=posix -o fs_posix_prefix=/tmp/ fs get &quot;&quot; test.gz</pre> <p>Using a named filter.</p>
 <pre>doveadm mail fs -u testuser get obox path/to/file</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-doveadm/">doveadm</a>(1)</p>
