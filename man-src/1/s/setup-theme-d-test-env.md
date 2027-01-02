---
title: "setup-theme-d-test-env(1)"
name: "setup-theme-d-test-env"
section: "1"
letter: "s"
url: "/docs/linux/man/1-setup-theme-d-test-env/"
description: "setup-theme-d-test-env – install the Theme-D testing environment"
---

<p>setup-theme-d-test-env – install the Theme-D testing environment</p> <h2>SYNOPSIS</h2>
<pre><code>setup-theme-d-test-env</code></pre><h2>DESCRIPTION</h2>
<p>Command <b>setup-theme-d-test-env</b> Installs the testing environment into the subdirectory <i>theme-d-test-env</i> of the current directory. If the subdirectory <i>theme-d-test-env</i> exists already nothing is done.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>THEME_D_CONFIG_FILE</b></dt> 
<dd>If this variable is defined its value is used as the Theme-D configuration file instead of the default configuration file.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>theme-d-test-env/*</i></dt> 
<dd>The installed Theme-D testing environment.</dd> 
<dt><i>/etc/theme-d-config</i></dt> 
<dd>The Theme-D configuration file.</dd> 
<dt><i>~/.theme-d-config</i></dt> 
<dd>The Theme-D configuration file. This file should be normally present only if you use Theme-D in local mode.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>theme-d-compile</b>(1), <b>theme-d-link</b>(1), <b>run-theme-d-program</b>(1), <i>/usr/share/doc/theme-d-doc/theme-d-user-guide.pdf.gz</i></p>
