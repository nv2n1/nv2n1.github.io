---
title: "glab-config-get(1)"
name: "glab-config-get"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-config-get/"
description: "glab-config-get – Prints the value of a given configuration key."
---

<p>glab-config-get – Prints the value of a given configuration key.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab config get [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Prints the value of a given configuration key.</p>

 <h2>OPTIONS</h2>
<p><b>-g</b>, <b>--global</b>[=false] 	Read from global config file (~/.config/glab-cli/config.yml). Default: checks 'Environment variables → Local → Global'.</p>

<p><b>-h</b>, <b>--host</b>=&quot;&quot; 	Get per-host setting.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

 <h2>EXAMPLE</h2>
<pre>  $ glab config get editor
  vim
  $ glab config get glamour_style
  notty
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-config(1)</b></p>
