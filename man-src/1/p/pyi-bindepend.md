---
title: "pyi-bindepend(1)"
name: "pyi-bindepend"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pyi-bindepend/"
description: "pyi-bindepend – Show PyInstaller bind dependencies"
---

<p>pyi-bindepend – Show PyInstaller bind dependencies</p> <h2>DESCRIPTION</h2>
<p>usage: pyi-bindepend [-h] [--log-level LEVEL] executable-or-dynamic-library [executable-or-dynamic-library ...]</p> <h3>positional arguments:</h3>
<dl> 
<dt><b>executable-or-dynamic-library</b></dt> 
<dd>executables or dynamic libraries for which the dependencies should be shown (required).</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show this help message and exit.</dd> 
<dt><b>--log-level</b> LEVEL</dt> 
<dd>Amount of detail in build-time console messages. LEVEL may be one of TRACE, DEBUG, INFO, WARN, DEPRECATION, ERROR, FATAL (default: INFO). Also settable via and overrides the PYI_LOG_LEVEL environment variable.</dd>
</dl>
