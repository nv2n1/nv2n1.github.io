---
title: "kw-ssh(1)"
name: "kw-ssh"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kw-ssh/"
description: "kw-ssh – Access remote via ssh -"
---

<p>kw-ssh - Access remote via ssh -</p> <h2>SYNOPSIS</h2>
<pre><code>kw (s | ssh) [(-s | --script) &lt;script-path&gt;] [--verbose]
kw (s | ssh) [(-c | --command) &lt;string-command&gt;] [--verbose]
kw (s | ssh) [(-r | --remote) &lt;&lt;USER@IP&gt;:PORT | CONFIG_HOST_NAME&gt;] [--verbose]
kw (s | ssh) --send &lt;from-local-path&gt; [--to &lt;to-remote-path&gt;] [--verbose]
kw (s | ssh) --get &lt;from-remote-path&gt; [--to &lt;to-local-path&gt;] [--verbose]</code></pre><h2>DESCRIPTION</h2> <p>Ssh into any machine reachable via the network. The <b>--script</b> parameter expects a bash script as a parameter to evaluate it in the target machine. The <b>--command</b> parameter expects a command to be executed inside of target machine.</p><h2>OPTIONS</h2> <dl> 
<dt><b>-c &lt;string-command&gt;, --command &lt;string-command&gt;:</b></dt> 
<dd>Receives a bash <i>&lt;string-command&gt;</i> to be executed remotely in the target machine.</dd> 
<dt><b>-s &lt;script-path&gt;, --script &lt;script-path&gt;:</b></dt> 
<dd>Receives the <i>&lt;script-path&gt;</i> of a local script to be run remotely.</dd> 
<dt><b>-r &lt;&lt;USER@IP&gt;:PORT | CONFIG_HOST_NAME&gt;, --remote &lt;&lt;USER@IP&gt;:PORT | CONFIG_HOST_NAME&gt;:</b></dt> 
<dd>Uses parameter to ssh into the target machine</dd> 
<dt><b>--verbose:</b></dt> 
<dd>Verbose mode is an option that causes the kw program to display debug messages to track its progress. This functionality is very useful during the debugging process, allowing you to identify possible errors more easily.</dd> 
<dt><b>--send &lt;from-local-path&gt; --to &lt;to-remote-path&gt;:</b></dt> 
<dd>Transfers a file or directory located in <i>&lt;from-local-path&gt;</i> to the remote destination specified in <i>&lt;remote-path&gt;</i>. If the user does not supply the <b>--to</b> option, the file or directory specified in <i>&lt;from-local-path&gt;</i> will be transferred to the user's home folder on the remote destination.</dd> 
<dt><b>--get &lt;from-remote-path&gt; --to &lt;to-local-path&gt;:</b></dt> 
<dd>Gets a file or directory from the specified remote path <i>&lt;from-remote-path&gt;</i> and saves it to the local machine at the specified path <i>&lt;to-local-path&gt;</i>. When the user does not specify the <b>--to</b> option, the default destination directory is automatically set to the current directory where the user is located.</dd>
</dl><h2>EXAMPLES</h2>
<p>For these examples, we assume that the relevant fields in your configuration files (located by default in <b>.kw/</b>) have already been setup. We recommend the use of <b>kw config</b> for managing your local and global configurations.</p>
<p>After you start your VM you can ssh into it with:</p> 
<pre>kw s -c &quot;dmesg -wH&quot;
kw s
</pre>
<p>If you want to send a file or directory to a remote machine:</p> 
<pre>kw s --send /path/to/file/or/folder --to /tmp/
</pre>
<p>If you want to get a file or directory from a remote machine:</p> 
<pre>kw s --get /path/to/file/or/folder --to /path/to/save
</pre>
