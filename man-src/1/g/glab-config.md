---
title: "glab-config(1)"
name: "glab-config"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-config/"
description: "glab-config – Set and get glab settings."
---

<p>glab-config – Set and get glab settings.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab config [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Get and set key/value strings.</p>

<p>Current respected settings:</p>
<ul> <li>token: Your GitLab access token. Defaults to environment variables.</li> <li>host: If unset, defaults to <b>https://gitlab.com</b>.</li> <li>browser: If unset, uses the default browser. Override with environment variable $BROWSER.</li> <li>editor: If unset, uses the default editor. Override with environment variable $EDITOR.</li> <li>visual: Takes precedence over 'editor'. If unset, uses the default editor. Override with environment variable $VISUAL.</li> <li>glamour_style: Your desired Markdown renderer style. Options are dark, light, notty. Custom styles are available using glamour ⟨https://github.com/charmbracelet/glamour#styles⟩.</li> <li>glab_pager: Your desired pager command to use, such as 'less -R'.</li> <li>check_update: If true, notifies of new versions of glab. Defaults to true. Override with environment variable $GLAB_CHECK_UPDATE.</li> <li>display_hyperlinks: If true, and using a TTY, outputs hyperlinks for issues and merge request lists. Defaults to false.   </li>
</ul> <h2>OPTIONS</h2>
<p><b>-g</b>, <b>--global</b>[=false] 	Use global config file.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

 <h2>SEE ALSO</h2>
<p><b>glab(1)</b>, <b>glab-config-get(1)</b>, <b>glab-config-set(1)</b></p>
