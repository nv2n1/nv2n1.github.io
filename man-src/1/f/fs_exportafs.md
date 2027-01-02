---
title: "fs_exportafs(1)"
name: "fs_exportafs"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fs_exportafs/"
description: "fs_exportafs – Configures export of AFS to clients of other file systems"
---

<p>fs_exportafs – Configures export of AFS to clients of other file systems</p> <h2>SYNOPSIS</h2>
<p>fs exportafs -type &lt;exporter name&gt; [-start &lt;start/stop translator (on | off)&gt;] [-convert &lt;convert from afs to unix mode (on | off)&gt;] [-uidcheck &lt;run on strict 'uid check' mode (on | off)&gt;] [-submounts &lt;allow nfs mounts to subdirs of /afs/.. (on | off)&gt;] [-clipags &lt;use client-assigned PAGs (on | off)&gt;] [-pagcb &lt;callback clients to get creds (on | off)&gt;] [-help]</p><p>fs exp -t &lt;exporter name&gt; [-st &lt;start/stop translator (on | off)&gt;] [-co &lt;convert from afs to unix mode (on | off)&gt;] [-u &lt;run on strict 'uid check' mode (on | off)&gt;] [-su &lt;allow nfs mounts to subdirs of /afs/.. (on | off)&gt;] [-cl &lt;use client-assigned PAGs (on | off)&gt;] [-p &lt;callback clients to get creds (on | off)&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>fs exportafs</b> command sets (if the <b>-start</b> argument is provided) or reports (if it is omitted) whether the machine can reexport the AFS filespace to clients of a non-AFS file system. To control certain features of the translation protocol, use the following arguments:</p>
<ul> <li>To control whether the UNIX group and other mode bits on an AFS file or directory are set to match the owner mode bits when it is exported to the non-AFS file system, use the <b>-convert</b> argument.</li> <li>To control whether tokens can be placed in a credential structure identified by a UID that differs from the local UID of the entity that is placing the tokens in the structure, use the <b>-uidcheck</b> argument. The most common use is to control whether issuers of the <b>knfs</b> command can specify a value for its <b>-id</b> argument that does not match their local UID on the NFS/AFS translator machine.</li> <li>To control whether users can create mounts in the non-AFS filespace to an AFS directory other than <i>/afs</i>, use the <b>-submounts</b> argument.</li>
</ul> <h2>OPTIONS</h2>
<dl> 
<dt><b>-type</b> &lt;<i>exporter name</i>&gt;</dt> 
<dd>Names the alternate file system to which to reexport the AFS filespace. The only acceptable value is &quot;nfs&quot;, in lowercase letters only.</dd> 
<dt><b>-start</b> &lt;on | off&gt;</dt> 
<dd>Enables the local machine to reexport the AFS filespace if the value is &quot;on&quot;, or disables it if the value is &quot;off&quot;. Omit this argument to report the current setting for all of the configurable parameters.</dd> 
<dt><b>-convert</b> &lt;on | off&gt;</dt> 
<dd>Controls the setting of the UNIX group and other mode bits on AFS files and directories exported to the non-AFS file system. If the value is &quot;on&quot;, they are set to match the <b>owner</b> mode bits. If the value is &quot;off&quot;, the bits are not changed. If this argument is omitted, the default value is &quot;on&quot;.</dd> 
<dt><b>-uidcheck</b> &lt;on | off&gt;</dt> 
<dd>Controls whether tokens can be placed in a credential structure identified by a UID that differs from the local UID of the entity that is placing the tokens in the structure.</dd>
</dl> <ul> <li>If the value is on, the UID that identifies the credential structure must match the local UID. <p>With respect to the <b>knfs</b> command, this value means that the value of <b>-id</b> argument must match the issuer's local UID on the translator machine. In practice, this setting makes it pointless to include the <b>-id</b> argument to the <b>knfs</b> command, because the only acceptable value (the issuer's local UID) is already used when the <b>-id</b> argument is omitted.</p> <p>Enabling UID checking also makes it impossible to issue the <b>klog</b> and <b>pagsh</b> commands on a client machine of the non-AFS file system even though it is a system type supported by AFS. For an explanation, see <b>klog</b>(1).</p> </li> <li>If the value is off (the default), tokens can be assigned to a local UID in the non-AFS file system that does not match the local UID of the entity assigning the tokens. <p>With respect to the <b>knfs</b> command, it means that the issuer can use the <b>-id</b> argument to assign tokens to a local UID on the NFS client machine that does not match his or her local UID on the translator machine. (An example is assigning tokens to the MFS client machine's local superuser &quot;root&quot;.) This setting allows more than one issuer of the <b>knfs</b> command to make tokens available to the same user on the NFS client machine. Each time a different user issues the <b>knfs</b> command with the same value for the <b>-id</b> argument, that user's tokens overwrite the existing ones. This can result in unpredictable access for the user on the NFS client machine.</p> </li>
</ul> 
<dl> 
<dt><b>-submounts</b> &lt;on | off&gt;</dt> 
<dd>Controls whether a user of the non-AFS filesystem can mount any directory in the AFS filespace other than the top-level <i>/afs</i> directory. If the value is &quot;on&quot;, such submounts are allowed. If the value is &quot;off&quot;, only mounts of the <i>/afs</i> directory are allowed. If this argument is omitted, the default value is &quot;off&quot;.</dd> 
<dt><b>-clipags</b> &lt;on | off&gt;</dt> 
<dd>Turning on this option enables support for &quot;client-assigned PAGs&quot;. With client-assigned PAGs, an NFS client can manage its own AFS pags, and inform the NFS translator machine what PAG we are using, instead of the NFS translator machine keeping track of PAGs. An NFS client machine can do this if it has the &quot;afspag&quot; kernel module loaded, which tracks PAGs but otherwise does not implement AFS functionality, and forwards all requests to the NFS translator machine. <p>You should only turn on this option if you are making use of client-assigned PAGs, and you trust the NFS client machines making use of the translator. This option is off by default.</p> </dd> 
<dt><b>-pagcb</b> &lt;on | off&gt;</dt> 
<dd>Turning on this option means that the NFS translator machine will contact new NFS clients in order to obtain their credentials and sysnames. This option can be useful so that client credentials are not lost if the translator machine is rebooted, or if an NFS client is &quot;moved&quot; to using a different translator. This functionality will only work with NFS clients that are also running the &quot;afspag&quot; kernel module. <p>Using this option with NFS clients not running with the &quot;afspag&quot; kernel module would cause long timeouts when the translator machine attempts to contact the client to obtain its credentials and sysname list. This option is off by default.</p> </dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>If the machine is not even configured as a server of the non-AFS file system, the following message appears:</p>

<pre>   Sorry, the &lt;file_system&gt;-exporter type is currently not supported on
   this AFS client
</pre>
<p>If the machine is configured as a server of the non-AFS file system but is not currently enabled to reexport AFS to it (because the <b>-start</b> argument to this command is not set to &quot;on&quot;), the message is as follows:</p>

<pre>   '&lt;file_system&gt;' translator is disabled
</pre>
<p>If the machine is enabled to reexport AFS, the following message precedes messages that report the settings of the other parameters.</p>

<pre>   '&lt;file_system&gt;' translator is enabled with the following options:
</pre>
<p>The following messages indicate that the <b>-convert</b> argument is set to &quot;on&quot; or &quot;off&quot; respectively:</p>

<pre>   Running in convert owner mode bits to world/other mode
   Running in strict unix mode
</pre>
<p>The following messages indicate that the <b>-uidcheck</b> argument is set to &quot;on&quot; or &quot;off&quot; respectively:</p>

<pre>   Running in strict 'passwd sync' mode
   Running in no 'passwd sync' mode
</pre>
<p>The following messages indicate that the <b>-submounts</b> argument is set to &quot;on&quot; or &quot;off&quot; respectively:</p>

<pre>   Allow mounts of /afs/.. subdirs
   Only mounts to /afs allowed
</pre> <h2>EXAMPLES</h2>
<p>The following example shows that the local machine can export AFS to NFS client machines.</p>

<pre>   % fs exportafs nfs
   'nfs' translator is enabled with the following options:
        Running in convert owner mode bits to world/other mode
        Running in no 'passwd sync' mode
        Only mounts to /afs allowed
</pre>
<p>The following example enables the machine as an NFS server and converts the UNIX group and other mode bits on exported AFS directories and files to match the UNIX owner mode bits.</p>

<pre>   % fs exportafs -type nfs -start on -convert on
</pre>
<p>The following example disables the machine from reexporting AFS to NFS client machines:</p>

<pre>   % fs exportafs -type nfs -start off
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be logged in as the local superuser root.</p> <h2>SEE ALSO</h2>
<p><b>klog</b>(1), <b>knfs</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
