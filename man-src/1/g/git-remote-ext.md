---

title: "git-remote-ext(1)"
name: "git-remote-ext"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-remote-ext/"
description: "git-remote-ext – Bridge smart transport to external command."
---

<p>git-remote-ext – Bridge smart transport to external command.</p> <h2>SYNOPSIS</h2>
<pre><code>git remote add &lt;nick&gt; "ext::&lt;command&gt;[ &lt;arguments&gt;...]"</code></pre><h2>DESCRIPTION</h2>
<p>This remote helper uses the specified <i>&lt;command&gt;</i> to connect to a remote Git server.</p>
<p>Data written to stdin of the specified <i>&lt;command&gt;</i> is assumed to be sent to a git:// server, git-upload-pack, git-receive-pack or git-upload-archive (depending on situation), and data read from stdout of &lt;command&gt; is assumed to be received from the same service.</p>
<p>Command and arguments are separated by an unescaped space.</p>
<p>The following sequences have a special meaning:</p>
<p>'% '</p>
<p>Literal space in command or argument.</p>
<p><i>%%</i></p>
<p>Literal percent sign.</p>
<p><i>%s</i></p>
<p>Replaced with name (receive-pack, upload-pack, or upload-archive) of the service Git wants to invoke.</p>
<p><i>%S</i></p>
<p>Replaced with long name (git-receive-pack, git-upload-pack, or git-upload-archive) of the service Git wants to invoke.</p>
<p><i>%G</i> (must be the first characters in an argument)</p>
<p>This argument will not be passed to <i>&lt;command&gt;</i>. Instead, it will cause the helper to start by sending git:// service requests to the remote side with the service field set to an appropriate value and the repository field set to the rest of the argument. Default is not to send such a request.</p><p>This is useful if the remote side is git:// server accessed over some tunnel.</p> <p><i>%V</i> (must be first characters in argument)</p>
<p>This argument will not be passed to <i>&lt;command&gt;</i>. Instead it sets the vhost field in the git:// service request (to the rest of the argument). Default is not to send vhost in such request (if sent).</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>GIT_TRANSLOOP_DEBUG</p>
<p>If set, prints debugging information about various reads/writes.</p> <h2>ENVIRONMENT VARIABLES PASSED TO COMMAND</h2>
<p>GIT_EXT_SERVICE</p>
<p>Set to long name (git-upload-pack, etc...) of service helper needs to invoke.</p>
<p>GIT_EXT_SERVICE_NOPREFIX</p>
<p>Set to long name (upload-pack, etc...) of service helper needs to invoke.</p> <h2>EXAMPLES</h2>
<p>This remote helper is transparently used by Git when you use commands such as &quot;git fetch &lt;URL&gt;&quot;, &quot;git clone &lt;URL&gt;&quot;, , &quot;git push &lt;URL&gt;&quot; or &quot;git remote add &lt;nick&gt; &lt;URL&gt;&quot;, where &lt;URL&gt; begins with <b>ext::</b>. Examples:</p>
<p>&quot;ext::ssh -i /home/foo/.ssh/somekey user@host.example %S <i>foo/repo</i>&quot;</p>
<p>Like host.example:foo/repo, but use /home/foo/.ssh/somekey as keypair and user as the user on the remote side. This avoids the need to edit .ssh/config.</p>
<p>&quot;ext::socat -t3600 - ABSTRACT-CONNECT:/git-server %G/somerepo&quot;</p>
<p>Represents repository with path /somerepo accessible over git protocol at the abstract namespace address /git-server.</p>
<p>&quot;ext::git-server-alias foo %G/repo&quot;</p>
<p>Represents a repository with path /repo accessed using the helper program &quot;git-server-alias foo&quot;. The path to the repository and type of request are not passed on the command line but as part of the protocol stream, as usual with git:// protocol.</p>
<p>&quot;ext::git-server-alias foo %G/repo %Vfoo&quot;</p>
<p>Represents a repository with path /repo accessed using the helper program &quot;git-server-alias foo&quot;. The hostname for the remote server passed in the protocol stream will be &quot;foo&quot; (this allows multiple virtual Git servers to share a link-level address).</p>
<p>&quot;ext::git-server-alias foo %G/repo% with% spaces %Vfoo&quot;</p>
<p>Represents a repository with path <b>/repo</b> <b>with</b> <b>spaces</b> accessed using the helper program &quot;git-server-alias foo&quot;. The hostname for the remote server passed in the protocol stream will be &quot;foo&quot; (this allows multiple virtual Git servers to share a link-level address).</p>
<p>&quot;ext::git-ssl foo.example /bar&quot;</p>
<p>Represents a repository accessed using the helper program &quot;git-ssl foo.example /bar&quot;. The type of request can be determined by the helper using environment variables (see above).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-gitremote-helpers/">gitremote-helpers</a></b>(7)</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
