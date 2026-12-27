---
title: "kadmin.mit(1)"
name: "kadmin-mit"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kadmin-mit/"
description: "kadmin – Kerberos V5 database administration program"
---

<p>kadmin – Kerberos V5 database administration program</p> <h2>SYNOPSIS</h2>
<p>kadmin [-O|-N] [-r realm] [-p principal] [-q query] [[-c cache_name]|[-k [-t keytab]]|-n] [-w password] [-s admin_server[:port]] [command args...]</p><p>kadmin.local [-r realm] [-p principal] [-q query] [-d dbname] [-e enc:salt ...] [-m] [-x db_args] [command args...]</p><h2>DESCRIPTION</h2>
<p>kadmin and kadmin.local are command-line interfaces to the Kerberos V5 administration system. They provide nearly identical functionalities; the difference is that kadmin.local directly accesses the KDC database, while kadmin performs operations using <i>kadmind</i>. Except as explicitly noted otherwise, this man page will use &quot;kadmin&quot; to refer to both versions. kadmin provides for the maintenance of Kerberos principals, password policies, and service key tables (keytabs).</p>
<p>The remote kadmin client uses Kerberos to authenticate to kadmind using the service principal <b>kadmin/admin</b> or <b>kadmin/ADMINHOST</b> (where <i>ADMINHOST</i> is the fully-qualified hostname of the admin server). If the credentials cache contains a ticket for one of these principals, and the <b>-c</b> credentials_cache option is specified, that ticket is used to authenticate to kadmind. Otherwise, the <b>-p</b> and <b>-k</b> options are used to specify the client Kerberos principal name used to authenticate. Once kadmin has determined the principal name, it requests a service ticket from the KDC, and uses that service ticket to authenticate to kadmind.</p>
<p>Since kadmin.local directly accesses the KDC database, it usually must be run directly on the primary KDC with sufficient permissions to read the KDC database. If the KDC database uses the LDAP database module, kadmin.local can be run on any host which can access the LDAP server.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-r</b> <i>realm</i></dt> 
<dd>Use <i>realm</i> as the default database realm.</dd> 
<dt><b>-p</b> <i>principal</i></dt> 
<dd>Use <i>principal</i> to authenticate. Otherwise, kadmin will append <b>/admin</b> to the primary principal name of the default ccache, the value of the <b>USER</b> environment variable, or the username as obtained with getpwuid, in order of preference.</dd> 
<dt><b>-k</b></dt> 
<dd>Use a keytab to decrypt the KDC response instead of prompting for a password. In this case, the default principal will be <b>host/hostname</b>. If there is no keytab specified with the <b>-t</b> option, then the default keytab will be used.</dd> 
<dt><b>-t</b> <i>keytab</i></dt> 
<dd>Use <i>keytab</i> to decrypt the KDC response. This can only be used with the <b>-k</b> option.</dd> 
<dt><b>-n</b></dt> 
<dd>Requests anonymous processing. Two types of anonymous principals are supported. For fully anonymous Kerberos, configure PKINIT on the KDC and configure <b>pkinit_anchors</b> in the client's <i>krb5.conf</i>. Then use the <b>-n</b> option with a principal of the form <b>@REALM</b> (an empty principal name followed by the at-sign and a realm name). If permitted by the KDC, an anonymous ticket will be returned. A second form of anonymous tickets is supported; these realm-exposed tickets hide the identity of the client but not the client's realm. For this mode, use <b>kinit</b> <b>-n</b> with a normal principal name. If supported by the KDC, the principal (but not realm) will be replaced by the anonymous principal. As of release 1.8, the MIT Kerberos KDC only supports fully anonymous operation.</dd> 
<dt><b>-c</b> <i>credentials_cache</i></dt> 
<dd>Use <i>credentials_cache</i> as the credentials cache. The cache should contain a service ticket for the <b>kadmin/admin</b> or <b>kadmin/ADMINHOST</b> (where <i>ADMINHOST</i> is the fully-qualified hostname of the admin server) service; it can be acquired with the <i>kinit</i> program. If this option is not specified, kadmin requests a new service ticket from the KDC, and stores it in its own temporary ccache.</dd> 
<dt><b>-w</b> <i>password</i></dt> 
<dd>Use <i>password</i> instead of prompting for one. Use this option with care, as it may expose the password to other users on the system via the process list.</dd> 
<dt><b>-q</b> <i>query</i></dt> 
<dd>Perform the specified query and then exit.</dd> 
<dt><b>-d</b> <i>dbname</i></dt> 
<dd>Specifies the name of the KDC database. This option does not apply to the LDAP database module.</dd> 
<dt><b>-s</b> <i>admin_server</i>[:<i>port</i>]</dt> 
<dd>Specifies the admin server which kadmin should contact.</dd> 
<dt><b>-m</b></dt> 
<dd>If using kadmin.local, prompt for the database master password instead of reading it from a stash file.</dd> 
<dt><b>-e</b> &quot;<i>enc</i>:<i>salt</i> ...&quot;</dt> 
<dd>Sets the keysalt list to be used for any new keys created. See <i>Keysalt lists</i> in <i>kdc.conf</i> for a list of possible values.</dd> 
<dt><b>-O</b></dt> 
<dd>Force use of old AUTH_GSSAPI authentication flavor.</dd> 
<dt><b>-N</b></dt> 
<dd>Prevent fallback to AUTH_GSSAPI authentication flavor.</dd> 
<dt><b>-x</b> <i>db_args</i></dt> 
<dd>Specifies the database specific arguments. See the next section for supported options.</dd>
</dl><p>Starting with release 1.14, if any command-line arguments remain after the options, they will be treated as a single query to be executed. This mode of operation is intended for scripts and behaves differently from the interactive mode in several respects:</p> <ul> <li>Query arguments are split by the shell, not by kadmin.</li> <li>Informational and warning messages are suppressed. Error messages and query output (e.g. for <b>get_principal</b>) will still be displayed.</li> <li>Confirmation prompts are disabled (as if <b>-force</b> was given). Password prompts will still be issued as required.</li> <li>The exit status will be non-zero if the query fails.</li>
</ul><p>The <b>-q</b> option does not carry these behavior differences; the query will be processed as if it was entered interactively. The <b>-q</b> option cannot be used in combination with a query in the remaining arguments.</p> <h2>DATABASE OPTIONS</h2>
<p>Database options can be used to override database-specific defaults. Supported options for the DB2 module are:</p> <dl> 
<dt><b>-x dbname=</b>*filename*</dt> 
<dd>Specifies the base filename of the DB2 database.</dd> 
<dt><b>-x lockiter</b></dt> 
<dd>Make iteration operations hold the lock for the duration of the entire operation, rather than temporarily releasing the lock while handling each principal. This is the default behavior, but this option exists to allow command line override of a [dbmodules] setting. First introduced in release 1.13.</dd> 
<dt><b>-x unlockiter</b></dt> 
<dd>Make iteration operations unlock the database for each principal, instead of holding the lock for the duration of the entire operation. First introduced in release 1.13.</dd>
</dl>
<p>Supported options for the LDAP module are:</p> <dl> 
<dt><b>-x host=</b><i>ldapuri</i></dt> 
<dd>Specifies the LDAP server to connect to by a LDAP URI.</dd> 
<dt><b>-x binddn=</b><i>bind_dn</i></dt> 
<dd>Specifies the DN used to bind to the LDAP server.</dd> 
<dt><b>-x bindpwd=</b><i>password</i></dt> 
<dd>Specifies the password or SASL secret used to bind to the LDAP server. Using this option may expose the password to other users on the system via the process list; to avoid this, instead stash the password using the <b>stashsrvpw</b> command of <i>kdb5_ldap_util</i>.</dd> 
<dt><b>-x sasl_mech=</b><i>mechanism</i></dt> 
<dd>Specifies the SASL mechanism used to bind to the LDAP server. The bind DN is ignored if a SASL mechanism is used. New in release 1.13.</dd> 
<dt><b>-x sasl_authcid=</b><i>name</i></dt> 
<dd>Specifies the authentication name used when binding to the LDAP server with a SASL mechanism, if the mechanism requires one. New in release 1.13.</dd> 
<dt><b>-x sasl_authzid=</b><i>name</i></dt> 
<dd>Specifies the authorization name used when binding to the LDAP server with a SASL mechanism. New in release 1.13.</dd> 
<dt><b>-x sasl_realm=</b><i>realm</i></dt> 
<dd>Specifies the realm used when binding to the LDAP server with a SASL mechanism, if the mechanism uses one. New in release 1.13.</dd> 
<dt><b>-x debug=</b><i>level</i></dt> 
<dd>sets the OpenLDAP client library debug level. <i>level</i> is an integer to be interpreted by the library. Debugging messages are printed to standard error. New in release 1.12.</dd>
</dl>
<h2>COMMANDS</h2>
<p>When using the remote client, available commands may be restricted according to the privileges specified in the <i>kadm5.acl</i> file on the admin server.</p> <h3>add_principal</h3> <p><b>add_principal</b> [<i>options</i>] <i>newprinc</i></p><p>Creates the principal <i>newprinc</i>, prompting twice for a password. If no password policy is specified with the <b>-policy</b> option, and the policy named <b>default</b> is assigned to the principal if it exists. However, creating a policy named <b>default</b> will not automatically assign this policy to previously existing principals. This policy assignment can be suppressed with the <b>-clearpolicy</b> option.</p>
<p>This command requires the <b>add</b> privilege.</p>
<p>Aliases: <b>addprinc</b>, <b>ank</b></p>
<p>Options:</p> <dl> 
<dt><b>-expire</b> <i>expdate</i></dt> 
<dd>(<i>getdate time</i> string) The expiration date of the principal.</dd> 
<dt><b>-pwexpire</b> <i>pwexpdate</i></dt> 
<dd>(<i>getdate time</i> string) The password expiration date.</dd> 
<dt><b>-maxlife</b> <i>maxlife</i></dt> 
<dd>(<i>Time duration</i> or <i>getdate time</i> string) The maximum ticket life for the principal.</dd> 
<dt><b>-maxrenewlife</b> <i>maxrenewlife</i></dt> 
<dd>(<i>Time duration</i> or <i>getdate time</i> string) The maximum renewable life of tickets for the principal.</dd> 
<dt><b>-kvno</b> <i>kvno</i></dt> 
<dd>The initial key version number.</dd> 
<dt><b>-policy</b> <i>policy</i></dt> 
<dd>The password policy used by this principal. If not specified, the policy <b>default</b> is used if it exists (unless <b>-clearpolicy</b> is specified).</dd> 
<dt><b>-clearpolicy</b></dt> 
<dd>Prevents any policy from being assigned when <b>-policy</b> is not specified.</dd> 
<dt>{-|+}<b>allow_postdated</b></dt> 
<dd><b>-allow_postdated</b> prohibits this principal from obtaining postdated tickets. <b>+allow_postdated</b> clears this flag.</dd> 
<dt>{-|+}<b>allow_forwardable</b></dt> 
<dd><b>-allow_forwardable</b> prohibits this principal from obtaining forwardable tickets. <b>+allow_forwardable</b> clears this flag.</dd> 
<dt>{-|+}<b>allow_renewable</b></dt> 
<dd><b>-allow_renewable</b> prohibits this principal from obtaining renewable tickets. <b>+allow_renewable</b> clears this flag.</dd> 
<dt>{-|+}<b>allow_proxiable</b></dt> 
<dd><b>-allow_proxiable</b> prohibits this principal from obtaining proxiable tickets. <b>+allow_proxiable</b> clears this flag.</dd> 
<dt>{-|+}<b>allow_dup_skey</b></dt> 
<dd><b>-allow_dup_skey</b> disables user-to-user authentication for this principal by prohibiting others from obtaining a service ticket encrypted in this principal's TGT session key. <b>+allow_dup_skey</b> clears this flag.</dd> 
<dt>{-|+}<b>requires_preauth</b></dt> 
<dd><b>+requires_preauth</b> requires this principal to preauthenticate before being allowed to kinit. <b>-requires_preauth</b> clears this flag. When <b>+requires_preauth</b> is set on a service principal, the KDC will only issue service tickets for that service principal if the client's initial authentication was performed using preauthentication.</dd> 
<dt>{-|+}<b>requires_hwauth</b></dt> 
<dd><b>+requires_hwauth</b> requires this principal to preauthenticate using a hardware device before being allowed to kinit. <b>-requires_hwauth</b> clears this flag. When <b>+requires_hwauth</b> is set on a service principal, the KDC will only issue service tickets for that service principal if the client's initial authentication was performed using a hardware device to preauthenticate.</dd> 
<dt>{-|+}<b>ok_as_delegate</b></dt> 
<dd><b>+ok_as_delegate</b> sets the <b>okay as delegate</b> flag on tickets issued with this principal as the service. Clients may use this flag as a hint that credentials should be delegated when authenticating to the service. <b>-ok_as_delegate</b> clears this flag.</dd> 
<dt>{-|+}<b>allow_svr</b></dt> 
<dd><b>-allow_svr</b> prohibits the issuance of service tickets for this principal. In release 1.17 and later, user-to-user service tickets are still allowed unless the <b>-allow_dup_skey</b> flag is also set. <b>+allow_svr</b> clears this flag.</dd> 
<dt>{-|+}<b>allow_tgs_req</b></dt> 
<dd><b>-allow_tgs_req</b> specifies that a Ticket-Granting Service (TGS) request for a service ticket for this principal is not permitted. <b>+allow_tgs_req</b> clears this flag.</dd> 
<dt>{-|+}<b>allow_tix</b></dt> 
<dd><b>-allow_tix</b> forbids the issuance of any tickets for this principal. <b>+allow_tix</b> clears this flag.</dd> 
<dt>{-|+}<b>needchange</b></dt> 
<dd><b>+needchange</b> forces a password change on the next initial authentication to this principal. <b>-needchange</b> clears this flag.</dd> 
<dt>{-|+}<b>password_changing_service</b></dt> 
<dd><b>+password_changing_service</b> marks this principal as a password change service principal.</dd> 
<dt>{-|+}<b>ok_to_auth_as_delegate</b></dt> 
<dd><b>+ok_to_auth_as_delegate</b> allows this principal to acquire forwardable tickets to itself from arbitrary users, for use with constrained delegation.</dd> 
<dt>{-|+}<b>no_auth_data_required</b></dt> 
<dd><b>+no_auth_data_required</b> prevents PAC or AD-SIGNEDPATH data from being added to service tickets for the principal.</dd> 
<dt>{-|+}<b>lockdown_keys</b></dt> 
<dd><b>+lockdown_keys</b> prevents keys for this principal from leaving the KDC via kadmind. The chpass and extract operations are denied for a principal with this attribute. The chrand operation is allowed, but will not return the new keys. The delete and rename operations are also denied if this attribute is set, in order to prevent a malicious administrator from replacing principals like krbtgt/* or kadmin/* with new principals without the attribute. This attribute can be set via the network protocol, but can only be removed using kadmin.local.</dd> 
<dt><b>-randkey</b></dt> 
<dd>Sets the key of the principal to a random value.</dd> 
<dt><b>-nokey</b></dt> 
<dd>Causes the principal to be created with no key. New in release 1.12.</dd> 
<dt><b>-pw</b> <i>password</i></dt> 
<dd>Sets the password of the principal to the specified string and does not prompt for a password. Note: using this option in a shell script may expose the password to other users on the system via the process list.</dd> 
<dt><b>-e</b> <i>enc</i>:<i>salt</i>,...</dt> 
<dd>Uses the specified keysalt list for setting the keys of the principal. See <i>Keysalt lists</i> in <i>kdc.conf</i> for a list of possible values.</dd> 
<dt><b>-x</b> <i>db_princ_args</i></dt> 
<dd>Indicates database-specific options. The options for the LDAP database module are:</dd>
</dl> <dl> 
<dt><b>-x dn=</b><i>dn</i></dt> 
<dd>Specifies the LDAP object that will contain the Kerberos principal being created.</dd> 
<dt><b>-x linkdn=</b><i>dn</i></dt> 
<dd>Specifies the LDAP object to which the newly created Kerberos principal object will point.</dd> 
<dt><b>-x containerdn=</b><i>container_dn</i></dt> 
<dd>Specifies the container object under which the Kerberos principal is to be created.</dd> 
<dt><b>-x tktpolicy=</b><i>policy</i></dt> 
<dd>Associates a ticket policy to the Kerberos principal.</dd>
</dl>
<p><b>NOTE:</b></p> <ul> <li>The <b>containerdn</b> and <b>linkdn</b> options cannot be specified with the <b>dn</b> option.</li> <li>If the <i>dn</i> or <i>containerdn</i> options are not specified while adding the principal, the principals are created under the principal container configured in the realm or the realm container.</li> <li><i>dn</i> and <i>containerdn</i> should be within the subtrees or principal container configured in the realm.</li>
</ul>
<p>Example:</p> 
<pre>kadmin: addprinc jennifer
No policy specified for &quot;jennifer@ATHENA.MIT.EDU&quot;;
defaulting to no policy.
Enter password for principal jennifer@ATHENA.MIT.EDU:
Re-enter password for principal jennifer@ATHENA.MIT.EDU:
Principal &quot;jennifer@ATHENA.MIT.EDU&quot; created.
kadmin:
</pre>
<h3>modify_principal</h3> <p><b>modify_principal</b> [<i>options</i>] <i>principal</i></p><p>Modifies the specified principal, changing the fields as specified. The options to <b>add_principal</b> also apply to this command, except for the <b>-randkey</b>, <b>-pw</b>, and <b>-e</b> options. In addition, the option <b>-clearpolicy</b> will clear the current policy of a principal.</p>
<p>This command requires the <i>modify</i> privilege.</p>
<p>Alias: <b>modprinc</b></p>
<p>Options (in addition to the <b>addprinc</b> options):</p> <dl> 
<dt><b>-unlock</b></dt> 
<dd>Unlocks a locked principal (one which has received too many failed authentication attempts without enough time between them according to its password policy) so that it can successfully authenticate.</dd>
</dl><h3>rename_principal</h3> <p><b>rename_principal</b> [<b>-force</b>] <i>old_principal</i> <i>new_principal</i></p><p>Renames the specified <i>old_principal</i> to <i>new_principal</i>. This command prompts for confirmation, unless the <b>-force</b> option is given.</p>
<p>This command requires the <b>add</b> and <b>delete</b> privileges.</p>
<p>Alias: <b>renprinc</b></p> <h3>add_alias</h3> <p><b>add_alias</b> <i>alias_princ</i> <i>target_princ</i></p><p>Create an alias <i>alias_princ</i> pointing to <i>target_princ</i>. Aliases may be chained (that is, <i>target_princ</i> may itself be an alias) up to a depth of 10.</p>
<p>This command requires the <b>add</b> privilege for <i>alias_princ</i> and the <b>modify</b> privilege for <i>target_princ</i>.</p>
<p>(New in release 1.22.)</p>
<p>Aliases: <b>alias</b></p> <h3>delete_principal</h3> <p><b>delete_principal</b> [<b>-force</b>] <i>principal</i></p><p>Deletes the specified <i>principal</i> or alias from the database. This command prompts for deletion, unless the <b>-force</b> option is given.</p>
<p>This command requires the <b>delete</b> privilege.</p>
<p>Alias: <b>delprinc</b></p> <h3>change_password</h3> <p><b>change_password</b> [<i>options</i>] <i>principal</i></p><p>Changes the password of <i>principal</i>. Prompts for a new password if neither <b>-randkey</b> or <b>-pw</b> is specified.</p>
<p>This command requires the <b>changepw</b> privilege, or that the principal running the program is the same as the principal being changed.</p>
<p>Alias: <b>cpw</b></p>
<p>The following options are available:</p> <dl> 
<dt><b>-randkey</b></dt> 
<dd>Sets the key of the principal to a random value.</dd> 
<dt><b>-pw</b> <i>password</i></dt> 
<dd>Set the password to the specified string. Using this option in a script may expose the password to other users on the system via the process list.</dd> 
<dt><b>-e</b> <i>enc</i>:<i>salt</i>,...</dt> 
<dd>Uses the specified keysalt list for setting the keys of the principal. See <i>Keysalt lists</i> in <i>kdc.conf</i> for a list of possible values.</dd> 
<dt><b>-keepold</b></dt> 
<dd>Keeps the existing keys in the database. This flag is usually not necessary except perhaps for <b>krbtgt</b> principals.</dd>
</dl><p>Example:</p> 
<pre>kadmin: cpw systest
Enter password for principal systest@BLEEP.COM:
Re-enter password for principal systest@BLEEP.COM:
Password for systest@BLEEP.COM changed.
kadmin:
</pre>
<h3>purgekeys</h3> <p><b>purgekeys</b> [<b>-all</b>|<b>-keepkvno</b> <i>oldest_kvno_to_keep</i>] <i>principal</i></p><p>Purges previously retained old keys (e.g., from <b>change_password</b> <b>-keepold</b>) from <i>principal</i>. If <b>-keepkvno</b> is specified, then only purges keys with kvnos lower than <i>oldest_kvno_to_keep</i>. If <b>-all</b> is specified, then all keys are purged. The <b>-all</b> option is new in release 1.12.</p>
<p>This command requires the <b>modify</b> privilege.</p> <h3>get_principal</h3> <p><b>get_principal</b> [<b>-terse</b>] <i>principal</i></p><p>Gets the attributes of principal. With the <b>-terse</b> option, outputs fields as quoted tab-separated strings.</p>
<p>This command requires the <b>inquire</b> privilege, or that the principal running the the program to be the same as the one being listed.</p>
<p>Alias: <b>getprinc</b></p>
<p>Examples:</p> 
<pre>kadmin: getprinc tlyu/admin
Principal: tlyu/admin@BLEEP.COM
Expiration date: [never]
Last password change: Mon Aug 12 14:16:47 EDT 1996
Password expiration date: [never]
Maximum ticket life: 0 days 10:00:00
Maximum renewable life: 7 days 00:00:00
Last modified: Mon Aug 12 14:16:47 EDT 1996 (bjaspan/admin@BLEEP.COM)
Last successful authentication: [never]
Last failed authentication: [never]
Failed password attempts: 0
Number of keys: 1
Key: vno 1, aes256-cts-hmac-sha384-192
MKey: vno 1
Attributes:
Policy: [none]
kadmin: getprinc -terse systest
systest@BLEEP.COM   3    86400     604800    1
785926535 753241234 785900000
tlyu/admin@BLEEP.COM     786100034 0    0
kadmin:
</pre>
<h3>list_principals</h3> <p><b>list_principals</b> [<i>expression</i>]</p><p>Retrieves all or some principal names. <i>expression</i> is a shell-style glob expression that can contain the wild-card characters <b>?</b>, <b>*</b>, and <b>[]</b>. All principal names matching the expression are printed. If no expression is provided, all principal names are printed. If the expression does not contain an <b>@</b> character, an <b>@</b> character followed by the local realm is appended to the expression.</p>
<p>This command requires the <b>list</b> privilege.</p>
<p>Alias: <b>listprincs</b>, <b>get_principals</b>, <b>getprincs</b></p>
<p>Example:</p> 
<pre>kadmin:  listprincs test*
test3@SECURE-TEST.OV.COM
test2@SECURE-TEST.OV.COM
test1@SECURE-TEST.OV.COM
testuser@SECURE-TEST.OV.COM
kadmin:
</pre>
<h3>get_strings</h3> <p><b>get_strings</b> <i>principal</i></p><p>Displays string attributes on <i>principal</i>.</p>
<p>This command requires the <b>inquire</b> privilege.</p>
<p>Alias: <b>getstrs</b></p> <h3>set_string</h3> <p><b>set_string</b> <i>principal</i> <i>name</i> <i>value</i></p><p>Sets a string attribute on <i>principal</i>. String attributes are used to supply per-principal configuration to the KDC and some KDC plugin modules. The following string attribute names are recognized by the KDC:</p> <dl> 
<dt><b>require_auth</b></dt> 
<dd>Specifies an authentication indicator which is required to authenticate to the principal as a service. Multiple indicators can be specified, separated by spaces; in this case any of the specified indicators will be accepted. (New in release 1.14.)</dd> 
<dt><b>session_enctypes</b></dt> 
<dd>Specifies the encryption types supported for session keys when the principal is authenticated to as a server. See <i>Encryption types</i> in <i>kdc.conf</i> for a list of the accepted values.</dd> 
<dt><b>otp</b></dt> 
<dd>Enables One Time Passwords (OTP) preauthentication for a client <i>principal</i>. The <i>value</i> is a JSON string representing an array of objects, each having optional <b>type</b> and <b>username</b> fields.</dd> 
<dt><b>pkinit_cert_match</b></dt> 
<dd>Specifies a matching expression that defines the certificate attributes required for the client certificate used by the principal during PKINIT authentication. The matching expression is in the same format as those used by the <b>pkinit_cert_match</b> option in <i>krb5.conf</i>. (New in release 1.16.)</dd> 
<dt><b>pac_privsvr_enctype</b></dt> 
<dd>Forces the encryption type of the PAC KDC checksum buffers to the specified encryption type for tickets issued to this server, by deriving a key from the local krbtgt key if it is of a different encryption type. It may be necessary to set this value to &quot;aes256-sha1&quot; on the cross-realm krbtgt entry for an Active Directory realm when using aes-sha2 keys on the local krbtgt entry.</dd>
</dl><p>This command requires the <b>modify</b> privilege.</p>
<p>Alias: <b>setstr</b></p>
<p>Example:</p> 
<pre>set_string host/foo.mit.edu session_enctypes aes128-cts
set_string user@FOO.COM otp &quot;[{&quot;&quot;type&quot;&quot;:&quot;&quot;hotp&quot;&quot;,&quot;&quot;username&quot;&quot;:&quot;&quot;al&quot;&quot;}]&quot;
</pre>
<h3>del_string</h3> <p><b>del_string</b> <i>principal</i> <i>key</i></p><p>Deletes a string attribute from <i>principal</i>.</p>
<p>This command requires the <b>delete</b> privilege.</p>
<p>Alias: <b>delstr</b></p> <h3>add_policy</h3> <p><b>add_policy</b> [<i>options</i>] <i>policy</i></p><p>Adds a password policy named <i>policy</i> to the database.</p>
<p>This command requires the <b>add</b> privilege.</p>
<p>Alias: <b>addpol</b></p>
<p>The following options are available:</p> <dl> 
<dt><b>-maxlife</b> <i>time</i></dt> 
<dd>(<i>Time duration</i> or <i>getdate time</i> string) Sets the maximum lifetime of a password.</dd> 
<dt><b>-minlife</b> <i>time</i></dt> 
<dd>(<i>Time duration</i> or <i>getdate time</i> string) Sets the minimum lifetime of a password.</dd> 
<dt><b>-minlength</b> <i>length</i></dt> 
<dd>Sets the minimum length of a password.</dd> 
<dt><b>-minclasses</b> <i>number</i></dt> 
<dd>Sets the minimum number of character classes required in a password. The five character classes are lower case, upper case, numbers, punctuation, and whitespace/unprintable characters.</dd> 
<dt><b>-history</b> <i>number</i></dt> 
<dd>Sets the number of past keys kept for a principal. This option is not supported with the LDAP KDC database module.</dd>
</dl><dl> 
<dt><b>-maxfailure</b> <i>maxnumber</i></dt> 
<dd>Sets the number of authentication failures before the principal is locked. Authentication failures are only tracked for principals which require preauthentication. The counter of failed attempts resets to 0 after a successful attempt to authenticate. A <i>maxnumber</i> value of 0 (the default) disables lockout.</dd>
</dl><dl> 
<dt><b>-failurecountinterval</b> <i>failuretime</i></dt> 
<dd>(<i>Time duration</i> or <i>getdate time</i> string) Sets the allowable time between authentication failures. If an authentication failure happens after <i>failuretime</i> has elapsed since the previous failure, the number of authentication failures is reset to 1. A <i>failuretime</i> value of 0 (the default) means forever.</dd>
</dl><dl> 
<dt><b>-lockoutduration</b> <i>lockouttime</i></dt> 
<dd>(<i>Time duration</i> or <i>getdate time</i> string) Sets the duration for which the principal is locked from authenticating if too many authentication failures occur without the specified failure count interval elapsing. A duration of 0 (the default) means the principal remains locked out until it is administratively unlocked with <b>modprinc -unlock</b>.</dd> 
<dt><b>-allowedkeysalts</b></dt> 
<dd>Specifies the key/salt tuples supported for long-term keys when setting or changing a principal's password/keys. See <i>Keysalt lists</i> in <i>kdc.conf</i> for a list of the accepted values, but note that key/salt tuples must be separated with commas (',') only. To clear the allowed key/salt policy use a value of '-'.</dd>
</dl><p>Example:</p> 
<pre>kadmin: add_policy -maxlife &quot;2 days&quot; -minlength 5 guests
kadmin:
</pre>
<h3>modify_policy</h3> <p><b>modify_policy</b> [<i>options</i>] <i>policy</i></p><p>Modifies the password policy named <i>policy</i>. Options are as described for <b>add_policy</b>.</p>
<p>This command requires the <b>modify</b> privilege.</p>
<p>Alias: <b>modpol</b></p> <h3>delete_policy</h3> <p><b>delete_policy</b> [<b>-force</b>] <i>policy</i></p><p>Deletes the password policy named <i>policy</i>. Prompts for confirmation before deletion. The command will fail if the policy is in use by any principals.</p>
<p>This command requires the <b>delete</b> privilege.</p>
<p>Alias: <b>delpol</b></p>
<p>Example:</p> 
<pre>kadmin: del_policy guests
Are you sure you want to delete the policy &quot;guests&quot;?
(yes/no): yes
kadmin:
</pre>
<h3>get_policy</h3> <p><b>get_policy</b> [ <b>-terse</b> ] <i>policy</i></p><p>Displays the values of the password policy named <i>policy</i>. With the <b>-terse</b> flag, outputs the fields as quoted strings separated by tabs.</p>
<p>This command requires the <b>inquire</b> privilege.</p>
<p>Alias: <b>getpol</b></p>
<p>Examples:</p> 
<pre>kadmin: get_policy admin
Policy: admin
Maximum password life: 180 days 00:00:00
Minimum password life: 00:00:00
Minimum password length: 6
Minimum number of password character classes: 2
Number of old keys kept: 5
Reference count: 17
kadmin: get_policy -terse admin
admin     15552000  0    6    2    5    17
kadmin:
</pre>
<p>The &quot;Reference count&quot; is the number of principals using that policy. With the LDAP KDC database module, the reference count field is not meaningful.</p> <h3>list_policies</h3> <p><b>list_policies</b> [<i>expression</i>]</p><p>Retrieves all or some policy names. <i>expression</i> is a shell-style glob expression that can contain the wild-card characters <b>?</b>, <b>*</b>, and <b>[]</b>. All policy names matching the expression are printed. If no expression is provided, all existing policy names are printed.</p>
<p>This command requires the <b>list</b> privilege.</p>
<p>Aliases: <b>listpols</b>, <b>get_policies</b>, <b>getpols</b>.</p>
<p>Examples:</p> 
<pre>kadmin:  listpols
test-pol
dict-only
once-a-min
test-pol-nopw
kadmin:  listpols t*
test-pol
test-pol-nopw
kadmin:
</pre>
<h3>ktadd</h3> <pre><b>ktadd</b> [options] <i>principal</i>
<b>ktadd</b> [options] <b>-glob</b> <i>princ-exp</i></pre>

<p>Adds a <i>principal</i>, or all principals matching <i>princ-exp</i>, to a keytab file. Each principal's keys are randomized in the process. The rules for <i>princ-exp</i> are described in the <b>list_principals</b> command.</p>
<p>This command requires the <b>inquire</b> and <b>changepw</b> privileges. With the <b>-glob</b> form, it also requires the <b>list</b> privilege.</p>
<p>The options are:</p> <dl> 
<dt><b>-k[eytab]</b> <i>keytab</i></dt> 
<dd>Use <i>keytab</i> as the keytab file. Otherwise, the default keytab is used.</dd> 
<dt><b>-e</b> <i>enc</i>:<i>salt</i>,...</dt> 
<dd>Uses the specified keysalt list for setting the new keys of the principal. See <i>Keysalt lists</i> in <i>kdc.conf</i> for a list of possible values.</dd> 
<dt><b>-q</b></dt> 
<dd>Display less verbose information.</dd> 
<dt><b>-norandkey</b></dt> 
<dd>Do not randomize the keys. The keys and their version numbers stay unchanged. This option cannot be specified in combination with the <b>-e</b> option.</dd>
</dl><p>An entry for each of the principal's unique encryption types is added, ignoring multiple keys with the same encryption type but different salt types.</p>
<p>Alias: <b>xst</b></p>
<p>Example:</p> 
<pre>kadmin: ktadd -k /tmp/foo-new-keytab host/foo.mit.edu
Entry for principal host/foo.mit.edu@ATHENA.MIT.EDU with kvno 3,
     encryption type aes256-cts-hmac-sha1-96 added to keytab
     FILE:/tmp/foo-new-keytab
kadmin:
</pre>
<h3>ktremove</h3> <p><b>ktremove</b> [options] <i>principal</i> [<i>kvno</i> | <i>all</i> | <i>old</i>]</p><p>Removes entries for the specified <i>principal</i> from a keytab. Requires no permissions, since this does not require database access.</p>
<p>If the string &quot;all&quot; is specified, all entries for that principal are removed; if the string &quot;old&quot; is specified, all entries for that principal except those with the highest kvno are removed. Otherwise, the value specified is parsed as an integer, and all entries whose kvno match that integer are removed.</p>
<p>The options are:</p> <dl> 
<dt><b>-k[eytab]</b> <i>keytab</i></dt> 
<dd>Use <i>keytab</i> as the keytab file. Otherwise, the default keytab is used.</dd> 
<dt><b>-q</b></dt> 
<dd>Display less verbose information.</dd>
</dl><p>Alias: <b>ktrem</b></p>
<p>Example:</p> 
<pre>kadmin: ktremove kadmin/admin all
Entry for principal kadmin/admin with kvno 3 removed from keytab
     FILE:/etc/krb5.keytab
kadmin:
</pre>
<h3>lock</h3>
<p>Lock database exclusively. Use with extreme caution! This command only works with the DB2 KDC database module.</p> <h3>unlock</h3>
<p>Release the exclusive database lock.</p> <h3>list_requests</h3>
<p>Lists available for kadmin requests.</p>
<p>Aliases: <b>lr</b>, <b>?</b></p> <h3>quit</h3>
<p>Exit program. If the database was locked, the lock is released.</p>
<p>Aliases: <b>exit</b>, <b>q</b></p> <h2>HISTORY</h2>
<p>The kadmin program was originally written by Tom Yu at MIT, as an interface to the OpenVision Kerberos administration program.</p> <h2>ENVIRONMENT</h2>
<p>See <i>kerberos</i> for a description of Kerberos environment variables.</p> <h2>SEE ALSO</h2>
<p><i>kpasswd</i>, <i>kadmind</i>, <i>kerberos</i></p> <h2>AUTHOR</h2>
<p>MIT</p> <h2>COPYRIGHT</h2>
<p>1985-2025, MIT</p>
