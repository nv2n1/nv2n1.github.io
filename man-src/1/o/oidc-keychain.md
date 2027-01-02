---
title: "oidc-keychain(1)"
name: "oidc-keychain"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oidc-keychain/"
description: "oidc-keychain – re-uses oidc-agent across logins"
---

<p>oidc-keychain – re-uses oidc-agent across logins</p> <h2>SYNOPSIS</h2>
<pre><code>oidc-keychain [-?|--help|--usage|-V|--version] [-k|--kill]
oidc-keychain [oidc-agent options] [--accounts ACCOUNT ...]</code></pre><h2>DESCRIPTION</h2>
<p>oidc-keychain <b>--</b> Re-use oidc-agent between logins</p>
<p>oidc-agent options will be passed to oidc-agent when starting it.</p>
<dl> 
 
<dd>General:</dd>
</dl>
<dl> 
<dt><b>-k</b>, <b>--kill</b></dt> 
<dd>Kill oidc-agent if it is running</dd>
</dl>
<p><b>--accounts</b> ACCOUNT ... Load the ACCOUNTs if not already loaded</p>
<dl> 
 
<dd>Help:</dd>
</dl>
<dl> 
<dt>-?, <b>--help</b></dt> 
<dd>Give this help list</dd> 
<dt><b>--usage</b></dt> 
<dd>Give a short usage message</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print program version</dd>
</dl> <h2>FILES</h2>
<p>~/.config/oidc-agent/.keychain or ~/.oidc-agent/.keychain</p>
<p>oidc-keychain stores the configuration of a running oidc-agent in one of these files.</p> <h2>EXAMPLES</h2>
<pre>oidc-keychain</pre>
<p>Starts oidc-agent if not already started and prints the commands needed for setting the required environment variables.</p>

<pre>eval `oidc-keychain --accounts myaccount`</pre>
<p>Starts oidc-agent if not already started, loads the 'myaccount' account if not already loaded, and sets the required environment variables (only for this shell).</p>

<pre>eval `oidc-keychain -k`</pre>
<p>Kills a running oidc-agent and unsets the environment variables from this shell.</p> <h2>SEE ALSO</h2>
<p>oidc-agent(1)</p>
<p>Low-traffic mailing list with updates such as critical security incidents and new releases: https://www.lists.kit.edu/sympa/subscribe/oidc-agent-user</p>
<p>Full documentation can be found at https://indigo-dc.gitbooks.io/oidc-agent/user/oidc-agent/user/oidc-keychain</p>
