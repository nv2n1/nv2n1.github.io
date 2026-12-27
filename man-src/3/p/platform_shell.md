---
title: "platform_shell(3)"
name: "platform_shell"
section: "3"
letter: "p"
url: "/docs/linux/man/3-platform_shell/"
description: "platform::shell – System identification support code and utilities"
---

<p>platform::shell – System identification support code and utilities</p> <h2>SYNOPSIS</h2>
<pre><code>package require platform::shell ?1.1.4?
platform::shell::generic shell
platform::shell::identify shell
platform::shell::platform shell
</code></pre><h2>DESCRIPTION</h2>
<p>The <b>platform::shell</b> package provides several utility commands useful for the identification of the architecture of a specific Tcl shell.</p>
<p>This package allows the identification of the architecture of a specific Tcl shell different from the shell running the package. The only requirement is that the other shell (identified by its path), is actually executable on the current machine.</p>
<p>While for most platform this means that the architecture of the interrogated shell is identical to the architecture of the running shell this is not generally true. A counter example are all platforms which have 32 and 64 bit variants and where a 64bit system is able to run 32bit code. For these running and interrogated shell may have different 32/64 bit settings and thus different identifiers.</p>
<p>For applications like a code repository it is important to identify the architecture of the shell which will actually run the installed packages, versus the architecture of the shell running the repository software.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>platform::shell::identify </b><i>shell</i></dt> 
<dd>This command does the same identification as <b>platform::identify</b>, for the specified Tcl shell, in contrast to the running shell.</dd> 
<dt><b>platform::shell::generic </b><i>shell</i></dt> 
<dd>This command does the same identification as <b>platform::generic</b>, for the specified Tcl shell, in contrast to the running shell.</dd> 
<dt><b>platform::shell::platform </b><i>shell</i></dt> 
<dd>This command returns the contents of <b>tcl_platform(platform)</b> for the specified Tcl shell.</dd>
</dl> <h2>KEYWORDS</h2>
<p>operating system, cpu architecture, platform, architecture</p>
