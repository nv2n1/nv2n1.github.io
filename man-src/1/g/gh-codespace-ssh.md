---
title: "gh-codespace-ssh(1)"
name: "gh-codespace-ssh"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-codespace-ssh/"
description: "gh-codespace-ssh – SSH into a codespace"
---

<p>gh-codespace-ssh – SSH into a codespace</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh codespace ssh [&lt;flags&gt;...] [-- &lt;ssh-flags&gt;...] [&lt;command&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ssh</b> command is used to SSH into a codespace. In its simplest form, you can run <b>gh cs ssh</b>, select a codespace interactively, and connect.</p>

<p>The <b>ssh</b> command will automatically create a public/private ssh key pair in the <b>~/.ssh</b> directory if you do not have an existing valid key pair. When selecting the key pair to use, the preferred order is:</p>
<dl> 
<dt> 1.</dt> 
<dd>Key specified by <b>-i</b> in <b>&lt;ssh-flags&gt;</b></dd> 
<dt> 2.</dt> 
<dd>Automatic key, if it already exists</dd> 
<dt> 3.</dt> 
<dd>First valid key pair in ssh config (according to <b>ssh -G</b>)</dd> 
<dt> 4.</dt> 
<dd>Automatic key, newly created  </dd>
</dl>
<p>The <b>ssh</b> command also supports deeper integration with OpenSSH using a <b>--config</b> option that generates per-codespace ssh configuration in OpenSSH format. Including this configuration in your <b>~/.ssh/config</b> improves the user experience of tools that integrate with OpenSSH, such as Bash/Zsh completion of ssh hostnames, remote path completion for <b>scp/rsync/sshfs</b>, <b>git</b> ssh remotes, and so on.</p>

<p>Once that is set up (see the second example below), you can ssh to codespaces as if they were ordinary remote hosts (using <b>ssh</b>, not <b>gh cs ssh</b>).</p>

<p>Note that the codespace you are connecting to must have an SSH server pre-installed. If the docker image being used for the codespace does not have an SSH server, install it in your <b>Dockerfile</b> or, for codespaces that use Debian-based images, you can add the following to your <b>devcontainer.json</b>:</p>

<pre>&quot;features&quot;: {
	&quot;ghcr.io/devcontainers/features/sshd:1&quot;: {
		&quot;version&quot;: &quot;latest&quot;
	}
}
</pre>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b>, <b>--codespace</b> <b>&lt;string&gt;</b></dt> 
<dd>Name of the codespace  </dd> 
<dt><b>--config</b></dt> 
<dd>Write OpenSSH configuration to stdout  </dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Log debug data to a file  </dd> 
<dt><b>--debug-file</b> <b>&lt;string&gt;</b></dt> 
<dd>Path of the file log to  </dd> 
<dt><b>--profile</b> <b>&lt;string&gt;</b></dt> 
<dd>Name of the SSH profile to use  </dd> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;string&gt;</b></dt> 
<dd>Filter codespace selection by repository name (user/repo)  </dd> 
<dt><b>--repo-owner</b> <b>&lt;string&gt;</b></dt> 
<dd>Filter codespace selection by repository owner (username or org)  </dd> 
<dt><b>--server-port</b> <b>&lt;int&gt; (default 0)</b></dt> 
<dd>SSH server port number (0 =&gt; pick unused)   </dd>
</dl> <h2>EXAMPLE</h2>
<pre>$ gh codespace ssh
$ gh codespace ssh --config &gt; ~/.ssh/codespaces
$ printf 'Match all\nInclude ~/.ssh/codespaces\n' &gt;&gt; ~/.ssh/config
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-codespace(1)</b></p>
