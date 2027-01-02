---
title: "klog.krb5(1)"
name: "klog-krb5"
section: "1"
letter: "k"
url: "/docs/linux/man/1-klog-krb5/"
description: "klog.krb5 – Authenticates to Kerberos and obtains a token"
---

<p>klog.krb5 – Authenticates to Kerberos and obtains a token</p> <h2>SYNOPSIS</h2>
<p>klog.krb5 [-x] [-principal &lt;user name&gt;] [-password &lt;user's password&gt;] [-cell &lt;cell name&gt;] [-k &lt;realm&gt;] [-pipe] [-silent] [-lifetime &lt;ticket lifetime in hh[:mm[:ss]]&gt;] [-setpag] [-tmp] [-noprdb] [-unwrap] [-insecure_des] [-help]</p><p>klog.krb5 [-x] [-pr &lt;user name&gt;] [-pa &lt;user's password&gt;] [-c &lt;cell name&gt;] [-k &lt;realm&gt;] [-pi] [-si] [-l &lt;ticket lifetime in hh[:mm[:ss]]&gt;] [-se] [-t] [-n] [-u] [-i] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>klog.krb5</b> command obtains a Kerberos v5 ticket from a Kerberos KDC and, from the ticket, an AFS token and then stores it in the Cache Manager. The Cache Manager keeps the token in kernel memory and uses it when obtaining authenticated access to the AFS filespace. This command does not affect the issuer's identity (UNIX UID) on the local file system.</p>
<p>By default, the command interpreter obtains a token for the AFS user name that matches the issuer's local user name. To specify an alternate user, include the <b>-principal</b> argument. The user named by the <b>-principal</b> argument does not have to appear in the local password file (the <i>/etc/passwd</i> file or equivalent).</p>
<p>By default, the command interpreter obtains a token for the local cell, as defined by the AFSCELL environment variable set in the command shell or by the <i>/etc/openafs/ThisCell</i> file on the local machine. To specify an alternate cell, include the <b>-cell</b> argument. A user can have tokens in multiple cells simultaneously, but only one token per cell per connection to the client machine. If the user's credential structure already contains a token for the requested cell, the token resulting from this command replaces it.</p>
<p>By default, the command interpreter obtains a Kerberos ticket for the local realm. To specify a different Kerberos realm, include the <b>-k</b> argument. The Kerberos realm name need not match the AFS cell name. <b>klog.krb5</b> will request a ticket for the principal &quot;afs/<i>cell</i>&quot; where <i>cell</i> is the cell name for which the user is requesting tokens, falling back on the principal &quot;afs&quot; if that principal does not work.</p>
<p>The lifetime of the token resulting from this command is the smallest of the following:</p>
<ul> <li>The maximum ticket lifetime recorded for the &quot;afs/<i>cell</i>&quot; principal in thet Kerberos database.</li> <li>The maximum ticket lifetime recorded in the specified user's Kerberos database entry.</li>
</ul> <h2>CAUTIONS</h2>
<p>By default, this command does not create a new process authentication group (PAG); see the description of the <b>pagsh</b> command to learn about PAGs. If a cell does not use an AFS-modified login utility, users must include <b>-setpag</b> option to this command, or issue the <b>pagsh</b> command before this one, to have their tokens stored in a credential structure that is identified by PAG rather than by local UID. Users should be aware that <b>-setpag</b> will not work on some systems, most notably recent Linux systems, and using <b>pagsh</b> is preferrable and more reliable.</p>
<p>When a credential structure is identified by local UID, the potential security exposure is that the local superuser &quot;root&quot; can use the UNIX <b>su</b> command to assume any other identity and automatically inherit the tokens associated with that UID. Identifying the credential structure by PAG makes it more difficult (but not impossible) for the local superuser to obtain tokens of other users.</p>
<p>If the <b>-password</b> argument is used, the specified password cannot begin with a hyphen, because it is interpreted as another option name. Use of the <b>-password</b> argument is not recommended in any case.</p>
<p>By default, it is possible to issue this command on a properly configured NFS client machine that is accessing AFS via the NFS/AFS Translator, assuming that the NFS client machine is a supported system type. However, if the translator machine's administrator has enabled UID checking by including the <b>-uidcheck on</b> argument to the <b>fs exportafs</b> command, the command fails with an error message similar to the following:</p>

<pre>   Warning: Remote pioctl to &lt;translator_machine&gt; has failed (err=8). . .
   Unable to authenticate to AFS because a pioctl failed.
