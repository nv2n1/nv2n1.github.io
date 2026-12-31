---
title: "kcm(8)"
name: "kcm"
section: "8"
letter: "k"
url: "/docs/linux/man/8-kcm/"
description: "kcm – process-based credential cache for Kerberos tickets."
---

<p><code>kcm</code> – process-based credential cache for Kerberos tickets.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>kcm</code></td> <td>[<code>--cache-name=</code><var>cachename</var>] [<code>-c</code> <var>file</var> | <code>--config-file=</code><var>file</var>] [<code>-g</code> <var>group</var> | <code>--group=</code><var>group</var>] [<code>--max-request=</code><var>size</var>] [<code>--disallow-getting-krbtgt</code>] [<code>--detach</code>] [<code>-h</code> | <code>--help</code>] [<code>-k</code> <var>principal</var> | <code>--system-principal=</code><var>principal</var>] [<code>-l</code> <var>time</var> | <code>--lifetime=</code><var>time</var>] [<code>-m</code> <var>mode</var> | <code>--mode=</code><var>mode</var>] [<code>-n</code> | <code>--no-name-constraints</code>] [<code>-r</code> <var>time</var> | <code>--renewable-life=</code><var>time</var>] [<code>-s</code> <var>path</var> | <code>--socket-path=</code><var>path</var>] [<code>--door-path=</code><var>path</var>] [<code>-S</code> <var>principal</var> | <code>--server=</code><var>principal</var>] [<code>-t</code> <var>keytab</var> | <code>--keytab=</code><var>keytab</var>] [<code>-u</code> <var>user</var> | <code>--user=</code><var>user</var>] [<code>-v</code> | <code>--version</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>kcm</code> is a process based credential cache. To use it, set the <code>KRB5CCNAME</code> environment variable to ‘<code>KCM:<var>uid</var></code>’ or add the stanza</p> <pre>[libdefaults]
        default_cc_name = KCM:%{uid}

</pre><p>to the /etc/krb5.conf configuration file and make sure <code>kcm</code> is started in the system startup files.</p><p>The <code>kcm</code> daemon can hold the credentials for all users in the system. Access control is done with Unix-like permissions. The daemon checks the access on all operations based on the uid and gid of the user. The tickets are renewed as long as is permitted by the KDC's policy.</p>
<p>The <code>kcm</code> daemon can also keep a SYSTEM credential that server processes can use to access services. One example of usage might be an nss_ldap module that quickly needs to get credentials and doesn't want to renew the ticket itself.</p>
<p>Supported options:</p>
<dl> 
<dt><code>--cache-name=</code><var>cachename</var></dt> 
<dd>system cache name</dd> 
<dt><code>-c</code> <var>file</var>, <code>--config-file=</code><var>file</var></dt> 
<dd>location of config file</dd> 
<dt><code>-g</code> <var>group</var>, <code>--group=</code><var>group</var></dt> 
<dd>system cache group</dd> 
<dt><code>--max-request=</code><var>size</var></dt> 
<dd>max size for a kcm-request</dd> 
<dt><code>--disallow-getting-krbtgt</code></dt> 
<dd>disallow extracting any krbtgt from the <code>kcm</code> daemon.</dd> 
<dt><code>--detach</code></dt> 
<dd>detach from console</dd> 
<dt><code>-h</code>, <code>--help</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>-k</code> <var>principal</var>, <code>--system-principal=</code><var>principal</var></dt> 
<dd>system principal name</dd> 
<dt><code>-l</code> <var>time</var>, <code>--lifetime=</code><var>time</var></dt> 
<dd>lifetime of system tickets</dd> 
<dt><code>-m</code> <var>mode</var>, <code>--mode=</code><var>mode</var></dt> 
<dd>octal mode of system cache</dd> 
<dt><code>-n</code>, <code>--no-name-constraints</code></dt> 
<dd>disable credentials cache name constraints</dd> 
<dt><code>-r</code> <var>time</var>, <code>--renewable-life=</code><var>time</var></dt> 
<dd>renewable lifetime of system tickets</dd> 
<dt><code>-s</code> <var>path</var>, <code>--socket-path=</code><var>path</var></dt> 
<dd>path to kcm domain socket</dd> 
<dt><code>--door-path=</code><var>path</var></dt> 
<dd>path to kcm door socket</dd> 
<dt><code>-S</code> <var>principal</var>, <code>--server=</code><var>principal</var></dt> 
<dd>server to get system ticket for</dd> 
<dt><code>-t</code> <var>keytab</var>, <code>--keytab=</code><var>keytab</var></dt> 
<dd>system keytab name</dd> 
<dt><code>-u</code> <var>user</var>, <code>--user=</code><var>user</var></dt> 
<dd>system cache owner</dd> 
<dt><code>-v</code>, <code>--version</code></dt> <dd style="width: auto;"> </dd>
</dl>
