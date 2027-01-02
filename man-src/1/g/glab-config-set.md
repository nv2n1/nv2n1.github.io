---
title: "glab-config-set(1)"
name: "glab-config-set"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-config-set/"
description: "glab-config-set – Updates configuration with the value of a given key."
---

<p>glab-config-set – Updates configuration with the value of a given key.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab config set [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Update the configuration by setting a key to a value. Use 'glab config set --global' to set a global config. Specifying the '--hostname' flag also saves in the global configuration file.</p>

 <h2>OPTIONS</h2>
<p><b>-g</b>, <b>--global</b>[=false] 	Write to global '~/.config/glab-cli/config.yml' file rather than the repository's '.git/glab-cli/config.yml' file.</p>

<p><b>-h</b>, <b>--host</b>=&quot;&quot; 	Set per-host setting.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

 <h2>EXAMPLE</h2>
<pre>  glab config set editor vim
  glab config set token xxxxx -h gitlab.com
  glab config set check_update false --global
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-config(1)</b></p>
