---
title: "fs_sysname(1)"
name: "fs_sysname"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fs_sysname/"
description: "fs_sysname – Reports or sets the CPU/operating system type"
---

<p>fs_sysname – Reports or sets the CPU/operating system type</p> <h2>SYNOPSIS</h2>
<p>fs sysname [-newsys &lt;new sysname&gt;]+ [-help]</p><p>fs sy [-n &lt;new sysname&gt;]+ [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>fs sysname</b> command sets or displays the local machine's CPU/operating system type as recorded in kernel memory. The Cache Manager substitutes the string for the <i>@sys</i><i></i> variable which can occur in AFS pathnames; the <i>OpenAFS Quick Beginnings</i> and <i>OpenAFS Administration</i> <i>Guide</i> explain how using <i></i><i>@sys</i><i></i> can simplify cell configuration. It is best to use it sparingly, however, because it can make the effect of changing directories unpredictable.</p>
<p>The command always applies to the local machine only. If issued on an NFS client machine accessing AFS via the NFS/AFS Translator, the string is set or reported for the NFS client machine. The Cache Manager on the AFS client machine serving as the NFS client's NFS/AFS translator machine stores the value in its kernel memory, and so can provide the NFS client with the proper version of program binaries when the user issues commands for which the pathname to the binaries includes <i>@sys</i><i></i>. There is a separate record for each user logged into the NFS client, which implies that if a user adopts a new identity (UNIX UID) during a login session on the NFS client -- perhaps by using the UNIX <b>su</b> command -- he or she must verify that the correct string is set for the new identity also.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-newsys</b> &lt;<i>new sysname</i>&gt;</dt> 
<dd>Sets the CPU/operating system indicator string for the local machine. This option may be used multiple times in the same invocation, which sets <i>@sys</i><i></i> to an array of values. When <i></i><i>@sys</i><i></i> contains an array of values, the first value that matches a path is used. <p>If this argument is omitted, the output displays the current setting instead. AFS uses a standardized set of strings; consult the <i>OpenAFS Quick</i> <i>Beginnings</i> or <i>OpenAFS Release Notes</i>.</p> </dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>When the <b>-newsys</b> argument is omitted, the output reports the machine's system type in the following format:</p>

<pre>   Current sysname is '&lt;system_type&gt;'
</pre>
<p>When the <b>-newsys</b> argument is included, the output is the following:</p>

<pre>   fs: new sysname list set.
</pre> <h2>EXAMPLES</h2>
<p>The following example shows the output produced on a Sun Netra T1 running Solaris 10:</p>

<pre>   % fs sysname
   Current sysname is 'sun4x_510'
</pre>
<p>The following command defines a machine to be a IBM RS/6000 running AIX 4.2:</p>

<pre>   % fs sysname -newsys rs_aix42
</pre>
<p>The following command defines a machine to be Mac OS X PPC and a custom type 'foo'. The second command queries the new sysname:</p>

<pre>   % fs sysname -newsys ppc_darwin_80 -newsys foo
   fs: new sysname list set.
   % fs sysname
   Current sysname list is 'ppc_darwin_80' 'foo'
</pre>
<p>If <i>@sys</i><i></i> is &quot;ppc_darwin_80 foo&quot;, then &quot;cd @sys&quot; will try to change to the &quot;ppc_darwin_80&quot; directory. If the &quot;ppc_darwin_80&quot; directory doesn't exist, then the &quot;foo&quot; directory is tried.</p> <h2>PRIVILEGE REQUIRED</h2>
<p>To display the current setting, no privilege is required. To include the <b>-newsys</b> argument on an AFS client machine, the issuer must be logged in as the local superuser &quot;root&quot;.</p> <h2>SEE ALSO</h2>
<p><b>fs_exportafs</b>(1), <b>sys</b>(1)</p>
<p>The <i>OpenAFS Quick Start Guide</i> at &lt;http://docs.openafs.org/QuickStartUnix/&gt;.</p>
<p>The <i>OpenAFS Administration Guide</i> &lt;http://docs.openafs.org/AdminGuide/&gt;.</p>
<p>For the list of assigned standard sysname values, see &lt;http://grand.central.org/numbers/systypes.html&gt;</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
