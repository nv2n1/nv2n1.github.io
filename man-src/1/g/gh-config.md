---
title: "gh-config(1)"
name: "gh-config"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-config/"
description: "gh-config – Manage configuration for gh"
---

<p>gh-config – Manage configuration for gh</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh config &lt;command&gt; [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Display or change configuration settings for gh.</p>

<p>Current respected settings: - <b>git_protocol</b>: the protocol to use for git clone and push operations {https|ssh} (default https) - <b>editor</b>: the text editor program to use for authoring text - <b>prompt</b>: toggle interactive prompting in the terminal {enabled|disabled} (default enabled) - <b>pager</b>: the terminal pager program to send standard output to - <b>http_unix_socket</b>: the path to a Unix socket through which to make an HTTP connection - <b>browser</b>: the web browser to use for opening URLs</p>

 <h2>AVAILABLE COMMANDS</h2>
<dl> 
<dt><b>gh-config-clear-cache(1)</b></dt> 
<dd>Clear the cli cache  </dd> 
<dt><b>gh-config-get(1)</b></dt> 
<dd>Print the value of a given configuration key  </dd> 
<dt><b>gh-config-list(1)</b></dt> 
<dd>Print a list of configuration keys and values  </dd> 
<dt><b>gh-config-set(1)</b></dt> 
<dd>Update configuration with a value for the given key   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gh(1)</b></p>
