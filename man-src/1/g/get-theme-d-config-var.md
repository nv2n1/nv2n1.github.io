---
title: "get-theme-d-config-var(1)"
name: "get-theme-d-config-var"
section: "1"
letter: "g"
url: "/docs/linux/man/1-get-theme-d-config-var/"
description: "get-theme-d-config-var – get Theme-D configuration variable"
---

<p>get-theme-d-config-var – get Theme-D configuration variable</p> <h2>SYNOPSIS</h2>
<pre><code>get-theme-d-config-var VAR</code></pre><h2>DESCRIPTION</h2>
<p>Command <b>get-theme-d-config-var</b> fetches the value of a configuration variable <i>VAR</i> from the Theme-D configuration file. The value of the variable is printed to the standard output. If the variable does not exist in the configuration file the command is terminated with a runtime error. The Theme-D configuration variables are the following:</p>
<dl> 
<dt><i>guile-version</i></dt> 
<dd>The Guile version used by Theme-D.</dd> 
<dt><i>translator-dir</i></dt> 
<dd>The location of the compiler and linker implementations.</dd> 
<dt><i>runtime-dir</i></dt> 
<dd>The location of the Theme-D runtime environment.</dd> 
<dt><i>lib-dir</i></dt> 
<dd>The location of the Theme-D standard library.</dd> 
<dt><i>examples-dir</i></dt> 
<dd>The location of the Theme-D examples.</dd> 
<dt><i>tests-dir</i></dt> 
<dd>The location of the Theme-D tests.</dd> 
<dt><i>tools-dir</i></dt> 
<dd>The location of the Theme-D tools.</dd> 
<dt><i>compiler-path</i></dt> 
<dd>Theme-D compiler path.</dd> 
<dt><i>linker-path</i></dt> 
<dd>Theme-D linker path.</dd> 
<dt><i>run-path</i></dt> 
<dd>Theme-D run script path.</dd> 
<dt><i>use-support-lib?</i></dt> 
<dd>#t if the support library is used, #f otherwise.</dd> 
<dt><i>i-ht-goops-native-classes-size</i></dt> 
<dd>The size of the native GOOPS class hash table.</dd> 
<dt><i>i-ht-goops-classes-size</i></dt> 
<dd>The size of the Theme-D GOOPS class hash table.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>THEME_D_CONFIG_FILE</b></dt> 
<dd>If this variable is defined its value is used as the Theme-D configuration file instead of the default configuration file.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/theme-d-config</i></dt> 
<dd>The Theme-D configuration file.</dd> 
<dt><i>~/.theme-d-config</i></dt> 
<dd>The Theme-D configuration file. This file should be normally present only if you use Theme-D in local mode.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>setup-theme-d-test-env</b>(1), <b>theme-d-compile</b>(1), <b>theme-d-link</b>(1), <b>run-theme-d-program</b>(1), <i>/usr/share/doc/theme-d-doc/theme-d-user-guide.pdf.gz</i></p>
