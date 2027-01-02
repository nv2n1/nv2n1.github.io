---
title: "datalad-sshrun(1)"
name: "datalad-sshrun"
section: "1"
letter: "d"
url: "/docs/linux/man/1-datalad-sshrun/"
description: "datalad sshrun – run command on remote machines via SSH."
---

<p><b>datalad sshrun</b> - run command on remote machines via SSH.</p> <h2>SYNOPSIS</h2>
<pre><code>datalad sshrun [-h] [-p PORT] [-4] [-6] [-o OPTION] [-n] [--version] login cmd</code></pre><h2>DESCRIPTION</h2>
<p>This is a replacement for a small part of the functionality of SSH. In addition to SSH alone, this command can make use of datalad's SSH connection management. Its primary use case is to be used with Git as 'core.sshCommand' or via &quot;GIT_SSH_COMMAND&quot;.</p>
<p>Configure `datalad.ssh.identityfile` to pass a file to the ssh's -i option.</p> <h2>OPTIONS</h2>
<dl> 
<dt>login</dt> 
<dd>[user@]hostname.</dd> 
<dt>cmd</dt> 
<dd>command for remote execution.  </dd> 
<dt><b>-h</b>, <b>--help</b>, <b>--help-np</b></dt> 
<dd>show this help message. --help-np forcefully disables the use of a pager for displaying the help message</dd> 
<dt><b>-p</b> <i>PORT</i>, <b>--port</b> <i>PORT</i></dt> 
<dd>port to connect to on the remote host.</dd> 
<dt><b>-4</b></dt> 
<dd>use IPv4 addresses only.</dd> 
<dt><b>-6</b></dt> 
<dd>use IPv6 addresses only.</dd> 
<dt><b>-o</b> OPTION</dt> 
<dd>configuration option passed to SSH.</dd> 
<dt><b>-n</b></dt> 
<dd>Do not connect stdin to the process.</dd> 
<dt><b>--version</b></dt> 
<dd>show the module and its version which provides the command</dd>
</dl> <h2>AUTHORS</h2><p> datalad is developed by The DataLad Team and Contributors &lt;team@datalad.org&gt;.</p>
