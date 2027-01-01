---
title: "gh-auth-login(1)"
name: "gh-auth-login"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-auth-login/"
description: "gh-auth-login – Log in to a GitHub account"
---

<p>gh-auth-login – Log in to a GitHub account</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh auth login [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Authenticate with a GitHub host.</p>

<p>The default authentication mode is a web-based browser flow. After completion, an authentication token will be stored securely in the system credential store. If a credential store is not found or there is an issue using it gh will fallback to writing the token to a plain text file. See <b>gh auth status</b> for its stored location.</p>

<p>Alternatively, use <b>--with-token</b> to pass in a token on standard input. The minimum required scopes for the token are: <b>repo</b>, <b>read:org</b>, and <b>gist</b>.</p>

<p>Alternatively, gh will use the authentication token found in environment variables. This method is most suitable for &quot;headless&quot; use of gh such as in automation. See <b>gh help environment</b> for more info.</p>

<p>To use gh in GitHub Actions, add <b>GH_TOKEN: ${{ github.token }}</b> to <b>env</b>.</p>

<p>The git protocol to use for git operations on this host can be set with <b>--git-protocol</b>, or during the interactive prompting. Although login is for a single account on a host, setting the git protocol will take effect for all users on the host.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-p</b>, <b>--git-protocol</b> <b>&lt;string&gt;</b></dt> 
<dd>The protocol to use for git operations on this host: {ssh|https}  </dd> 
<dt><b>-h</b>, <b>--hostname</b> <b>&lt;string&gt;</b></dt> 
<dd>The hostname of the GitHub instance to authenticate with  </dd> 
<dt><b>--insecure-storage</b></dt> 
<dd>Save authentication credentials in plain text instead of credential store  </dd> 
<dt><b>-s</b>, <b>--scopes</b> <b>&lt;strings&gt;</b></dt> 
<dd>Additional authentication scopes to request  </dd> 
<dt><b>-w</b>, <b>--web</b></dt> 
<dd>Open a browser to authenticate  </dd> 
<dt><b>--with-token</b></dt> 
<dd>Read token from standard input   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># Start interactive setup
$ gh auth login
# Authenticate against github.com by reading the token from a file
$ gh auth login --with-token &lt; mytoken.txt
# Authenticate with specific host
$ gh auth login --hostname enterprise.internal
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-auth(1)</b></p>
