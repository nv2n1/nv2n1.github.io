---
title: "doveadm-mailbox-cryptokey(1)"
name: "doveadm-mailbox-cryptokey"
section: "1"
letter: "d"
url: "/docs/linux/man/1-doveadm-mailbox-cryptokey/"
description: "doveadm-mailbox-cryptokey – Mail crypt plugin management"
---

<p><b>doveadm-mailbox-cryptokey</b> - Mail crypt plugin management</p> <h2>SYNOPSIS</h2>
<pre><code>doveadm [-o crypt_user_key_password=password]
    [GLOBAL OPTIONS] mailbox cryptokey
    export|generate|list|password [options] [arguments]</code></pre><h2>DESCRIPTION</h2>
<p>Generate new keypair for user or folder. The new keypair is marked as active.</p> <h2>OPTIONS</h2>
<p><b>doveadm mailbox cryptokey</b> can be used to manage user's cryptographic keys.</p> <h2>GLOBAL OPTIONS</h2>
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

<p><b>-o</b> <i>crypt_user_key_password=password</i></p> <p>Dovecot option, needed if you use password protected keys</p> 
 <h2>OPTIONS</h2>
<p><b>-A</b></p> <p>If the <b>-A</b> option is present, the <i>command</i> will be performed for all users. Using this option in combination with system users from <b>userdb { driver = passwd }</b> is not recommended, because it contains also users with a lower UID than the one configured with the <b>first_valid_uid</b> setting.</p>
<p>When the SQL userdb module is used, make sure that the <b>userdb_sql_iterate_query</b> setting setting matches your database layout.</p>
<p>When using the LDAP userdb module, make sure that the <b>userdb_fields</b> setting and <b>userdb_ldap_iterate_fields</b> setting settings match your LDAP schema. Otherwise <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) will be unable to iterate over all users.</p> 

<p><b>-F</b> <i>file</i></p> <p>Execute the <i>command</i> for all the users in the <i>file</i>. This is similar to the <b>-A</b> option, but instead of getting the list of users from the userdb, they are read from the given <i>file</i>. The <i>file</i> contains one username per line.</p> 

<p><b>--no-userdb-lookup</b></p> <p>Do not perform userdb lookup. Use the <b>USER</b> environment variable to specify the username.</p> 

<p><b>-S</b> <i>socket_path</i></p> <p>The option's argument is either an absolute path to a local UNIX domain socket, or a hostname and port (<i>hostname</i>:<i>port</i>), in order to connect a remote host via a TCP socket.</p>
<p>This allows an administrator to execute <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) mail commands through the given socket.</p> 

<p><b>-u</b> <i>user/mask</i></p> <p>Run the <i>command</i> only for the given <i>user</i>. It's also possible to use '<b>*</b>' and '<b>?</b>' wildcards (e.g. -u *@example.org).</p> 
 <h2>SUBCOMMANDS</h2>
<p><b>export</b> [<b>-U</b>] | <i>mailbox-mask</i></p>
<p><b>-U</b></p> <p>Operate on user keypair only</p> 

<p>Exports user's or folder's keypair(s) in PEM format. If the keys are password protected, -o is needed.</p>
<p><b>generate</b> [<b>-Rf</b> [<b>-U</b>] | <i>mailbox-mask</i>]</p>
<p><b>-U</b></p> <p>Operate on user keypair only</p> 

<p><b>-R</b></p> <p>Re-encrypt all folder keys with current active user key</p> 

<p><b>-f</b></p> <p>Force keypair creation, normally keypair is only created if none found</p> 

<p>Generates new keypair for user or folder. If you want to generate new user key and use it to secure your folder keys, use generate -u username -UR.</p>
<p>If you want to password-protect your key here, use -o.</p>
<p><b>list</b> [<b>-U</b>] | <i>mailbox-mask</i></p>
<p><b>-U</b></p> <p>Operate on user keypair only</p> 

<p>List all keys for user or folder. No password is required.</p>
<p><b>password</b> [<b>-N</b> | <b>-n</b> <i>password</i>] [<b>-O</b>|<b>-o</b> <i>password</i>] [<b>-C</b>]</p>
<p><b>-O</b></p> <p>Ask for old password</p> 

<p><b>-o old-password</b></p> <p>Provide old password</p> 

<p><b>-N</b></p> <p>Ask for new password</p> 

<p><b>-n new-password</b></p> <p>Provide new password</p> 

<p><b>-C</b></p> <p>Clear (unset/remove) password. Your key will not be protected by password.</p> 

<p>Set, change or clear password from your user key.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-doveadm/">doveadm</a>(1), <a href="/docs/linux/man/1-doveadm-mailbox/">doveadm-mailbox</a>(1)</p>