</pre>
<p>Enabling UID checking means that the credential structure in which tokens are stored on the translator machine must be identified by a UID that matches the local UID of the process that is placing the tokens in the credential structure. After the <b>klog.krb5</b> command interpreter obtains the token on the NFS client, it passes it to the remote executor daemon on the translator machine, which makes the system call that stores the token in a credential structure on the translator machine. The remote executor generally runs as the local superuser &quot;root&quot;, so in most cases its local UID (normally zero) does not match the local UID of the user who issued the <b>klog.krb5</b> command on the NFS client machine.</p>
<p>Issuing the <b>klog.krb5</b> command on an NFS client machine creates a security exposure: the command interpreter passes the token across the network to the remote executor daemon in clear text mode.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-x</b></dt> 
<dd>Appears only for backwards compatibility. Its former function is now the default behavior of this command.</dd> 
<dt><b>-principal</b> &lt;<i>user name</i>&gt;</dt> 
<dd>Specifies the user name to authenticate. If this argument is omitted, the default value is the local user name.</dd> 
<dt><b>-password</b> &lt;<i>user's password</i>&gt;</dt> 
<dd>Specifies the issuer's password (or that of the alternate user identified by the <b>-principal</b> argument). Omit this argument to have the command interpreter prompt for the password, in which case it does not echo visibly in the command shell.</dd> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Specifies the cell for which to obtain a token. During a single login session on a given machine, a user can be authenticated in multiple cells simultaneously, but can have only one token at a time for each of them (that is, can only authenticate under one identity per cell per session on a machine). It is acceptable to abbreviate the cell name to the shortest form that distinguishes it from the other cells listed in the <i>/etc/openafs/CellServDB</i> file on the client machine on which the command is issued. <p>If this argument is omitted, the command is executed in the local cell, as defined</p> </dd>
</dl> <ul> <li>First, by the value of the environment variable AFSCELL.</li> <li>Second, in the <i>/etc/openafs/ThisCell</i> file on the client machine on which the command is issued.</li>
</ul> 
<dl> 
<dt><b>-k</b> &lt;<i>realm</i>&gt;</dt> 
<dd>Obtain tickets and tokens from the &lt;<i>realm</i>&gt; Kerberos realm. If this option is not given, <b>klog.krb5</b> defaults to using the default local realm. The Kerberos realm name need not match the AFS cell name.</dd> 
<dt><b>-pipe</b></dt> 
<dd>Suppresses all output to the standard output stream, including prompts and error messages. The <b>klog.krb5</b> command interpreter expects to receive the password from the standard input stream. Do not use this argument; it is designed for use by application programs rather than human users.</dd> 
<dt><b>-silent</b></dt> 
<dd>Suppresses some of the trace messages that the <b>klog.krb5</b> command produces on the standard output stream by default. It still reports on major problems encountered.</dd> 
<dt><b>-lifetime</b> &lt;<i>ticket lifetime</i></dt> 
<dd>This option is not implemented by <b>klog.krb5</b> and has no effect.</dd> 
<dt><b>-setpag</b></dt> 
<dd>Creates a process authentication group (PAG) prior to requesting authentication. The token is associated with the newly created PAG.</dd> 
<dt><b>-tmp</b></dt> 
<dd>Creates a Kerberos-style ticket file rather than only obtaining tokens. The ticket file will be stored in the default Kerberos ticket cache location, which is usually in the <i>/tmp</i> directory of the local machine (but depends on the Kerberos implementation used).</dd> 
<dt><b>-noprdb</b></dt> 
<dd>By default, <b>klog.krb5</b> looks up the user's AFS ID in the Protection Server and associates the token with that AFS ID. This is helpful when looking at the output of commands like <b>tokens</b> but is not required. If this option is given, this behavior is suppressed and <b>klog.krb5</b> will store the token under a generic name. You may wish this if, for example, you have problems contacting the Protection Server for an AFS cell for some reason.</dd> 
<dt><b>-unwrap</b></dt> 
<dd>Normally, <b>klog.krb5</b> uses the Kerberos service ticket for the AFS principal as the AFS token. If this option is given, <b>klog.krb5</b> creates a different, simplified AFS token form based on the service ticket (the so-called &quot;rxkad 2b&quot; token). Normally, this is not necessary. However, if you are using older OpenAFS software that cannot handle large ticket sizes in conjunction with Active Directory as the Kerberos server, using <b>-unwrap</b> can shrink the AFS token size so that older software can handle it more easily.</dd> 
<dt><b>-insecure_des</b></dt> 
<dd>Configures libkrb5 to allow the use of the (insecure) single-DES encryption types. When rxkad-k5 is in use, this is not needed.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>If the <b>-tmp</b> flag is included, the following message confirms that a Kerberos ticket cache was created:</p>

<pre>   Wrote ticket file to /tmp/krb5cc_1000_rENJoZ
</pre>
<p>The path to the cache will vary, of course.</p> <h2>EXAMPLES</h2>
<p>Most often, this command is issued without arguments. The appropriate password is for the person currently logged into the local system. The ticket's lifetime is calculated as described in &quot;DESCRIPTION&quot;.</p>

<pre>   % klog.krb5
   Password for user@EXAMPLE.ORG:
</pre>
<p>The following example authenticates the user as admin in the Example Corporation's test cell:</p>

<pre>   % klog.krb5 -principal admin -cell test.example.com
   Password for admin@EXAMPLE.COM:
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b>aklog</b>(1), <b>fs_exportafs</b>(1), <b><a href="/docs/linux/man/1-pagsh/">pagsh</a></b>(1), <b>tokens</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
