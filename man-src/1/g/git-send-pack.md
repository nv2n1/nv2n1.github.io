---

title: "git-send-pack(1)"
name: "git-send-pack"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-send-pack/"
description: "git-send-pack – Push objects over Git protocol to another repository"
---

<p>git-send-pack – Push objects over Git protocol to another repository</p> <h2>SYNOPSIS</h2>
<pre><code>git send-pack [--mirror] [--dry-run] [--force]
                [--receive-pack=&lt;git-receive-pack&gt;]
                [--verbose] [--thin] [--atomic]
                [--[no-]signed | --signed=(true|false|if-asked)]
                [&lt;host&gt;:]&lt;directory&gt; (--all | &lt;ref&gt;...)</code></pre><h2>DESCRIPTION</h2>
<p>Usually you would want to use <i>git push</i>, which is a higher-level wrapper of this command, instead. See <b><a href="/docs/linux/man/1-git-push/">git-push</a></b>(1).</p>
<p>Invokes <i>git-receive-pack</i> on a possibly remote repository, and updates it from the current repository, sending named refs.</p> <h2>OPTIONS</h2>
<p>--receive-pack=&lt;git-receive-pack&gt;</p>
<p>Path to the <i>git-receive-pack</i> program on the remote end. Sometimes useful when pushing to a remote repository over ssh, and you do not have the program in a directory on the default $PATH.</p>
<p>--exec=&lt;git-receive-pack&gt;</p>
<p>Same as --receive-pack=&lt;git-receive-pack&gt;.</p>
<p>--all</p>
<p>Instead of explicitly specifying which refs to update, update all heads that locally exist.</p>
<p>--stdin</p>
<p>Take the list of refs from stdin, one per line. If there are refs specified on the command line in addition to this option, then the refs from stdin are processed after those on the command line.</p><p>If <b>--stateless-rpc</b> is specified together with this option then the list of refs must be in packet format (pkt-line). Each ref must be in a separate packet, and the list must end with a flush packet.</p> <p>--dry-run</p>
<p>Do everything except actually send the updates.</p>
<p>--force</p>
<p>Usually, the command refuses to update a remote ref that is not an ancestor of the local ref used to overwrite it. This flag disables the check. This means that the remote repository can lose commits; use it with care.</p>
<p>--verbose</p>
<p>Run verbosely.</p>
<p>--thin</p>
<p>Send a &quot;thin&quot; pack, which records objects in deltified form based on objects not included in the pack to reduce network traffic.</p>
<p>--atomic</p>
<p>Use an atomic transaction for updating the refs. If any of the refs fails to update then the entire push will fail without changing any refs.</p>
<p>--signed, --no-signed, --signed=(true|false|if-asked)</p>
<p>GPG-sign the push request to update refs on the receiving side, to allow it to be checked by the hooks and/or be logged. If <b>false</b> or <b>--no-signed</b>, no signing will be attempted. If <b>true</b> or <b>--signed</b>, the push will fail if the server does not support signed pushes. If set to <b>if-asked</b>, sign if and only if the server supports signed pushes. The push will also fail if the actual call to <b>gpg</b> <b>--sign</b> fails. See <b><a href="/docs/linux/man/1-git-receive-pack/">git-receive-pack</a></b>(1) for the details on the receiving end.</p>
<p>--push-option=&lt;string&gt;</p>
<p>Pass the specified string as a push option for consumption by hooks on the server side. If the server doesn’t support push options, error out. See <b><a href="/docs/linux/man/1-git-push/">git-push</a></b>(1) and <b><a href="/docs/linux/man/5-githooks/">githooks</a></b>(5) for details.</p>
<p>&lt;host&gt;</p>
<p>A remote host to house the repository. When this part is specified, <i>git-receive-pack</i> is invoked via ssh.</p>
<p>&lt;directory&gt;</p>
<p>The repository to update.</p>
<p>&lt;ref&gt;...</p>
<p>The remote refs to update.</p> <h2>SPECIFYING THE REFS</h2>
<p>There are three ways to specify which refs to update on the remote end.</p>
<p>With the <b>--all</b> flag, all refs that exist locally are transferred to the remote side. You cannot specify any <i>&lt;ref&gt;</i> if you use this flag.</p>
<p>Without <b>--all</b> and without any <i>&lt;ref&gt;</i>, the heads that exist both on the local side and on the remote side are updated.</p>
<p>When one or more <i>&lt;ref&gt;</i> are specified explicitly (whether on the command line or via <b>--stdin</b>), it can be either a single pattern, or a pair of such patterns separated by a colon &quot;:&quot; (this means that a ref name cannot have a colon in it). A single pattern <i>&lt;name&gt;</i> is just shorthand for <i>&lt;name&gt;:&lt;name&gt;</i>.</p>
<p>Each pattern pair consists of the source side (before the colon) and the destination side (after the colon). The ref to be pushed is determined by finding a match that matches the source side, and where it is pushed is determined by using the destination side. The rules used to match a ref are the same rules used by <i>git rev-parse</i> to resolve a symbolic ref name. See <b><a href="/docs/linux/man/1-git-rev-parse/">git-rev-parse</a></b>(1).</p>

<p>•It is an error if &lt;src&gt; does not match exactly one of the local refs.</p>

<p>•It is an error if &lt;dst&gt; matches more than one remote ref.</p>

<p>•If &lt;dst&gt; does not match any remote ref, either</p>
<p>•it has to start with &quot;refs/&quot;; &lt;dst&gt; is used as the destination literally in this case.</p>

<p>•&lt;src&gt; == &lt;dst&gt; and the ref that matched the &lt;src&gt; must not exist in the set of remote refs; the ref matched &lt;src&gt; locally is used as the name of the destination.</p> <p>Without <b>--force</b>, the &lt;src&gt; ref is stored at the remote only if &lt;dst&gt; does not exist, or &lt;dst&gt; is a proper subset (i.e. an ancestor) of &lt;src&gt;. This check, known as the &quot;fast-forward check&quot;, is performed to avoid accidentally overwriting the remote ref and losing other people’s commits from there.</p>
<p>With <b>--force</b>, the fast-forward check is disabled for all refs.</p>
<p>Optionally, a &lt;ref&gt; parameter can be prefixed with a plus <i>+</i> sign to disable the fast-forward check only on that ref.</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
