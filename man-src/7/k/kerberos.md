---
title: "kerberos(7)"
name: "kerberos"
section: "7"
letter: "k"
url: "/docs/linux/man/7-kerberos/"
description: "kerberos – Overview of using Kerberos"
---

<p>kerberos – Overview of using Kerberos</p> <h2>DESCRIPTION</h2>
<p>The Kerberos system authenticates individual users in a network environment. After authenticating yourself to Kerberos, you can use Kerberos-enabled programs without having to present passwords or certificates to those programs.</p>
<p>If you receive the following response from <i>kinit</i>:</p>
<p>kinit: Client not found in Kerberos database while getting initial credentials</p>
<p>you haven't been registered as a Kerberos user. See your system administrator.</p>
<p>A Kerberos name usually contains three parts. The first is the <b>primary</b>, which is usually a user's or service's name. The second is the <b>instance</b>, which in the case of a user is usually null. Some users may have privileged instances, however, such as <b>root</b> or <b>admin</b>. In the case of a service, the instance is the fully qualified name of the machine on which it runs; i.e. there can be an ssh service running on the machine ABC (<i>ssh/ABC@REALM</i>), which is different from the ssh service running on the machine XYZ (<i>ssh/XYZ@REALM</i>). The third part of a Kerberos name is the <b>realm</b>. The realm corresponds to the Kerberos service providing authentication for the principal. Realms are conventionally all-uppercase, and often match the end of hostnames in the realm (for instance, host01.example.com might be in realm EXAMPLE.COM).</p>
<p>When writing a Kerberos name, the principal name is separated from the instance (if not null) by a slash, and the realm (if not the local realm) follows, preceded by an &quot;@&quot; sign. The following are examples of valid Kerberos names:</p> 
<pre>david
jennifer/admin
joeuser@BLEEP.COM
cbrown/root@FUBAR.ORG
</pre>
<p>When you authenticate yourself with Kerberos you get an initial Kerberos <b>ticket</b>. (A Kerberos ticket is an encrypted protocol message that provides authentication.) Kerberos uses this ticket for network utilities such as ssh. The ticket transactions are done transparently, so you don't have to worry about their management.</p>
<p>Note, however, that tickets expire. Administrators may configure more privileged tickets, such as those with service or instance of <b>root</b> or <b>admin</b>, to expire in a few minutes, while tickets that carry more ordinary privileges may be good for several hours or a day. If your login session extends beyond the time limit, you will have to re-authenticate yourself to Kerberos to get new tickets using the <i>kinit</i> command.</p>
<p>Some tickets are <b>renewable</b> beyond their initial lifetime. This means that <b>kinit -R</b> can extend their lifetime without requiring you to re-authenticate.</p>
<p>If you wish to delete your local tickets, use the <i>kdestroy</i> command.</p>
<p>Kerberos tickets can be forwarded. In order to forward tickets, you must request <b>forwardable</b> tickets when you kinit. Once you have forwardable tickets, most Kerberos programs have a command line option to forward them to the remote host. This can be useful for, e.g., running kinit on your local machine and then sshing into another to do work. Note that this should not be done on untrusted machines since they will then have your tickets.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>Several environment variables affect the operation of Kerberos-enabled programs. These include:</p> <dl> 
<dt><b>KRB5CCNAME</b></dt> 
<dd>Default name for the credentials cache file, in the form <i>TYPE</i>:<i>residual</i>. The type of the default cache may determine the availability of a cache collection. <b>FILE</b> is not a collection type; <b>KEYRING</b>, <b>DIR</b>, and <b>KCM</b> are. <p>If not set, the value of <b>default_ccache_name</b> from configuration files (see <b>KRB5_CONFIG</b>) will be used. If that is also not set, the default <i>type</i> is <b>FILE</b>, and the <i>residual</i> is the path /tmp/krb5cc_*uid*, where <i>uid</i> is the decimal user ID of the user.</p> </dd> 
<dt><b>KRB5_KTNAME</b></dt> 
<dd>Specifies the location of the default keytab file, in the form <i>TYPE</i>:<i>residual</i>. If no <i>type</i> is present, the <b>FILE</b> type is assumed and <i>residual</i> is the pathname of the keytab file. If unset, <b>FILE:/etc/krb5.keytab</b> will be used.</dd> 
<dt><b>KRB5_CONFIG</b></dt> 
<dd>Specifies the location of the Kerberos configuration file. The default is <b>/etc</b><b>/krb5.conf</b>. Multiple filenames can be specified, separated by a colon; all files which are present will be read.</dd> 
<dt><b>KRB5_KDC_PROFILE</b></dt> 
<dd>Specifies the location of the KDC configuration file, which contains additional configuration directives for the Key Distribution Center daemon and associated programs. The default is <b>/etc</b><b>/krb5kdc</b><b>/kdc.conf</b>.</dd> 
<dt><b>KRB5RCACHENAME</b></dt> 
<dd>(New in release 1.18) Specifies the location of the default replay cache, in the form <i>type</i>:<i>residual</i>. The <b>file2</b> type with a pathname residual specifies a replay cache file in the version-2 format in the specified location. The <b>none</b> type (residual is ignored) disables the replay cache. The <b>dfl</b> type (residual is ignored) indicates the default, which uses a file2 replay cache in a temporary directory. The default is <b>dfl:</b>.</dd> 
<dt><b>KRB5RCACHETYPE</b></dt> 
<dd>Specifies the type of the default replay cache, if <b>KRB5RCACHENAME</b> is unspecified. No residual can be specified, so <b>none</b> and <b>dfl</b> are the only useful types.</dd> 
<dt><b>KRB5RCACHEDIR</b></dt> 
<dd>Specifies the directory used by the <b>dfl</b> replay cache type. The default is the value of the <b>TMPDIR</b> environment variable, or <b>/var/tmp</b> if <b>TMPDIR</b> is not set.</dd> 
<dt><b>KRB5_TRACE</b></dt> 
<dd>Specifies a filename to write trace log output to. Trace logs can help illuminate decisions made internally by the Kerberos libraries. For example, <b>env KRB5_TRACE=/dev/stderr kinit</b> would send tracing information for <i>kinit</i> to <b>/dev/stderr</b>. The default is not to write trace log output anywhere.</dd> 
<dt><b>KRB5_CLIENT_KTNAME</b></dt> 
<dd>Default client keytab file name. If unset, <b>FILE:/etc/krb5/user/%{euid}/client.keytab</b> will be used).</dd> 
<dt><b>KPROP_PORT</b></dt> 
<dd><i>kprop</i> port to use. Defaults to 754.</dd> 
<dt><b>GSS_MECH_CONFIG</b></dt> 
<dd>Specifies a filename containing GSSAPI mechanism module configuration. The default is to read <b>/etc</b><b>/gss/mech</b> and files with a <b>.conf</b> suffix within the directory <b>/etc</b><b>/gss/mech.d</b>.</dd>
</dl><p>Most environment variables are disabled for certain programs, such as login system programs and setuid programs, which are designed to be secure when run within an untrusted process environment.</p> <h2>SEE ALSO</h2>
<p><i>kdestroy</i>, <i>kinit</i>, <i>klist</i>, <i>kswitch</i>, <i>kpasswd</i>, <i>ksu</i>, <i>krb5.conf</i>, <i>kdc.conf</i>, <i>kadmin</i>, <i>kadmind</i>, <i>kdb5_util</i>, <i>krb5kdc</i></p>  <h2>AUTHORS</h2>
<pre>Steve Miller, MIT Project Athena/Digital Equipment Corporation
Clifford Neuman, MIT Project Athena
Greg Hudson, MIT Kerberos Consortium
Robbie Harwood, Red Hat, Inc.</pre>
 <h2>HISTORY</h2>
<p>The MIT Kerberos 5 implementation was developed at MIT, with contributions from many outside parties. It is currently maintained by the MIT Kerberos Consortium.</p> <h2>RESTRICTIONS</h2>
<p>Copyright 1985, 1986, 1989-1996, 2002, 2011, 2018 Masachusetts Institute of Technology</p> <h2>AUTHOR</h2>
<p>MIT</p> <h2>COPYRIGHT</h2>
<p>1985-2025, MIT</p>
