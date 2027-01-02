---
title: "ui-auto-ubs(1)"
name: "ui-auto-ubs"
section: "1"
letter: "u"
url: "/docs/linux/man/1-ui-auto-ubs/"
description: "ui-auto-ubs – a tool from the ui-auto tool box."
---

<p>ui-auto-ubs – a tool from the ui-auto tool box.</p> <h2>DESCRIPTION</h2>
<p>Documentation is fully in the usage output via &quot;ui-auto-ubs -H&quot;. This is just a copy for convenience: Unified build system tool for ui-auto tasks.</p>
<p> <br/> This tool autodetects the used build system and unifies a <br/> selection of common tasks needed by ui-auto tools.</p>
<p>Usage: ui-auto-ubs [-h|-H] -s -S arg CMD OPT</p>
<p> <br/> -h|-H : Get usage help; short (-h) or complete (-H).</p>
<p>Options: <br/> -s : Only print the autodetected build system id. <br/> -S arg: Set Build System id arbitrarily. Supported: autotools cmake.</p>
<p>Positionals: <br/> CMD : UBS command. <br/> * check_installation : Check whether the build system tools are installed. <br/> * strap [c|C] : Strap the build system; c=clean, C=only clean. <br/> * configure [OPTIONS]: Configure the build system. <br/> Example: $ ui-auto-ubs configure '--with-foo --disable-bar' <br/> * build : Build. <br/> * check : Run checks/tests. <br/> * dist : Make a distribution. <br/> * distcheck : Make a distribution with checks. <br/> * parse : Parse package name and version. <br/> * patch VERSION : Patch package version. <br/> OPT : Option for UBS command.</p> <h2>AUTHOR</h2>
<p>Produced automatically by ui-auto on Wed, 17 Sep 2025 12:11:56 +0000.</p>
