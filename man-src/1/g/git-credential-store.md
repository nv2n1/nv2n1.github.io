---

title: "git-credential-store(1)"
name: "git-credential-store"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-credential-store/"
description: "git-credential-store – Helper to store credentials on disk"
---

<p>git-credential-store – Helper to store credentials on disk</p> <h2>SYNOPSIS</h2>
<pre><code>git config credential.helper 'store [&lt;options&gt;]'</code></pre><h2>DESCRIPTION</h2>
<p><br/>
<b>Note</b></p><p>Using this helper will store your passwords unencrypted on disk, protected only by filesystem permissions. If this is not an acceptable security tradeoff, try <b><a href="/docs/linux/man/1-git-credential-cache/">git-credential-cache</a></b>(1), or find a helper that integrates with secure storage provided by your operating system.</p>
 <p>This command stores credentials indefinitely on disk for use by future Git programs.</p>
<p>You probably don’t want to invoke this command directly; it is meant to be used as a credential helper by other parts of git. See <b><a href="/docs/linux/man/7-gitcredentials/">gitcredentials</a></b>(7) or <b>EXAMPLES</b> below.</p> <h2>OPTIONS</h2>
<p>--file=&lt;path&gt;</p>
<p>Use <i>&lt;path&gt;</i> to lookup and store credentials. The file will have its filesystem permissions set to prevent other users on the system from reading it, but it will not be encrypted or otherwise protected. If not specified, credentials will be searched for from <b>~/.git-credentials</b> and <b>$XDG_CONFIG_HOME/git/credentials</b>, and credentials will be written to <b>~/.git-credentials</b> if it exists, or <b>$XDG_CONFIG_HOME/git/credentials</b> if it exists and the former does not. See also the section called “FILES”.</p> <h2>FILES</h2>
<p>If not set explicitly with <b>--file</b>, there are two files where git-credential-store will search for credentials in order of precedence:</p>
<p>~/.git-credentials</p>
<p>User-specific credentials file.</p>
<p>$XDG_CONFIG_HOME/git/credentials</p>
<p>Second user-specific credentials file. If <i>$XDG_CONFIG_HOME</i> is not set or empty, <b>$HOME/.config/git/credentials</b> will be used. Any credentials stored in this file will not be used if <b>~/.git-credentials</b> has a matching credential as well. It is a good idea not to create this file if you sometimes use older versions of Git that do not support it.</p>
<p>For credential lookups, the files are read in the order given above, with the first matching credential found taking precedence over credentials found in files further down the list.</p>
<p>Credential storage will by default write to the first existing file in the list. If none of these files exist, <b>~/.git-credentials</b> will be created and written to.</p>
<p>When erasing credentials, matching credentials will be erased from all files.</p> <h2>EXAMPLES</h2>
<p>The point of this helper is to reduce the number of times you must type your username or password. For example:</p>
 <pre>$ git config credential.helper store
$ git push http://example.com/repo.git
Username: &lt;type your username&gt;
Password: &lt;type your password&gt;
[several days later]
$ git push http://example.com/repo.git
[your credentials are used automatically]</pre>  <h2>STORAGE FORMAT</h2>
<p>The <b>.git-credentials</b> file is stored in plaintext. Each credential is stored on its own line as a URL like:</p>
 <pre>https://user:pass@example.com</pre> 
<p>No other kinds of lines (e.g. empty lines or comment lines) are allowed in the file, even though some may be silently ignored. Do not view or edit the file with editors.</p>
<p>When Git needs authentication for a particular URL context, credential-store will consider that context a pattern to match against each entry in the credentials file. If the protocol, hostname, and username (if we already have one) match, then the password is returned to Git. See the discussion of configuration in <b><a href="/docs/linux/man/7-gitcredentials/">gitcredentials</a></b>(7) for more information.</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
