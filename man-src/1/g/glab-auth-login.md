---
title: "glab-auth-login(1)"
name: "glab-auth-login"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-auth-login/"
description: "glab-auth-login – Authenticate with a GitLab instance."
---

<p>glab-auth-login – Authenticate with a GitLab instance.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab auth login [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Authenticate with a GitLab instance. You can pass in a token on standard input by using <b>--stdin</b>. The minimum required scopes for the token are: <b>api</b>, <b>write_repository</b>. Configuration and credentials are stored in the global configuration file (Default: <b>~/.config/glab-cli/config.yml</b>)</p>

 <h2>OPTIONS</h2>
<p><b>-a</b>, <b>--api-host</b>=&quot;&quot; 	API host url.</p>

<p><b>-p</b>, <b>--api-protocol</b>=&quot;&quot; 	API protocol: https, http</p>

<p><b>-g</b>, <b>--git-protocol</b>=&quot;&quot; 	Git protocol: ssh, https, http</p>

<p><b>-h</b>, <b>--hostname</b>=&quot;&quot; 	The hostname of the GitLab instance to authenticate with.</p>

<p><b>-j</b>, <b>--job-token</b>=&quot;&quot; 	CI job token.</p>

<p><b>--stdin</b>[=false] 	Read token from standard input.</p>

<p><b>-t</b>, <b>--token</b>=&quot;&quot; 	Your GitLab access token.</p>

<p><b>--use-keyring</b>[=false] 	Store token in your operating system's keyring.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

 <h2>EXAMPLE</h2>
<pre># Start interactive setup
$ glab auth login
# Authenticate against `gitlab.com` by reading the token from a file
$ glab auth login --stdin &lt; myaccesstoken.txt
# Authenticate with a self-hosted GitLab instance
$ glab auth login --hostname salsa.debian.org
# Non-interactive setup
$ glab auth login --hostname gitlab.example.org --token glpat-xxx --api-host gitlab.example.org:3443 --api-protocol https --git-protocol ssh
# Non-interactive setup reading token from a file
$ glab auth login --hostname gitlab.example.org --api-host gitlab.example.org:3443 --api-protocol https --git-protocol ssh  --stdin &lt; myaccesstoken.txt
# non-interactive job token setup
$ glab auth login --hostname gitlab.example.org --job-token $CI_JOB_TOKEN
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-auth(1)</b></p>
