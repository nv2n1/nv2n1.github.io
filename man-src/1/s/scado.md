---
title: "scado(1)"
name: "scado"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scado/"
description: "scado – Script Capability Ambient DO"
---

<p>scado – Script Capability Ambient DO</p> <h2>SYNOPSIS</h2>
<pre><code>scado -D | -e | -l
scado -u command | -U
scado -h</code></pre><h2>DESCRIPTION</h2>
<p><b>cado(1)</b> allows the system administrator to delegate capabilities to users. Users can grant a subset of these ambient capabilities to trusted programs. Each user can define their own list of trusted programs and which capabilities to grant, using a scado file. <b>cado -S</b> or <b>cado --scado</b> run those trusted programs without any further authentication. In this way it is also possible to run programs requiring specific capabilities within a bash script.</p>
<p><b>Scado</b> is the command a user can run to create, edit, check or delete their own scado file.</p>
<p>Each line of a scado file file has the following syntax: <br/>
</p>
<p><i>path_of_the_executable_file : capability_list</i></p><p><br/>
or
</p><p><i>path_of_the_executable_file : capability_list : sha256_digest_of_the_executable</i></p><p><br/>
(See the EXAMPLES section at the end of the man page for more info. All the trailing part of a line following a # sign is a comment.).</p><p>The <i>path_of_the_executable_file</i> must be absolute.</p>
<p>The <i>capability_list</i> is a comma separated list of capability names or capability masks. For brevity, the <b>cap_</b> prefix of capabilities names can be omitted (e.g. <b>net_admin</b> and <b>cap_net_admin</b> have the same meaning).</p>
<p>The <i>sha256_digest_of_the_executable</i> prevents <i>TOCTTOU</i> attacks. When a user wants to run the file at <i>path_of_the_executable_file</i> granting it some of the capabilities in the <i>capability_list</i>, the permission is denied if its sha256 digest does not match <i>sha256_digest_of_the_executable</i>.</p>
<p>If there are only two colon (<b>:</b>) separated fields in a line, it means that the user trusts a priori the integrity of the file whose pathname is <i>path_of_the_executable_file</i>. It can be, for example, a program in /bin or /usr/bin not modifiable by users.</p>
<p>If there are three fields (i.e. two colon characters), it means that the user wants the cryptographic digest check on the executable file integrity. When a user edits their scado file, if the field (<i>sha256_digest_of_the_executable</i>) is empty, <b>scado</b> computes it automatically when the scado file is saved.</p>
<p><b>Scado</b> asks for user authentication by PAM to confirm any modification of the scado file.</p>
<p>There is also a <i>TOCTTOU</i> protection at running time: cado -S copies the executable file in a safe place, where the user cannot change it, and runs it only if the integrity check on it succeeds. The user (or a malicious intruder acting as the user) cannot modify the file after the integrity check has completed and before the program is loaded.</p>
 <h2>OPTIONS</h2>
<p><i>scado</i> accepts the following options:</p>
<dl> 
<dt><b>-l</b></dt> 
 
<dt><b>--list</b></dt> 
<dd>Display the current scado file. The actual file in the file system is not accessible by unprivileged users, for security reasons.</dd> 
<dt><b>-e</b></dt> 
 
<dt><b>--edit</b></dt> 
<dd>Edit the scado file of the current user using the editor specified by either the <b>VISUAL</b> or the <b>EDITOR</b> environment variable (checked in that order). After you exit from the editor, the modified file will be installed automatically.</dd> 
<dt><b>-D</b></dt> 
 
<dt><b>--delete</b></dt> 
<dd>Delete the current user's scado file.</dd> 
<dt><b>-u</b> <i>command</i></dt> 
 
<dt><b>--update</b> <i>command</i></dt> 
<dd>Recompute the hash of the line which starts with <i>command</i>.</dd> 
<dt><b>-U</b></dt> 
 
<dt><b>--update-all</b></dt> 
<dd>Update all the digest entries.</dd> 
<dt><b>-h</b></dt> 
 
<dt><b>--help</b></dt> 
<dd>print a short usage banner and exit.  </dd>
</dl> <h2>EXCEPTIONS FILES EXAMPLES</h2>
<p>Allow <b>cado -S</b> to run /bin/ping providing it with the cap_net_raw capability, without any integrity check:</p>
<p>/bin/ping : cap_net_raw</p>

<p>Allow the activation of ping with cap_net_raw provided it has a specific SHA256 digest</p>
<p>/bin/ping : cap_net_raw : dcb237f1cb20ee7b1550900d1b524c554063fd17fc673c56d341736ced6bed4b</p>

<p>Compute the SHA256 digest of (the current version of) ping so, allow the activation of ping with cap_net_raw provided it has not been modified.</p>
<p>/bin/ping : cap_net_raw :</p>

<p>If one of the example lines here above has been inserted in the user scado file using <b>scado -e</b>, it is possible to execute ping as follows:</p>
<p>cado -S cap_net_raw /bin/ping</p>
 <h2>SEE ALSO</h2>
<p><b>cado</b>(1), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)</p>
