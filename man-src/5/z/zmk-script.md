---
title: "zmk.Script(5)"
name: "zmk-script"
section: "5"
letter: "z"
url: "/docs/linux/man/5-zmk-script/"
description: "Script – template for describing interpreted scripts"
---

<p><code>Script</code> – template for describing interpreted scripts</p> <h2>SYNOPSIS</h2>
<pre><code>include z.mk
# scriptName is the name of the script file
$(eval $(call ZMK.Expand,Program,scriptName))</code></pre><h2>DESCRIPTION</h2>
<p>The template <code>Script</code> once <i>expanded</i> with a <i>script name</i> to creates rules for installing and removing a single script written in an interpreted programming language.</p>
<p>If the script is a <i>shell script</i> then it can be automatically checked with <code>shellcheck</code>, if available.</p> <h2>TARGETS</h2>
<p>This module provides the following targets.</p> <h3>install</h3>
<p>This <i>phony</i> target copies <i>$(scriptName)</i> to <i>$(scriptName.InstallDir)</i>, with the name <i>$(scriptName.InstallName)</i> and mode <i>$(scriptName.InstallMode)</i>. The target directory is automatically created if required.</p>
<p>The variables <code>Configure.ProgramPrefix</code>, <code>Configure.ProgramSuffix</code> and <code>Configure.ProgramTransformName</code> automatically impact the installed names of all the scripts.</p> <h3>uninstall</h3>
<p>This <i>phony</i> target removes <i>$(scriptName)</i> as installed by the <i>install</i> target.</p> <h3>static-check-shellcheck</h3>
<p>This <i>phony</i> target uses <code>shellcheck</code> to perform static analysis of compatible scripts.</p> <h3>static-check</h3>
<p>This <i>phony</i> target depends on the target <code>static-check-shellcheck</code>.</p> <h2>VARIABLES</h2>
<p>This module provides the following variables.</p> <h3>$(scriptName).Interpreter</h3>
<p>Name of the script interpreter.</p>
<p>The default value is inferred from the extension of the file name.</p> <h3>$(scriptName).InstallDir</h3>
<p>The directory <i>$(scriptName)</i> is installed to.</p>
<p>The default value is <i>$(bindir)</i>. The special value <i>noinst</i> disables the rules related to installation and uninstallation.</p> <h3>$(scriptName).InstallName</h3>
<p>The name of the script after installation.</p>
<p>The default value is <i>$(scriptName)</i></p> <h3>$(scriptName).InstallMode</h3>
<p>The UNIX mode <i>$(scriptName)</i> is installed with.</p>
<p>The default value is <i>0755</i>.</p> <h3>DESTDIR</h3>
<p>Path added to all installation targets.</p>
<p>This variable is normally set externally, to install a compiled program into a staging area during construction of a compiled binary package.</p> <h2>IMPLEMENTATION NOTES</h2>
<p><code>Script</code> uses <code>InstallUninstall</code> to handle installation and removal.</p> <h2>HISTORY</h2>
<p>The <code>Script</code> template first appeared in zmk 0.1</p> <h2>AUTHORS</h2>
<p>Zygmunt Krynicki &lt;<a href="mailto:me@zygoon.pl">me@zygoon.pl</a>&gt;</p>
