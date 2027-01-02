---
title: "ociocheck(1)"
name: "ociocheck"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ociocheck/"
description: "ociocheck – validate an OpenColorIO configuration"
---

<p>ociocheck – validate an OpenColorIO configuration</p>
<p>usage: ociocheck [options]</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print help message</dd> 
<dt><b>--iconfig</b> %s</dt> 
<dd>Input .ocio configuration file (default: $OCIO)</dd> 
<dt><b>--oconfig</b> %s</dt> 
<dd>Output .ocio file</dd>
</dl>
<p>ociocheck is useful to validate that the specified OCIO configuration is valid, and that all the color transforms are defined. For example, it is possible that the configuration may reference lookup tables that do not exist. ociocheck will find these cases.</p>
<p>ociocheck can also be used to clean up formatting on an existing profile that has been manually edited, using the '-o' option.</p>
