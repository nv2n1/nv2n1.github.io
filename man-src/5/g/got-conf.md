---
title: "got.conf(5)"
name: "got-conf"
section: "5"
letter: "g"
url: "/docs/linux/man/5-got-conf/"
description: "got.conf – Game of Trees configuration file"
---

<p><code>got.conf</code> – Game of Trees configuration file</p> <h2>DESCRIPTION</h2>
<p><code>got.conf</code> is the run-time configuration file for got(1).</p>
<p><code>got.conf</code> may be present in the root directory of a Git repository for repository-wide settings, or in the .got meta-data directory of a work tree to override repository-wide settings for got(1) commands executed within this work tree.</p>
<p>The file format is line-based, with one configuration directive per line. Comments can be put anywhere in the file using a hash mark (‘#’), and extend to the end of the current line. Arguments names not beginning with a letter, digit or underscore, as well as reserved words (such as <code>author</code>, <code>remote</code> or <code>port</code>), must be quoted. Arguments containing whitespace should be surrounded by double quotes (&quot;).</p>
<p>The available configuration directives are as follows:</p>
<dl> 
<dt><code>author</code> “Real Name &lt;email address&gt;”</dt> 
<dd>Configure the author's name and email address for <code>got commit</code> and <code>got import</code> when operating on this repository. Author information specified here overrides the <code>GOT_AUTHOR</code> environment variable. <p>Because <a href="/docs/linux/man/1-git/">git</a>(1) may fail to parse commits without an email address in author data, got(1) attempts to reject author information with a missing email address.</p> </dd> 
<dt><code>signer_id</code> signer-id</dt> 
<dd>Configure a <var>signer-id</var> to sign tag objects. This key will be used to sign all tag objects unless overridden by <code>got tag</code> <code>-s</code> <var>signer-id</var>. <p>For SSH-based signatures, <var>signer-id</var> is the path to a file which may refer to either a private SSH key, or a public SSH key with the private half available via <a href="/docs/linux/man/1-ssh-agent/">ssh-agent</a>(1).</p> </dd> 
<dt><code>allowed_signers</code> path</dt> 
<dd>Configure a <var>path</var> to the &quot;allowed signers&quot; file which contains a list of trusted SSH signer identities. The file will be passed to <a href="/docs/linux/man/1-ssh-keygen/">ssh-keygen</a>(1) during verification of SSH-based signatures with <code>got tag</code> <code>-V</code>. The format of the &quot;allowed signers&quot; file is documented in the ALLOWED SIGNERS section of <a href="/docs/linux/man/1-ssh-keygen/">ssh-keygen</a>(1). <p>Verification of SSH-based signatures is impossible unless the <code>allowed_signers</code> option is set in <code>got.conf</code>.</p> </dd> 
<dt><code>revoked_signers</code> path</dt> 
<dd>Configure a <var>path</var> to the optional &quot;revoked signers&quot; file, which contains a list of revoked SSH signer identities. This file is passed to <a href="/docs/linux/man/1-ssh-keygen/">ssh-keygen</a>(1) during signature verification with <code>got tag</code> <code>-V</code>. Revoked identities are no longer considered trustworthy and verification of relevant signatures will fail.</dd> 
<dt><code>remote</code> <var>name</var> {...}</dt> 
<dd>Define a remote repository. The specified <var>name</var> can be used to refer to the remote repository on the command line of <code>got fetch</code> and <code>got send</code>. <p>When repositories are shared between multiple users on the system, it is recommended that users configure their trusted remote repositories in each of their work-trees' <code>got.conf</code> files, overriding corresponding repository-wide settings. This can avoid potentially undesirable connections to remote repositories placed into the shared repository's <code>got.conf</code> file by other users.</p> <p>Information about a repository is declared in a block of options enclosed in curly brackets:</p> <dl> 
<dt><code>server</code> <var>hostname</var></dt> 
<dd>Defines the hostname to use for contacting the remote repository's server.</dd> 
<dt><code>repository</code> <var>path</var></dt> 
<dd>Defines the path to the repository on the remote repository's server.</dd> 
<dt><code>protocol</code> <var>scheme</var></dt> 
<dd>Defines the protocol to use for communicating with the remote repository's server. <p>The following protocol schemes are supported:</p> <dl> 
<dt>git</dt> 
<dd>The Git protocol as implemented by the <a href="/docs/linux/man/1-git-daemon/">git-daemon</a>(1) server. Use of this protocol is discouraged since it supports neither authentication nor encryption.</dd> 
<dt>ssh</dt> 
<dd>The Git protocol wrapped in an authenticated and encrypted <a href="/docs/linux/man/1-ssh/">ssh</a>(1) tunnel. With this protocol the hostname may contain an embedded username for <a href="/docs/linux/man/1-ssh/">ssh</a>(1) to use: <a href="mailto:user@hostname">user@hostname</a></dd> 
<dt>http</dt> 
<dd>The “smart” Git HTTP protocol. Not compatible with servers using the “dumb” Git HTTP protocol. <p>The “smart” Git HTTP protocol is supported by <code>got clone</code> and <code>got fetch</code>, but not by <code>got send</code>. To send from a repository cloned over HTTP, add a <code>send</code> block (see below) to ensure that the “ssh://” protocol will be used by <code>got send</code>.</p> <p>Use of this protocol is discouraged since it supports neither authentication nor encryption.</p> </dd> 
<dt>https</dt> 
<dd>The “smart” Git HTTP protocol wrapped in SSL/TLS.</dd> </dl> </dd> 
<dt><code>port</code> <var>port</var></dt> 
<dd>Defines the port to use for connecting to the remote repository's server. The <var>port</var> can be specified by number or name. The port name to number mappings are found in the file /etc/services; see <a href="/docs/linux/man/5-services/">services</a>(5) for details. If not specified, the default port of the specified <code>protocol</code> will be used.</dd> 
<dt><code>branch</code> {<var>branch ...</var>}</dt> 
<dd>Specify one or more branches which <code>got fetch</code> and <code>got send</code> should fetch from and send to the remote repository by default. The list of branches specified here can be overridden at the <code>got fetch</code> and <code>got send</code> command lines with the <code>-b</code> option.</dd> 
<dt><code>fetch_all_branches</code> <var>yes</var> | <var>no</var></dt> 
<dd>This option controls whether <code>got fetch</code> will fetch all branches from the remote repository by default. If enabled, this behaviour can be overridden at the <code>got fetch</code> command line with the <code>-b</code> option, and any <code>branch</code> configuration settings for this remote repository will be ignored.</dd> 
<dt><code>reference</code> {<var>reference ...</var>}</dt> 
<dd>Specify one or more arbitrary references which <code>got fetch</code> should fetch by default, in addition to the branches and tags that will be fetched. The list of references specified here can be overridden at the <code>got fetch</code> command line with the <code>-R</code> option. <code>got fetch</code> will refuse to fetch references from the remote repository's “refs/remotes/” or “refs/got/” namespace. In any case, references in the “refs/tags/” namespace will always be fetched and mapped directly to local references in the same namespace.</dd> 
<dt><code>mirror_references</code> <var>yes</var> | <var>no</var></dt> 
<dd>This option controls the behaviour of <code>got fetch</code> when updating references. <b>Enabling this option can lead to the loss of local commits.</b> Maintaining custom changes in a mirror repository is therefore discouraged. <p>If this option is not specified or set to <var>no</var>, <code>got fetch</code> will map references of the remote repository into the local repository's “refs/remotes/” namespace.</p> <p>If this option is set to <var>yes</var>, all branches in the “refs/heads/” namespace will be updated directly to match the corresponding branches in the remote repository.</p> </dd> 
<dt><code>fetch</code> {...}</dt> 
<dd>An optional <code>fetch</code> block may contain any of the following configuration settings for use by <code>got fetch</code>, overriding corresponding settings in the containing <code>remote</code> <var>name</var> {...} block. <ul> <li><code>server</code> <var>hostname</var></li> <li><code>repository</code> <var>path</var></li> <li><code>protocol</code> <var>scheme</var></li> <li><code>port</code> <var>port</var></li> <li><code>branch</code> {<var>branch ...</var>}</li> </ul> </dd> 
<dt><code>send</code> {...}</dt> 
<dd>An optional <code>send</code> block may contain any of the following configuration settings for use by <code>got send</code>, overriding corresponding settings in the containing <code>remote</code> <var>name</var> {...} block. <ul> <li><code>server</code> <var>hostname</var></li> <li><code>repository</code> <var>path</var></li> <li><code>protocol</code> <var>scheme</var></li> <li><code>port</code> <var>port</var></li> <li><code>branch</code> {<var>branch ...</var>}</li> </ul> </dd> </dl> </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>got.conf</dt> 
<dd>If present, <code>got.conf</code> located in the root directory of a Git repository supersedes any relevant settings in Git's config file.  </dd> 
<dt>.got/got.conf</dt> 
<dd>If present, <code>got.conf</code> located in the .got meta-data directory of a got(1) work tree supersedes any relevant settings in the repository's <code>got.conf</code> configuration file and Git's config file.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Configure author information:</p> <pre>author &quot;Flan Hacker &lt;flan_hacker@openbsd.org&gt;&quot;</pre> <p>Remote repository specification for the Game of Trees repository:</p> <pre>remote &quot;origin&quot; {
	server anonymous@got.gameoftrees.org
	protocol ssh
	repository got
	branch { &quot;main&quot; }
}</pre> <p>Mirror the OpenBSD src repository from Github:</p> <pre>remote &quot;origin&quot; {
	repository &quot;openbsd/src&quot;
	server git@github.com
	protocol git+ssh
	mirror_references yes
}</pre> <p>Fetch changes via the Git protocol and send changes via the SSH protocol:</p> <pre>remote &quot;origin&quot; {
	repository my_repo
	server git.example.com
	protocol git
	send {
		server git@git.example.com
		protocol ssh
	}
}</pre> <h2>SEE ALSO</h2>
<p>got(1), git-repository(5), got-worktree(5)</p> <h2>CAVEATS</h2>
<p><code>got.conf</code> offers no way to configure the editor spawned by <code>got commit</code>, <code>got histedit</code>, <code>got import</code>, or <code>got tag</code>. This is deliberate and prevents potential arbitrary command execution as another user when repositories or work trees are shared between users. Users should set their <code>VISUAL</code> or <code>EDITOR</code> environment variables instead.</p>
