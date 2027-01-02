---
title: "krb5-sync(8)"
name: "krb5-sync"
section: "8"
letter: "k"
url: "/docs/linux/man/8-krb5-sync/"
description: "krb5-sync – Synchronize passwords and status with Active Directory"
---

<p>krb5-sync – Synchronize passwords and status with Active Directory</p> <h2>SYNOPSIS</h2>
<p>krb5-sync [-d | -e] [-p password] user</p><p>krb5-sync -f file</p><h2>DESCRIPTION</h2>
<p><b>krb5-sync</b> provides a command-line interface to the same functions provided by the password and status synchronization plugin. It can push a new password to Active Directory (actually, to any password store that supports the Kerberos set-password protocol) or activate or deactivate an account in Active Directory.</p>
<p>To synchronize passwords, provide the <b>-p</b> option and specify the password. Note that the password is given on the command line and must be quoted if it contains special characters, and the password will be exposed to any other users on the system where this command is run. This is useful primarily for testing and should not be used with production passwords. Synchronization to Active Directory will be attempted based on the configuration in <i>krb5.conf</i> (see below).</p>
<p>To enable or disable an account, provide the <b>-e</b> or <b>-d</b> option respectively. These options can also be provided in conjunction with the <b>-p</b> option to take both actions at once.</p>
<p>In either case, <i>user</i> should be the principal name for which these actions should be taken. <i>user</i> may be either unqualified or in the local realm; either way, the Active Directory realm in which to make changes will be taken from the <i>krb5.conf</i> configuration.</p>
<p>Alternately, <b>krb5-sync</b> also supports processing actions from a file. To do this, use the <b>-f</b> flag and give the file on the command line. The format of the file should be as follows:</p>

<pre>    &lt;account&gt;
    ad
    password | enable | disable
    &lt;password&gt;
</pre>
<p>where the fourth line is present only if the &lt;action&gt; is &quot;password&quot;. &lt;account&gt; should be the unqualified name of the account. The second line should be the string &quot;ad&quot; to push the change to Windows Active Directory. The third line should be one of &quot;password&quot;, &quot;enable&quot;, or &quot;disable&quot;, corresponding to the <b>-p</b>, <b>-e</b>, and <b>-d</b> options respectively. The &quot;enable&quot; and &quot;disable&quot; actions are only supported for AD.</p>
<p>The file format is not particularly forgiving. In particular, all of the keywords are case-sensitive and there must not be any whitespace at the beginning or end of the lines (except in the password, and only if that whitespace is part of the password), just a single newline terminating each line.</p>
<p>When the <b>-f</b> option is given, the file will be deleted if the action was successful but left alone if the action failed.</p>
<p>The configuration block in <i>krb5.conf</i> should look something like this:</p>

<pre>    krb5-sync = {
        ad_keytab       = /etc/krb5kdc/ad-keytab
        ad_principal    = service/sync@WINDOWS.EXAMPLE.COM
        ad_realm        = WINDOWS.EXAMPLE.COM
        ad_admin_server = dc1.windows.example.com
        ad_ldap_base    = ou=People
    }
</pre>
<p>If the configuration required for an action is not given, that action will not be performed but will apparently succeed from the perspective of the <b>krb5-sync</b> utility. Therefore, if this utility reports success but no change is happening, double-check the configuration to ensure that all required options are present.</p>
<p>The &quot;ad_keytab&quot; option specifies the location of a keytab for authenticating to the other realm, the &quot;ad_principal&quot; option specifies the principal to authenticate as (using the key in the keytab), and the &quot;ad_realm&quot; option specifies the foreign realm. &quot;ad_admin_server&quot; is the host to contact via LDAP to push account status changes. &quot;ad_ldap_base&quot; specifies the base tree inside Active Directory where account information is stored. Omit the trailing &quot;dc=&quot; part; it will be added automatically from &quot;ad_realm&quot;.</p>
<p>Be aware that the &quot;ad_instances&quot;, &quot;ad_base_instance&quot;, and &quot;ad_queue_only&quot; configuration options that are used by the krb5-sync plugin are ignored by <b>krb5-sync</b>. The <b>krb5-sync</b> command will push changes to whatever principal it was given, regardless of the normal limits on instances, and does not do any of the principal remapping configured with &quot;ad_base_instance&quot;.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>Disable the specified user in Active Directory. Requires that all of the ad_* options be set in <i>krb5.conf</i>. This option may not be specified at the same time as <b>-e</b>.</dd> 
<dt><b>-e</b></dt> 
<dd>Enable the specified user in Active Directory. Requires that all of the ad_* options be set in <i>krb5.conf</i>. This option may not be specified at the same time as <b>-e</b>.</dd> 
<dt><b>-f</b> <i>file</i></dt> 
<dd>Rather than perform a particular action based on a username given on the command line, read a queue file and take action based on it. The format of the queue file is described above. If the action fails, the file will be left alone. If the action succeeds, the file will be deleted.</dd> 
<dt><b>-p</b> <i>password</i></dt> 
<dd>Change the user's password to <i>password</i> in Active Directory.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Disable the account &quot;jdoe&quot; in Active Directory (using the AD configuration found in <i>krb5.conf</i>):</p>

<pre>    krb5-sync -d jdoe
</pre>
<p>Change the password of the account &quot;testuser&quot; in Active Directory to &quot;changeme&quot;:</p>

<pre>    krb5-sync -p changeme testuser@EXAMPLE.COM
</pre>
<p>The same, except also enable the account in Active Directory:</p>

<pre>    krb5-sync -e -p changeme testuser
</pre>
<p>Note that the realm for the user given on the command line is optional and ignored.</p>
<p>Given a file named <i>jdoe-ad-1168560492</i> containing:</p>

<pre>    jdoe
    ad
    password
    changeme
</pre>
<p>the command:</p>

<pre>    krb5-sync -f jdoe-ad-1168560492
</pre>
<p>will change jdoe's password to &quot;changeme&quot; in Active Directory and then delete the file.</p> <h2>SEE ALSO</h2>
<p>The current version of this program is available from its web page at &lt;http://www.eyrie.org/~eagle/software/krb5-sync/&gt;.</p> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;eagle@eyrie.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2007, 2008, 2010, 2012 The Board of Trustees of the Leland Stanford Junior University</p>
<p>Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved. This file is offered as-is, without any warranty.</p>
