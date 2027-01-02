---
title: "pagsh.openafs(1)"
name: "pagsh-openafs"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pagsh-openafs/"
description: "pagsh, pagsh.krb – Creates a new PAG"
---

<p>pagsh, pagsh.krb – Creates a new PAG</p> <h2>SYNOPSIS</h2>
<p>pagsh</p><p>pagsh.krb</p><h2>DESCRIPTION</h2>
<p>The <b>pagsh</b> command creates a new command shell (owned by the issuer of the command) and associates a new <i>process authentication group</i> (PAG) with the shell and the user. A PAG is a number guaranteed to identify the issuer of commands in the new shell uniquely to the local Cache Manager. The PAG is used, instead of the issuer's UNIX UID, to identify the issuer in the credential structure that the Cache Manager creates to track each user.</p>
<p>Any tokens acquired subsequently (presumably for other cells) become associated with the PAG, rather than with the user's UNIX UID. This method for distinguishing users has two advantages:</p>
<ul> <li>It means that processes spawned by the user inherit the PAG and so share the token; thus they gain access to AFS as the authenticated user. In many environments, for example, printer and other daemons run under identities (such as the local superuser &quot;root&quot;) that the AFS server processes recognize only as &quot;anonymous&quot;. Unless PAGs are used, such daemons cannot access files in directories whose access control lists (ACLs) do not extend permissions to the system:anyuser group.</li> <li>It closes a potential security loophole: UNIX allows anyone already logged in as the local superuser &quot;root&quot; on a machine to assume any other identity by issuing the UNIX <b>su</b> command. If the credential structure is identified by a UNIX UID rather than a PAG, then the local superuser &quot;root&quot; can assume a UNIX UID and use any tokens associated with that UID. Use of a PAG as an identifier eliminates that possibility.</li>
</ul>
<p>The (mostly obsolete) <b>pagsh.krb</b> command is the same as <b>pagsh</b> except that it also sets the KRBTKFILE environment variable, which controls the default Kerberos v4 ticket cache, to <i>/tmp/tktpX</i> where <i>X</i> is the number of the user's PAG. This is only useful for AFS cells still using Kerberos v4 outside of AFS and has no effect for cells using Kerberos v5 and <b>aklog</b> or <b>klog.krb5</b>.</p> <h2>CAUTIONS</h2>
<p>Each PAG created uses two of the memory slots that the kernel uses to record the UNIX groups associated with a user. If none of these slots are available, the <b>pagsh</b> command fails. This is not a problem with most operating systems, which make at least 16 slots available per user.</p>
<p>In cells that do not use an AFS-modified login utility, use this command to obtain a PAG before issuing the <b>klog</b> command (or include the <b>-setpag</b> argument to the <b>klog</b> command). If a PAG is not acquired, the Cache Manager stores the token in a credential structure identified by local UID rather than PAG. This creates the potential security exposure described in &quot;DESCRIPTION&quot;.</p>
<p>If users of NFS client machines for which AFS is supported are to issue this command as part of authenticating with AFS, do not use the <b>fs</b> <b>exportafs</b> command's <b>-uidcheck on</b> argument to enable UID checking on NFS/AFS Translator machines. Enabling UID checking prevents this command from succeeding. See <b>klog</b>(1).</p>
<p>If UID checking is not enabled on Translator machines, then by default it is possible to issue this command on a properly configured NFS client machine that is accessing AFS via the NFS/AFS Translator, assuming that the NFS client machine is a supported system type. The <b>pagsh</b> binary accessed by the NFS client must be owned by, and grant setuid privilege to, the local superuser &quot;root&quot;. The complete set of mode bits must be &quot;-rwsr-xr-x&quot;. This is not a requirement when the command is issued on AFS client machines.</p>
<p>However, if the translator machine's administrator has enabled UID checking by including the <b>-uidcheck on</b> argument to the <b>fs exportafs</b> command, the command fails with an error message similar to the following:</p>

<pre>   Warning: Remote setpag to &lt;translator_machine&gt; has failed (err=8). . .
   setpag: Exec format error
</pre> <h2>EXAMPLES</h2>
<p>In the following example, the issuer invokes the C shell instead of the default Bourne shell:</p>

<pre>   # pagsh -c /bin/csh
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b>aklog</b>(1), <b>fs_exportafs</b>(1), <b>klog</b>(1), <b>tokens</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
