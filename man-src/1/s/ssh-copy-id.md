---

title: "ssh-copy-id(1)"
name: "ssh-copy-id"
section: "1"
letter: "s"
url: "/docs/linux/man/1-ssh-copy-id/"
description: "ssh-copy-id – use locally available keys to authorise logins on a remote machine"
---

<p><code>ssh-copy-id</code> – use locally available keys to authorise logins on a remote machine</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ssh-copy-id</code></td> <td>[<code>-f</code>] [<code>-n</code>] [<code>-s</code>] [<code>-x</code>] [<code>-i</code> [<var>identity_file</var>]] [<code>-t</code> <var>target_path</var>] [<code>-F</code> <var>ssh_config</var>] [[<code>-o</code> <var>ssh_option</var>] ...] [<code>-p</code> <var>port</var>] [<var>user</var>@]<var>hostname</var></td> </tr>
</table><table> <tr> <td><code>ssh-copy-id</code></td> <td><code>-h</code> | <code>-</code>? <br/> </td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>ssh-copy-id</code> is a script that uses <a href="/docs/linux/man/1-ssh/">ssh</a>(1) to log into a remote machine (presumably using a login password, so password authentication should be enabled, unless you've done some clever use of multiple identities). It assembles a list of one or more fingerprints (as described below) and tries to log in with each key, to see if any of them are already installed (of course, if you are not using <a href="/docs/linux/man/1-ssh-agent/">ssh-agent</a>(1) this may result in you being repeatedly prompted for pass-phrases). It then assembles a list of those that failed to log in and, using <a href="/docs/linux/man/1-ssh/">ssh</a>(1), enables logins with those keys on the remote server. By default it adds the keys by appending them to the remote user's ~/.ssh/authorized_keys (creating the file, and directory, if necessary). It is also capable of detecting if the remote system is a NetScreen, and using its ‘<code>set ssh pka-dsa key ...</code>’ command instead.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-i</code> [<var>identity_file</var>]</dt> 
<dd>Use only the key(s) contained in <var>identity_file</var> (rather than looking for identities via <a href="/docs/linux/man/1-ssh-add/">ssh-add</a>(1) or in the <code>default_ID_file</code>). If the filename does not end in .pub this is added. If the filename is omitted, the <code>default_ID_file</code> is used. <p>Note that this can be used to ensure that the keys copied have the comment one prefers and/or extra options applied, by ensuring that the key file has these set as preferred before the copy is attempted.</p> </dd> 
<dt><code>-f</code></dt> 
<dd>Forced mode: doesn't check if the keys are present on the remote server. This means that it does not need the private key. Of course, this can result in more than one copy of the key being installed on the remote system.</dd> 
<dt><code>-n</code></dt> 
<dd>do a dry-run. Instead of installing keys on the remote system simply prints the key(s) that would have been installed.</dd> 
<dt><code>-s</code></dt> 
<dd>SFTP mode: usually the public keys are installed by executing commands on the remote side. With this option the user's ~/.ssh/authorized_keys file will be downloaded, modified locally and uploaded with sftp. This option is useful if the server has restrictions on commands which can be used on the remote side.</dd> 
<dt><code>-t</code> <var>target_path</var></dt> 
<dd>the path on the target system where the keys should be added (defaults to &quot;.ssh/authorized_keys&quot;)</dd> 
<dt><code>-p</code> <var>port</var></dt> 
<dd>Specifies the port to connect to on the remote host.</dd> 
<dt><code>-F</code> <var>ssh_config</var>, <code>-o</code> <var>ssh_option</var></dt> 
<dd>These options are simply passed through untouched (with their argument) to ssh/sftp, allowing one to set an alternative config file, or other options, respectively. <p>Rather than specifying these as command line options, it is often better to use (per-host) settings in <a href="/docs/linux/man/1-ssh/">ssh</a>(1)'s configuration file: <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5).</p> </dd> 
<dt><code>-x</code></dt> 
<dd>This option is for debugging the <code>ssh-copy-id</code> script itself. It sets the shell's -x flag, so that you can see the commands being run.</dd> 
<dt><code>-h</code>, <code>-</code>?</dt> 
<dd>Print Usage summary</dd>
</dl>
<p>Default behaviour without <code>-i</code>, is to check if ‘<code>ssh-add -L</code>’ provides any output, and if so those keys are used. Note that this results in the comment on the key being the filename that was given to <a href="/docs/linux/man/1-ssh-add/">ssh-add</a>(1) when the key was loaded into your <a href="/docs/linux/man/1-ssh-agent/">ssh-agent</a>(1) rather than the comment contained in that file, which is a bit of a shame. Otherwise, if <a href="/docs/linux/man/1-ssh-add/">ssh-add</a>(1) provides no keys contents of the <code>default_ID_file</code> will be used.</p>
<p>The <code>default_ID_file</code> is the most recent file that matches: ~/.ssh/id*.pub, (excluding those that match ~/.ssh/*-cert.pub) so if you create a key that is not the one you want <code>ssh-copy-id</code> to use, just use <a href="/docs/linux/man/1-touch/">touch</a>(1) on your preferred key's .pub file to reinstate it as the most recent.</p> <h2>EXAMPLES</h2>
<p>If you have already installed keys from one system on a lot of remote hosts, and you then create a new key, on a new client machine, say, it can be difficult to keep track of which systems on which you've installed the new key. One way of dealing with this is to load both the new key and old key(s) into your <a href="/docs/linux/man/1-ssh-agent/">ssh-agent</a>(1). Load the new key first, without the <code>-c</code> option, then load one or more old keys into the agent, possibly by ssh-ing to the client machine that has that old key, using the <code>-A</code> option to allow agent forwarding:</p>

<p>user@newclient$ ssh-add</p>
<p>user@newclient$ ssh -A old.client</p>
<p>user@oldl$ ssh-add -c</p>
<p>... prompt for pass-phrase ...</p>
<p>user@old$ logoff</p>
<p>user@newclient$ ssh someserver</p>
<p>now, if the new key is installed on the server, you'll be allowed in unprompted, whereas if you only have the old key(s) enabled, you'll be asked for confirmation, which is your cue to log back out and run</p>

<p>user@newclient$ ssh-copy-id -i someserver</p>
<p>The reason you might want to specify the <code>-i</code> option in this case is to ensure that the comment on the installed key is the one from the .pub file, rather than just the filename that was loaded into your agent. It also ensures that only the id you intended is installed, rather than all the keys that you have in your <a href="/docs/linux/man/1-ssh-agent/">ssh-agent</a>(1). Of course, you can specify another id, or use the contents of the <a href="/docs/linux/man/1-ssh-agent/">ssh-agent</a>(1) as you prefer.</p>
<p>Having mentioned <a href="/docs/linux/man/1-ssh-add/">ssh-add</a>(1)'s <code>-c</code> option, you might consider using this whenever using agent forwarding to avoid your key being hijacked, but it is much better to instead use <a href="/docs/linux/man/1-ssh/">ssh</a>(1)'s <var>ProxyCommand</var> and <code>-W</code> option, to bounce through remote servers while always doing direct end-to-end authentication. This way the middle hop(s) don't get access to your <a href="/docs/linux/man/1-ssh-agent/">ssh-agent</a>(1). A web search for ‘<code>ssh proxycommand nc</code>’ should prove enlightening (NB the modern approach is to use the <code>-W</code> option, rather than <a href="/docs/linux/man/1-nc/">nc</a>(1)).</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-ssh/">ssh</a>(1), <a href="/docs/linux/man/1-ssh-agent/">ssh-agent</a>(1), <a href="/docs/linux/man/8-sshd/">sshd</a>(8)</p>
