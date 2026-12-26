---

title: "git-credential-cache(1)"
name: "git-credential-cache"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-credential-cache/"
description: "git-credential-cache – Helper to temporarily store passwords in memory"
---

<p>git-credential-cache – Helper to temporarily store passwords in memory</p> <h2>SYNOPSIS</h2>
<pre><code>git config credential.helper 'cache [&lt;options&gt;]'</code></pre><h2>DESCRIPTION</h2>
<p>This command caches credentials for use by future Git programs. The stored credentials are kept in memory of the cache-daemon process (instead of being written to a file) and are forgotten after a configurable timeout. Credentials are forgotten sooner if the cache-daemon dies, for example if the system restarts. The cache is accessible over a Unix domain socket, restricted to the current user by filesystem permissions.</p>
<p>You probably don’t want to invoke this command directly; it is meant to be used as a credential helper by other parts of Git. See <b><a href="/docs/linux/man/7-gitcredentials/">gitcredentials</a></b>(7) or <b>EXAMPLES</b> below.</p> <h2>OPTIONS</h2>
<p>--timeout &lt;seconds&gt;</p>
<p>Number of seconds to cache credentials (default: 900).</p>
<p>--socket &lt;path&gt;</p>
<p>Use <i>&lt;path&gt;</i> to contact a running cache daemon (or start a new cache daemon if one is not started). Defaults to <b>$XDG_CACHE_HOME/git/credential/socket</b> unless <b>~/.git-credential-cache/</b> exists in which case <b>~/.git-credential-cache/socket</b> is used instead. If your home directory is on a network-mounted filesystem, you may need to change this to a local filesystem. You must specify an absolute path.</p> <h2>CONTROLLING THE DAEMON</h2>
<p>If you would like the daemon to exit early, forgetting all cached credentials before their timeout, you can issue an <b>exit</b> action:</p>
 <pre>git credential-cache exit</pre>  <h2>EXAMPLES</h2>
<p>The point of this helper is to reduce the number of times you must type your username or password. For example:</p>
 <pre>$ git config credential.helper cache
$ git push http://example.com/repo.git
Username: &lt;type your username&gt;
Password: &lt;type your password&gt;
[work for 5 more minutes]
$ git push http://example.com/repo.git
[your credentials are used automatically]</pre> 
<p>You can provide options via the credential.helper configuration variable (this example increases the cache time to 1 hour):</p>
 <pre>$ git config credential.helper 'cache --timeout=3600'</pre>  <h2>PERSONAL ACCESS TOKENS</h2>
<p>Some remotes accept personal access tokens, which are randomly generated and hard to memorise. They typically have a lifetime of weeks or months.</p>
<p>git-credential-cache is inherently unsuitable for persistent storage of personal access tokens. The credential will be forgotten after the cache timeout. Even if you configure a long timeout, credentials will be forgotten if the daemon dies.</p>
<p>To avoid frequently regenerating personal access tokens, configure a credential helper with persistent storage. Alternatively, configure an OAuth credential helper to generate credentials automatically. See <b><a href="/docs/linux/man/7-gitcredentials/">gitcredentials</a></b>(7), sections &quot;Available helpers&quot; and &quot;OAuth&quot;.</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
