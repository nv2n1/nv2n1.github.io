---
title: "nfsidmap(8)"
name: "nfsidmap"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nfsidmap/"
description: "nfsidmap – The NFS idmapper upcall program"
---

<p>nfsidmap – The NFS idmapper upcall program</p> <h2>SYNOPSIS</h2>
<pre><code>nfsidmap [-v] [-t timeout] key desc
  
  nfsidmap [-v] [-c]
  
  nfsidmap [-v] [-u|-g|-r user]
  
  nfsidmap -d
  
  nfsidmap -l
  
  nfsidmap -h</code></pre><h2>DESCRIPTION</h2>
<p>The NFSv4 protocol represents the local system's UID and GID values on the wire as strings of the form <i>user@domain</i>. The process of translating from UID to string and string to UID is referred to as &quot;ID mapping.&quot;</p>
<p>The system derives the <i>user</i> part of the string by performing a password or group lookup. The lookup mechanism is configured in <i>/etc/idmapd.conf</i>.</p>
<p>By default, the <i>domain</i> part of the string is the system's DNS domain name. It can also be specified in <i>/etc/idmapd.conf</i> if the system is multi-homed, or if the system's DNS domain name does not match the name of the system's Kerberos realm.</p>
<p>When the domain is not specified in <i>/etc/idmapd.conf</i> the local DNS server will be queried for the <i>_nfsv4idmapdomain</i> text record. If the record exists that will be used as the domain. When the record does not exist, the domain part of the DNS domain will used.</p>
<p>The <i>/usr/sbin/nfsidmap</i> program performs translations on behalf of the kernel. The kernel uses the request-key mechanism to perform an upcall. <i>/usr/sbin/nfsidmap</i> is invoked by /sbin/request-key, performs the translation, and initializes a key with the resulting information. The kernel then caches the translation results in the key.</p>
<p><i>nfsidmap</i> can also clear cached ID map results in the kernel, or revoke one particular key. An incorrect cached key can result in file and directory ownership reverting to &quot;nobody&quot; on NFSv4 mount points.</p>
<p>In addition, the <b>-d</b> and <b>-l</b> options are available to help diagnose misconfigurations. They have no effect on the keyring containing ID mapping results.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>Clear the keyring of all the keys.</dd> 
<dt><b>-d</b></dt> 
<dd>Display the system's effective NFSv4 domain name on <i>stdout</i>.</dd> 
<dt><b>-g user</b></dt> 
<dd>Revoke the gid key of the given user.</dd> 
<dt><b>-h</b></dt> 
<dd>Display usage message.</dd> 
<dt><b>-l</b></dt> 
<dd>Display on <i>stdout</i> all keys currently in the keyring used to cache ID mapping results. These keys are visible only to the superuser.</dd> 
<dt><b>-r user</b></dt> 
<dd>Revoke both the uid and gid key of the given user.</dd> 
<dt><b>-t timeout</b></dt> 
<dd>Set the expiration timer, in seconds, on the key. The default is 600 seconds (10 mins).</dd> 
<dt><b>-u user</b></dt> 
<dd>Revoke the uid key of the given user.</dd> 
<dt><b>-v</b></dt> 
<dd>Increases the verbosity of the output to syslog (can be specified multiple times).</dd>
</dl> <h2>CONFIGURING</h2>
<p>The file <i>/etc/request-key.conf</i> will need to be modified so <i>/sbin/request-key</i> can properly direct the upcall. The following line should be added before a call to keyctl negate:</p>
<p>create	id_resolver	*	*	/usr/sbin/nfsidmap -t 600 %k %d</p>
<p>This will direct all id_resolver requests to the program <i>/usr/sbin/nfsidmap.</i> The <b>-t 600</b> defines how many seconds into the future the key will expire. This is an optional parameter for <i>/usr/sbin/nfsidmap</i> and will default to 600 seconds when not specified.</p>
<p>The idmapper system uses four key descriptions:</p>
<p>	 uid: Find the UID for the given user <br/> gid: Find the GID for the given group <br/> user: Find the user name for the given UID <br/> group: Find the group name for the given GID</p>
<p>You can choose to handle any of these individually, rather than using the generic upcall program. If you would like to use your own program for a uid lookup then you would edit your request-key.conf so it looks similar to this:</p>
<p>create	id_resolver	uid:*	*	/some/other/program %k %d <br/> create	id_resolver	*		*	/usr/sbin/nfsidmap %k %d</p>
<p>Notice that the new line was added above the line for the generic program. request-key will find the first matching line and run the corresponding program. In this case, /some/other/program will handle all uid lookups, and /usr/sbin/nfsidmap will handle gid, user, and group lookups.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/idmapd.conf</i></dt> 
<dd>ID mapping configuration file</dd> 
<dt><i>/etc/request-key.conf</i></dt> 
<dd>Request key configuration file</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>idmapd.conf</b>(5), <b><a href="/docs/linux/man/8-request-key/">request-key</a></b>(8)</p> <h2>AUTHOR</h2>
<p>Bryan Schumaker, &lt;bjschuma@netapp.com&gt;</p>
