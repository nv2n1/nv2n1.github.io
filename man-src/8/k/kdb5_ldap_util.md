---
title: "kdb5_ldap_util(8)"
name: "kdb5_ldap_util"
section: "8"
letter: "k"
url: "/docs/linux/man/8-kdb5_ldap_util/"
description: "kdb5_ldap_util – Kerberos configuration utility"
---

<p>kdb5_ldap_util – Kerberos configuration utility</p> <h2>SYNOPSIS</h2>
<pre><code>kdb5_ldap_util [-D user_dn [-w passwd]] [-H ldapuri] command [command_options]</code></pre><h2>DESCRIPTION</h2>
<p>kdb5_ldap_util allows an administrator to manage realms, Kerberos services and ticket policies.</p> <h2>COMMAND-LINE OPTIONS</h2> <dl> 
<dt><b>-r</b> <i>realm</i></dt> 
<dd>Specifies the realm to be operated on.</dd> 
<dt><b>-D</b> <i>user_dn</i></dt> 
<dd>Specifies the Distinguished Name (DN) of the user who has sufficient rights to perform the operation on the LDAP server.</dd> 
<dt><b>-w</b> <i>passwd</i></dt> 
<dd>Specifies the password of <i>user_dn</i>. This option is not recommended.</dd> 
<dt><b>-H</b> <i>ldapuri</i></dt> 
<dd>Specifies the URI of the LDAP server.</dd>
</dl><p>By default, kdb5_ldap_util operates on the default realm (as specified in <i>krb5.conf</i>) and connects and authenticates to the LDAP server in the same manner as :ref:<a href="/docs/linux/man/8-kadmind/">kadmind</a>(8)` would given the parameters in <i>[dbdefaults]</i> in <i>kdc.conf</i>.</p> <h2>COMMANDS</h2> <h3>create</h3> <p><b>create</b> [<b>-subtrees</b> <i>subtree_dn_list</i>] [<b>-sscope</b> <i>search_scope</i>] [<b>-containerref</b> <i>container_reference_dn</i>] [<b>-k</b> <i>mkeytype</i>] [<b>-kv</b> <i>mkeyVNO</i>] [<b>-M</b> <i>mkeyname</i>] [<b>-m|-P</b> <i>password</i>|<b>-sf</b> <i>stashfilename</i>] [<b>-s</b>] [<b>-maxtktlife</b> <i>max_ticket_life</i>] [<b>-maxrenewlife</b> <i>max_renewable_ticket_life</i>] [<i>ticket_flags</i>]</p><p>Creates realm in directory. Options:</p> <dl> 
<dt><b>-subtrees</b> <i>subtree_dn_list</i></dt> 
<dd>Specifies the list of subtrees containing the principals of a realm. The list contains the DNs of the subtree objects separated by colon (<b>:</b>).</dd> 
<dt><b>-sscope</b> <i>search_scope</i></dt> 
<dd>Specifies the scope for searching the principals under the subtree. The possible values are 1 or one (one level), 2 or sub (subtrees).</dd> 
<dt><b>-containerref</b> <i>container_reference_dn</i></dt> 
<dd>Specifies the DN of the container object in which the principals of a realm will be created. If the container reference is not configured for a realm, the principals will be created in the realm container.</dd> 
<dt><b>-k</b> <i>mkeytype</i></dt> 
<dd>Specifies the key type of the master key in the database. The default is given by the <b>master_key_type</b> variable in <i>kdc.conf</i>.</dd> 
<dt><b>-kv</b> <i>mkeyVNO</i></dt> 
<dd>Specifies the version number of the master key in the database; the default is 1. Note that 0 is not allowed.</dd> 
<dt><b>-M</b> <i>mkeyname</i></dt> 
<dd>Specifies the principal name for the master key in the database. If not specified, the name is determined by the <b>master_key_name</b> variable in <i>kdc.conf</i>.</dd> 
<dt><b>-m</b></dt> 
<dd>Specifies that the master database password should be read from the TTY rather than fetched from a file on the disk.</dd> 
<dt><b>-P</b> <i>password</i></dt> 
<dd>Specifies the master database password. This option is not recommended.</dd> 
<dt><b>-sf</b> <i>stashfilename</i></dt> 
<dd>Specifies the stash file of the master database password.</dd> 
<dt><b>-s</b></dt> 
<dd>Specifies that the stash file is to be created.</dd> 
<dt><b>-maxtktlife</b> <i>max_ticket_life</i></dt> 
<dd>(<i>getdate time</i> string) Specifies maximum ticket life for principals in this realm.</dd> 
<dt><b>-maxrenewlife</b> <i>max_renewable_ticket_life</i></dt> 
<dd>(<i>getdate time</i> string) Specifies maximum renewable life of tickets for principals in this realm.</dd> 
<dt><b><i>ticket_flags</i></b></dt> 
<dd>Specifies global ticket flags for the realm. Allowable flags are documented in the description of the <b>add_principal</b> command in <i>kadmin</i>.</dd>
</dl><p>Example:</p> 
<pre>kdb5_ldap_util -D cn=admin,o=org -H ldaps://ldap-server1.mit.edu
    -r ATHENA.MIT.EDU create -subtrees o=org -sscope SUB
Password for &quot;cn=admin,o=org&quot;:
Initializing database for realm 'ATHENA.MIT.EDU'
You will be prompted for the database Master Password.
It is important that you NOT FORGET this password.
Enter KDC database master key:
Re-enter KDC database master key to verify:
</pre>
<h3>modify</h3> <p><b>modify</b> [<b>-subtrees</b> <i>subtree_dn_list</i>] [<b>-sscope</b> <i>search_scope</i>] [<b>-containerref</b> <i>container_reference_dn</i>] [<b>-maxtktlife</b> <i>max_ticket_life</i>] [<b>-maxrenewlife</b> <i>max_renewable_ticket_life</i>] [<i>ticket_flags</i>]</p><p>Modifies the attributes of a realm. Options:</p> <dl> 
<dt><b>-subtrees</b> <i>subtree_dn_list</i></dt> 
<dd>Specifies the list of subtrees containing the principals of a realm. The list contains the DNs of the subtree objects separated by colon (<b>:</b>). This list replaces the existing list.</dd> 
<dt><b>-sscope</b> <i>search_scope</i></dt> 
<dd>Specifies the scope for searching the principals under the subtrees. The possible values are 1 or one (one level), 2 or sub (subtrees).</dd> 
<dt><b>-containerref</b> <i>container_reference_dn</i> Specifies the DN of the</dt> 
<dd>container object in which the principals of a realm will be created.</dd> 
<dt><b>-maxtktlife</b> <i>max_ticket_life</i></dt> 
<dd>(<i>getdate time</i> string) Specifies maximum ticket life for principals in this realm.</dd> 
<dt><b>-maxrenewlife</b> <i>max_renewable_ticket_life</i></dt> 
<dd>(<i>getdate time</i> string) Specifies maximum renewable life of tickets for principals in this realm.</dd> 
<dt><b><i>ticket_flags</i></b></dt> 
<dd>Specifies global ticket flags for the realm. Allowable flags are documented in the description of the <b>add_principal</b> command in <i>kadmin</i>.</dd>
</dl><p>Example:</p> 
<pre>shell% kdb5_ldap_util -r ATHENA.MIT.EDU -D cn=admin,o=org -H
    ldaps://ldap-server1.mit.edu modify +requires_preauth
Password for &quot;cn=admin,o=org&quot;:
shell%
</pre>
<h3>view</h3> <p><b>view</b></p><p>Displays the attributes of a realm.</p>
<p>Example:</p> 
<pre>kdb5_ldap_util -D cn=admin,o=org -H ldaps://ldap-server1.mit.edu
    -r ATHENA.MIT.EDU view
Password for &quot;cn=admin,o=org&quot;:
Realm Name: ATHENA.MIT.EDU
Subtree: ou=users,o=org
Subtree: ou=servers,o=org
SearchScope: ONE
Maximum ticket life: 0 days 01:00:00
Maximum renewable life: 0 days 10:00:00
Ticket flags: DISALLOW_FORWARDABLE REQUIRES_PWCHANGE
</pre>
<h3>destroy</h3> <p><b>destroy</b> [<b>-f</b>]</p><p>Destroys an existing realm. Options:</p> <dl> 
<dt><b>-f</b></dt> 
<dd>If specified, will not prompt the user for confirmation.</dd>
</dl><p>Example:</p> 
<pre>shell% kdb5_ldap_util -r ATHENA.MIT.EDU -D cn=admin,o=org -H
    ldaps://ldap-server1.mit.edu destroy
Password for &quot;cn=admin,o=org&quot;:
Deleting KDC database of 'ATHENA.MIT.EDU', are you sure?
(type 'yes' to confirm)? yes
OK, deleting database of 'ATHENA.MIT.EDU'...
shell%
</pre>
<h3>list</h3> <p><b>list</b></p><p>Lists the names of realms under the container.</p>
<p>Example:</p> 
<pre>shell% kdb5_ldap_util -D cn=admin,o=org -H
    ldaps://ldap-server1.mit.edu list
Password for &quot;cn=admin,o=org&quot;:
ATHENA.MIT.EDU
OPENLDAP.MIT.EDU
MEDIA-LAB.MIT.EDU
shell%
</pre>
<h3>stashsrvpw</h3> <p><b>stashsrvpw</b> [<b>-f</b> <i>filename</i>] <i>name</i></p><p>Allows an administrator to store the password for service object in a file so that KDC and Administration server can use it to authenticate to the LDAP server. Options:</p> <dl> 
<dt><b>-f</b> <i>filename</i></dt> 
<dd>Specifies the complete path of the service password file. By default, <b>/usr/local/var/service_passwd</b> is used.</dd> 
<dt><b><i>name</i></b></dt> 
<dd>Specifies the name of the object whose password is to be stored. If <i>krb5kdc</i> or <i>kadmind</i> are configured for simple binding, this should be the distinguished name it will use as given by the <b>ldap_kdc_dn</b> or <b>ldap_kadmind_dn</b> variable in <i>kdc.conf</i>. If the KDC or kadmind is configured for SASL binding, this should be the authentication name it will use as given by the <b>ldap_kdc_sasl_authcid</b> or <b>ldap_kadmind_sasl_authcid</b> variable.</dd>
</dl><p>Example:</p> 
<pre>kdb5_ldap_util stashsrvpw -f /home/andrew/conf_keyfile
    cn=service-kdc,o=org
Password for &quot;cn=service-kdc,o=org&quot;:
Re-enter password for &quot;cn=service-kdc,o=org&quot;:
</pre>
<h3>create_policy</h3> <p><b>create_policy</b> [<b>-maxtktlife</b> <i>max_ticket_life</i>] [<b>-maxrenewlife</b> <i>max_renewable_ticket_life</i>] [<i>ticket_flags</i>] <i>policy_name</i></p><p>Creates a ticket policy in the directory. Options:</p> <dl> 
<dt><b>-maxtktlife</b> <i>max_ticket_life</i></dt> 
<dd>(<i>getdate time</i> string) Specifies maximum ticket life for principals.</dd> 
<dt><b>-maxrenewlife</b> <i>max_renewable_ticket_life</i></dt> 
<dd>(<i>getdate time</i> string) Specifies maximum renewable life of tickets for principals.</dd> 
<dt><b><i>ticket_flags</i></b></dt> 
<dd>Specifies the ticket flags. If this option is not specified, by default, no restriction will be set by the policy. Allowable flags are documented in the description of the <b>add_principal</b> command in <i>kadmin</i>.</dd> 
<dt><b><i>policy_name</i></b></dt> 
<dd>Specifies the name of the ticket policy.</dd>
</dl><p>Example:</p> 
<pre>kdb5_ldap_util -D cn=admin,o=org -H ldaps://ldap-server1.mit.edu
    -r ATHENA.MIT.EDU create_policy -maxtktlife &quot;1 day&quot;
    -maxrenewlife &quot;1 week&quot; -allow_postdated +needchange
    -allow_forwardable tktpolicy
Password for &quot;cn=admin,o=org&quot;:
</pre>
<h3>modify_policy</h3> <p><b>modify_policy</b> [<b>-maxtktlife</b> <i>max_ticket_life</i>] [<b>-maxrenewlife</b> <i>max_renewable_ticket_life</i>] [<i>ticket_flags</i>] <i>policy_name</i></p><p>Modifies the attributes of a ticket policy. Options are same as for <b>create_policy</b>.</p>
<p>Example:</p> 
<pre>kdb5_ldap_util -D cn=admin,o=org -H
    ldaps://ldap-server1.mit.edu -r ATHENA.MIT.EDU modify_policy
    -maxtktlife &quot;60 minutes&quot; -maxrenewlife &quot;10 hours&quot;
    +allow_postdated -requires_preauth tktpolicy
Password for &quot;cn=admin,o=org&quot;:
</pre>
<h3>view_policy</h3> <p><b>view_policy</b> <i>policy_name</i></p><p>Displays the attributes of the named ticket policy.</p>
<p>Example:</p> 
<pre>kdb5_ldap_util -D cn=admin,o=org -H ldaps://ldap-server1.mit.edu
    -r ATHENA.MIT.EDU view_policy tktpolicy
Password for &quot;cn=admin,o=org&quot;:
Ticket policy: tktpolicy
Maximum ticket life: 0 days 01:00:00
Maximum renewable life: 0 days 10:00:00
Ticket flags: DISALLOW_FORWARDABLE REQUIRES_PWCHANGE
</pre>
<h3>destroy_policy</h3> <p><b>destroy_policy</b> [<b>-force</b>] <i>policy_name</i></p><p>Destroys an existing ticket policy. Options:</p> <dl> 
<dt><b>-force</b></dt> 
<dd>Forces the deletion of the policy object. If not specified, the user will be prompted for confirmation before deleting the policy.</dd> 
<dt><b><i>policy_name</i></b></dt> 
<dd>Specifies the name of the ticket policy.</dd>
</dl><p>Example:</p> 
<pre>kdb5_ldap_util -D cn=admin,o=org -H ldaps://ldap-server1.mit.edu
    -r ATHENA.MIT.EDU destroy_policy tktpolicy
Password for &quot;cn=admin,o=org&quot;:
This will delete the policy object 'tktpolicy', are you sure?
(type 'yes' to confirm)? yes
** policy object 'tktpolicy' deleted.
</pre>
<h3>list_policy</h3> <p><b>list_policy</b></p><p>Lists ticket policies.</p>
<p>Example:</p> 
<pre>kdb5_ldap_util -D cn=admin,o=org -H ldaps://ldap-server1.mit.edu
    -r ATHENA.MIT.EDU list_policy
Password for &quot;cn=admin,o=org&quot;:
tktpolicy
tmppolicy
userpolicy
</pre>
<h2>ENVIRONMENT</h2>
<p>See <i>kerberos</i> for a description of Kerberos environment variables.</p> <h2>SEE ALSO</h2>
<p><i>kadmin</i>, <i>kerberos</i></p> <h2>AUTHOR</h2>
<p>MIT</p> <h2>COPYRIGHT</h2>
<p>1985-2025, MIT</p>
