---

title: "git-ls-remote(1)"
name: "git-ls-remote"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-ls-remote/"
description: "git-ls-remote – List references in a remote repository"
---

<p>git-ls-remote – List references in a remote repository</p> <h2>SYNOPSIS</h2>
<pre><code>git ls-remote [--branches] [--tags] [--refs] [--upload-pack=&lt;exec&gt;]
              [-q | --quiet] [--exit-code] [--get-url] [--sort=&lt;key&gt;]
              [--symref] [&lt;repository&gt; [&lt;patterns&gt;...]]</code></pre><h2>DESCRIPTION</h2>
<p>Displays references available in a remote repository along with the associated commit IDs.</p> <h2>OPTIONS</h2>
<p>-b, --branches, -t, --tags</p>
<p>Limit to only local branches and local tags, respectively. These options are <i>not</i> mutually exclusive; when given both, references stored in refs/heads and refs/tags are displayed. Note that <b>--heads</b> and <b>-h</b> are deprecated synonyms for <b>--branches</b> and <b>-b</b> and may be removed in the future. Also note that <b>git</b> <b>ls-remote</b> <b>-h</b> used without anything else on the command line gives help, consistent with other git subcommands.</p>
<p>--refs</p>
<p>Do not show peeled tags or pseudorefs like <b>HEAD</b> in the output.</p>
<p>-q, --quiet</p>
<p>Do not print remote URL to stderr.</p>
<p>--upload-pack=&lt;exec&gt;</p>
<p>Specify the full path of <i>git-upload-pack</i> on the remote host. This allows listing references from repositories accessed via SSH and where the SSH daemon does not use the PATH configured by the user.</p>
<p>--exit-code</p>
<p>Exit with status &quot;2&quot; when no matching refs are found in the remote repository. Usually the command exits with status &quot;0&quot; to indicate it successfully talked with the remote repository, whether it found any matching refs.</p>
<p>--get-url</p>
<p>Expand the URL of the given remote repository taking into account any &quot;url.&lt;base&gt;.insteadOf&quot; config setting (See <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)) and exit without talking to the remote.</p>
<p>--symref</p>
<p>In addition to the object pointed by it, show the underlying ref pointed by it when showing a symbolic ref. Currently, upload-pack only shows the symref HEAD, so it will be the only one shown by ls-remote.</p>
<p>--sort=&lt;key&gt;</p>
<p>Sort based on the key given. Prefix <b>-</b> to sort in descending order of the value. Supports &quot;version:refname&quot; or &quot;v:refname&quot; (tag names are treated as versions). The &quot;version:refname&quot; sort order can also be affected by the &quot;versionsort.suffix&quot; configuration variable. See <b><a href="/docs/linux/man/1-git-for-each-ref/">git-for-each-ref</a></b>(1) for more sort options, but be aware keys like <b>committerdate</b> that require access to the objects themselves will not work for refs whose objects have not yet been fetched from the remote, and will give a <b>missing</b> <b>object</b> error.</p>
<p>-o &lt;option&gt;, --server-option=&lt;option&gt;</p>
<p>Transmit the given string to the server when communicating using protocol version 2. The given string must not contain a NUL or LF character. When multiple <b>--server-option=</b><i>&lt;option&gt;</i> are given, they are all sent to the other side in the order listed on the command line. When no <b>--server-option=</b><i>&lt;option&gt;</i> is given from the command line, the values of configuration variable <b>remote.</b><i>&lt;name&gt;</i><b>.serverOption</b> are used instead.</p>
<p>&lt;repository&gt;</p>
<p>The &quot;remote&quot; repository to query. This parameter can be either a URL or the name of a remote (see the GIT URLS and REMOTES sections of <b><a href="/docs/linux/man/1-git-fetch/">git-fetch</a></b>(1)).</p>
<p>&lt;patterns&gt;...</p>
<p>When unspecified, all references, after filtering done with --heads and --tags, are shown. When &lt;patterns&gt;... are specified, only references matching one or more of the given patterns are displayed. Each pattern is interpreted as a glob (see <b>glob</b> in <b><a href="/docs/linux/man/7-gitglossary/">gitglossary</a></b>(7)) which is matched against the &quot;tail&quot; of a ref, starting either from the start of the ref (so a full name like <b>refs/heads/foo</b> matches) or from a slash separator (so <b>bar</b> matches <b>refs/heads/bar</b> but not <b>refs/heads/foobar</b>).</p> <h2>OUTPUT</h2>
<p>The output is in the format:</p>
 <pre>&lt;oid&gt; TAB &lt;ref&gt; LF</pre> 
<p>When showing an annotated tag, unless <b>--refs</b> is given, two such lines are shown: one with the refname for the tag itself as <i>&lt;ref&gt;</i>, and another with <i>&lt;ref&gt;</i> followed by <b>^</b>{}. The <i>&lt;oid&gt;</i> on the latter line shows the name of the object the tag points at.</p> <h2>EXAMPLES</h2>
<p>•List all references (including symbolics and pseudorefs), peeling tags:</p> <pre>$ git ls-remote
27d43aaaf50ef0ae014b88bba294f93658016a2e        HEAD
950264636c68591989456e3ba0a5442f93152c1a        refs/heads/main
d9ab777d41f92a8c1684c91cfb02053d7dd1046b        refs/heads/next
d4ca2e3147b409459955613c152220f4db848ee1        refs/tags/v2.40.0
73876f4861cd3d187a4682290ab75c9dccadbc56        refs/tags/v2.40.0^{}</pre>  
<p>•List all references matching given patterns:</p> <pre>$ git ls-remote http://www.kernel.org/pub/scm/git/git.git master seen rc
5fe978a5381f1fbad26a80e682ddd2a401966740        refs/heads/master
c781a84b5204fb294c9ccc79f8b3baceeb32c061        refs/heads/seen</pre>  
<p>•List only tags matching a given wildcard pattern:</p> <pre>$ git ls-remote --tags http://www.kernel.org/pub/scm/git/git.git v\*
485a869c64a68cc5795dd99689797c5900f4716d        refs/tags/v2.39.2
cbf04937d5b9fcf0a76c28f69e6294e9e3ecd7e6        refs/tags/v2.39.2^{}
d4ca2e3147b409459955613c152220f4db848ee1        refs/tags/v2.40.0
73876f4861cd3d187a4682290ab75c9dccadbc56        refs/tags/v2.40.0^{}</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-check-ref-format/">git-check-ref-format</a></b>(1).</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
