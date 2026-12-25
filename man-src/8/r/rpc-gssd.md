---
title: "rpc.gssd(8)"
name: "rpc-gssd"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rpc-gssd/"
description: "rpc.gssd – RPCSEC_GSS daemon"
---

<p>rpc.gssd – RPCSEC_GSS daemon</p> <h2>SYNOPSIS</h2>
<pre><code>rpc.gssd [-DfMnlvrHC] [-k keytab]
    [-p pipefsdir] [-d ccachedir] [-t
    timeout] [-T timeout] [-U timeout]
    [-R realm]</code></pre><h2>INTRODUCTION</h2>
<p>The RPCSEC_GSS protocol, defined in RFC 5403, is used to provide strong security for RPC-based protocols such as NFS.</p>
<p>Before exchanging RPC requests using RPCSEC_GSS, an RPC client must establish a GSS <i>security context</i>. A security context is shared state on each end of a network transport that enables GSS-API security services.</p>
<p>Security contexts are established using <i>security credentials</i>. A credential grants temporary access to a secure network service, much as a railway ticket grants temporary access to use a rail service.</p>
<p>A user typically obtains a credential by providing a password to the <b><a href="/docs/linux/man/1-kinit/">kinit</a></b>(1) command, or via a PAM library at login time. A credential acquired with a <i>user principal</i> is known as a <i>user credential</i> (see <b><a href="/docs/linux/man/1-kerberos/">kerberos</a></b>(1) for more on principals).</p>
<p>Certain operations require a credential that represents no particular user or represents the host itself. This kind of credential is called a <i>machine credential</i>.</p>
<p>A host establishes its machine credential using a <i>service principal</i> whose encrypted password is stored in a local file known as a <i>keytab</i>. A machine credential remains effective without user intervention as long as the host can renew it.</p>
<p>Once obtained, credentials are typically stored in local temporary files with well-known pathnames.</p> <h2>DESCRIPTION</h2>
<p>To establish GSS security contexts using these credential files, the Linux kernel RPC client depends on a userspace daemon called <b>rpc.gssd</b>. The <b>rpc.gssd</b> daemon uses the rpc_pipefs filesystem to communicate with the kernel.</p> <h3>User Credentials</h3>
<p>When a user authenticates using a command such as <b><a href="/docs/linux/man/1-kinit/">kinit</a></b>(1), the resulting credential is stored in a file with a well-known name constructed using the user's UID.</p>
<p>To interact with an NFS server on behalf of a particular Kerberos-authenticated user, the Linux kernel RPC client requests that <b>rpc.gssd</b> initialize a security context with the credential in that user's credential file.</p>
<p>Typically, credential files are placed in <i>/tmp</i>. However, <b>rpc.gssd</b> can search for credential files in more than one directory. See the description of the <b>-d</b> option for details.</p> <h3>Machine Credentials</h3>
<p><b>rpc.gssd</b> searches the default keytab, <i>/etc/krb5.keytab</i>, in the following order for a principal and password to use when establishing the machine credential. For the search, rpc.gssd replaces &lt;hostname&gt; and &lt;REALM&gt; with the local system's hostname and Kerberos realm.</p>
<p> <br/> &lt;HOSTNAME&gt;$@&lt;REALM&gt; <br/> root/&lt;hostname&gt;@&lt;REALM&gt; <br/> nfs/&lt;hostname&gt;@&lt;REALM&gt; <br/> host/&lt;hostname&gt;@&lt;REALM&gt; <br/> root/&lt;anyname&gt;@&lt;REALM&gt; <br/> nfs/&lt;anyname&gt;@&lt;REALM&gt; <br/> host/&lt;anyname&gt;@&lt;REALM&gt;</p>
<p>rpc.gssd selects one of the &lt;anyname&gt; entries if it does not find a service principal matching the local hostname, e.g. if DHCP assigns the local hostname dynamically. The &lt;anyname&gt; facility enables the use of the same keytab on multiple systems. However, using the same service principal to establish a machine credential on multiple hosts can create unwanted security exposures and is therefore not recommended.</p>
<p>Note that &lt;HOSTNAME&gt;$@&lt;REALM&gt; is a user principal that enables Kerberized NFS when the local system is joined to an Active Directory domain using Samba. The keytab provides the password for this principal.</p>
<p>You can specify a different keytab by using the <b>-k</b> option if <i>/etc/krb5.keytab</i> does not exist or does not provide one of these principals.</p> <h3>Credentials for UID 0</h3>
<p>UID 0 is a special case. By default <b>rpc.gssd</b> uses the system's machine credentials for UID 0 accesses that require GSS authentication. This limits the privileges of the root user when accessing network resources that require authentication.</p>
<p>Specify the <b>-n</b> option when starting <b>rpc.gssd</b> if you'd like to force the root user to obtain a user credential rather than use the local system's machine credential.</p>
<p>When <b>-n</b> is specified, the kernel continues to request a GSS context established with a machine credential for NFSv4 operations, such as SETCLIENTID or RENEW, that manage state. If <b>rpc.gssd</b> cannot obtain a machine credential (say, the local system has no keytab), NFSv4 operations that require machine credentials will fail.</p> <h3>Encryption types</h3>
<p>A realm administrator can choose to add keys encoded in a number of different encryption types to the local system's keytab. For instance, a host/ principal might have keys for the <b>aes256-cts-hmac-sha384-192</b>, <b>aes128-cts-hmac-sha256-128</b>, <b>aes256-cts-hmac-sha1-96</b>, and <b>aes128-cts-hmac-sha1-96</b> encryption types. This permits <b>rpc.gssd</b> to choose an appropriate encryption type that the target NFS server supports.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-D</b></dt> 
<dd>The server name passed to GSSAPI for authentication is normally the name exactly as requested. e.g. for NFS it is the server name in the &quot;servername:/path&quot; mount request. Only if this servername appears to be an IP address (IPv4 or IPv6) or an unqualified name (no dots) will a reverse DNS lookup will be performed to get the canonical server name. <p>If <b>-D</b> is present, a reverse DNS lookup will <i>always</i> be used, even if the server name looks like a canonical name. So it is needed if partially qualified, or non canonical names are regularly used.</p> <p>Using <b>-D</b> can introduce a security vulnerability, so it is recommended that <b>-D</b> not be used, and that canonical names always be used when requesting services.</p> </dd> 
<dt><b>-f</b></dt> 
<dd>Runs <b>rpc.gssd</b> in the foreground and sends output to stderr (as opposed to syslogd)</dd> 
<dt><b>-n</b></dt> 
<dd>When specified, UID 0 is forced to obtain user credentials which are used instead of the local system's machine credentials.</dd> 
<dt><b>-k </b><i>keytab</i></dt> 
<dd>Tells <b>rpc.gssd</b> to use the keys found in <i>keytab</i> to obtain machine credentials. The default value is <i>/etc/krb5.keytab</i>.</dd> 
<dt><b>-p </b><i>path</i></dt> 
<dd>Tells <b>rpc.gssd</b> where to look for the rpc_pipefs filesystem. The default value is <i>/var/lib/nfs/rpc_pipefs</i>.</dd> 
<dt><b>-d </b><i>search-path</i></dt> 
<dd>This option specifies a colon separated list of directories that <b>rpc.gssd</b> searches for credential files. The default value is <i>/tmp:/run/user/%U</i>. The literal sequence &quot;%U&quot; can be specified to substitute the UID of the user for whom credentials are being searched.</dd> 
<dt><b>-M</b></dt> 
<dd>By default, machine credentials are stored in files in the first directory in the credential directory search path (see the <b>-d</b> option). When <b>-M</b> is set, <b>rpc.gssd</b> stores machine credentials in memory instead.</dd> 
<dt><b>-v</b></dt> 
<dd>Increases the verbosity of the output (can be specified multiple times).</dd> 
<dt><b>-r</b></dt> 
<dd>If the RPCSEC_GSS library supports setting debug level, increases the verbosity of the output (can be specified multiple times).</dd> 
<dt><b>-R </b><i>realm</i></dt> 
<dd>Kerberos tickets from this <i>realm</i> will be preferred when scanning available credentials cache files to be used to create a context. By default, the default realm, as configured in the Kerberos configuration file, is preferred.</dd> 
<dt><b>-t </b><i>timeout</i></dt> 
<dd>Timeout, in seconds, for kernel GSS contexts. This option allows you to force new kernel contexts to be negotiated after <i>timeout</i> seconds, which allows changing Kerberos tickets and identities frequently. The default is no explicit timeout, which means the kernel context will live the lifetime of the Kerberos service ticket used in its creation.</dd> 
<dt><b>-T </b><i>timeout</i></dt> 
<dd>Timeout, in seconds, to create an RPC connection with a server while establishing an authenticated gss context for a user. The default timeout is set to 5 seconds. If you get messages like &quot;WARNING: can't create tcp rpc_clnt to server %servername% for user with uid %uid%: RPC: Remote system error - Connection timed out&quot;, you should consider an increase of this timeout.</dd> 
<dt><b>-U </b><i>timeout</i></dt> 
<dd>Timeout, in seconds, for upcall threads. Threads executing longer than <i>timeout</i> seconds will cause an error message to be logged. The default <i>timeout</i> is 30 seconds. The minimum is 5 seconds. The maximum is 600 seconds.</dd> 
<dt><b>-C</b></dt> 
<dd>In addition to logging an error message for threads that have timed out, the thread will be canceled and an error of -ETIMEDOUT will be reported to the kernel.</dd> 
<dt><b>-H</b></dt> 
<dd>Avoids setting $HOME to &quot;/&quot;. This allows rpc.gssd to read per user k5identity files versus trying to read /.k5identity for each user. <p>If <b>-H</b> is not set, rpc.gssd will use the first match found in /var/kerberos/krb5/user/$EUID/client.keytab and will not use a principal based on host and/or service parameters listed in $HOME/.k5identity.</p> </dd>
</dl> <h2>CONFIGURATION FILE</h2>
<p>Many of the options that can be set on the command line can also be controlled through values set in the <b>[gssd]</b> section of the <i>/etc/nfs.conf</i> configuration file. Values recognized include:</p>
<dl> 
<dt><b>verbosity</b></dt> 
<dd>Value which is equivalent to the number of <b>-v</b>.</dd> 
<dt><b>rpc-verbosity</b></dt> 
<dd>Value which is equivalent to the number of <b>-r</b>.</dd> 
<dt><b>use-memcache</b></dt> 
<dd>A Boolean flag equivalent to <b>-M</b>.</dd> 
<dt><b>use-machine-creds</b></dt> 
<dd>A Boolean flag. Setting to <b>false</b> is equivalent to giving the <b>-n</b> flag.</dd> 
<dt><b>avoid-dns</b></dt> 
<dd>Setting to <b>false</b> is equivalent to providing the <b>-D</b> flag.</dd> 
<dt><b>allowed-enctypes</b></dt> 
<dd>Allows you to restrict <b>rpc.gssd</b> to using a subset of the encryption types permitted by the kernel and the krb5 libraries. This is useful if you need to interoperate with an NFS server that does not have support for the newer SHA2 and Camellia encryption types, for example. This configuration file option does not have an equivalent command-line option.</dd> 
<dt><b>context-timeout</b></dt> 
<dd>Equivalent to <b>-t</b>.</dd> 
<dt><b>rpc-timeout</b></dt> 
<dd>Equivalent to <b>-T</b>.</dd> 
<dt><b>keytab-file</b></dt> 
<dd>Equivalent to <b>-k</b>.</dd> 
<dt><b>cred-cache-directory</b></dt> 
<dd>Equivalent to <b>-d</b>.</dd> 
<dt><b>preferred-realm</b></dt> 
<dd>Equivalent to <b>-R</b>.</dd> 
<dt><b>upcall-timeout</b></dt> 
<dd>Equivalent to <b>-U</b>.</dd> 
<dt><b>cancel-timed-out-upcalls</b></dt> 
<dd>Setting to <b>true</b> is equivalent to providing the <b>-C</b> flag.</dd> 
<dt><b>set-home</b></dt> 
<dd>Setting to <b>false</b> is equivalent to providing the <b>-H</b> flag.</dd> 
<dt><b>use-gss-proxy</b></dt> 
<dd>Setting this to 1 allows <b><a href="/docs/linux/man/8-gssproxy/">gssproxy</a></b>(8) to intercept GSSAPI calls and service them on behalf of <b>rpc.gssd</b>, enabling certain features such as keytab-based client initiation. Note that this is unrelated to the functionality that <b><a href="/docs/linux/man/8-gssproxy/">gssproxy</a></b>(8) provides on behalf of the NFS server. For more information, see <b>https://github.com/gssapi/gssproxy/blob/main/docs/NFS.md#nfs-client</b>.</dd>
</dl>
<p>In addition, the following value is recognized from the <b>[general]</b> section:</p>
<dl> 
<dt><b>pipefs-directory</b></dt> 
<dd>Equivalent to <b>-p</b>.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>rpc.svcgssd</b>(8), <b><a href="/docs/linux/man/1-kerberos/">kerberos</a></b>(1), <b><a href="/docs/linux/man/1-kinit/">kinit</a></b>(1), <b>krb5.conf</b>(5), <b><a href="/docs/linux/man/8-gssproxy/">gssproxy</a></b>(8)</p> <h2>AUTHORS</h2>
<p>Dug Song &lt;dugsong@umich.edu&gt; <br/> Andy Adamson &lt;andros@umich.edu&gt; <br/> Marius Aamodt Eriksen &lt;marius@umich.edu&gt; <br/> J. Bruce Fields &lt;bfields@umich.edu&gt;</p>
