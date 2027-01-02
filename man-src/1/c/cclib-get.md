---
title: "cclib-get(1)"
name: "cclib-get"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cclib-get/"
description: "cclib-get – a command-line interface to cclib"
---

<p>cclib-get – a command-line interface to cclib</p>
 <h2>SYNOPSIS</h2>
<p>cclib-get --help</p><p>cclib-get --list [file]</p><p>cclib-get [option] [attribute(s)] [file(s)]</p><h2>DESCRIPTION</h2>
<p>The command cclib-get is a simple command-line interface to cclib that allows you to quickly display the information extracted by cclib from a particular log file or log files.</p>
 <h2>OPTIONS</h2>
<p>These options are currently supported:</p>

<dl> 
<dt><b>-f, --future</b></dt> 
<dd>Use experimental features (currently optdone_as_list).</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Print some usage information, in which case no other options or arguments are parsed.</dd> 
<dt><b>-j, --json</b></dt> 
<dd>Extract attributes available in a CJSON file.</dd> 
<dt><b>-l, --list</b></dt> 
<dd>List attributes that are present in a file, without actually extracting them.</dd> 
<dt><b>-m, --multi</b></dt> 
<dd>Parse multiple files as one input stream.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>More verbose parsing output (only errors by default).  </dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by <b>Karol M. Langner</b> &lt;karol.langner@gmail.com&gt; and <b>Daniel Leidert</b> &lt;dleidert@debian.org&gt; for the Debian distribution (but may be used by others).</p>
