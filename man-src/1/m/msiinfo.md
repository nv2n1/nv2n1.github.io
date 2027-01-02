---
title: "msiinfo(1)"
name: "msiinfo"
section: "1"
letter: "m"
url: "/docs/linux/man/1-msiinfo/"
description: "msiinfo – display and extract information from Windows Installer packages"
---

<p>msiinfo – display and extract information from Windows Installer packages</p> <h2>SYNOPSIS</h2>
<p>msiinfo &lt;subcommand&gt; [&lt;options&gt;]</p><p>msiinfo -h|--help</p><p>msiinfo -v|--version</p><h2>DESCRIPTION</h2>
<p><b>msiinfo</b> provides various ways of inspecting and extracting the contents of Windows Installer packages.</p> <h2>GLOBAL OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Prints a help message and exits.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Prints the program version and exits.</dd>
</dl> <h2>SUBCOMMANDS</h2>
<dl> 
<dt><b>help</b> [&lt;<i>subcommand</i>&gt;]</dt> 
<dd>Prints help information for either <b>msiinfo</b> globally or the specified <i>subcommand</i> if any.</dd> 
<dt><b>streams</b> &lt;<i>package</i>&gt;</dt> 
<dd>Lists the streams in the given <i>package</i>.</dd> 
<dt><b>tables</b> &lt;<i>package</i>&gt;</dt> 
<dd>Lists the tables in the given <i>package</i>.</dd> 
<dt><b>extract</b> &lt;<i>package</i>&gt; &lt;<i>stream</i>&gt;</dt> 
<dd>Extracts the given <i>stream</i> from a <i>package</i>, and outputs it to the standard output.</dd> 
<dt><b>export</b> [<b>-s</b>] &lt;<i>package</i>&gt; &lt;<i>table</i>&gt;</dt> 
<dd>Exports the given <i>table</i> from a <i>package</i>, and outputs it to standard output, either in tabular form or, if <b>-s</b> is specified, as SQL statements.</dd> 
<dt><b>suminfo</b> &lt;<i>package</i>&gt;</dt> 
<dd>Displays summary information about the given <i>package</i>.</dd>
</dl> <h2>AUTHORS</h2>
<p><b>msiinfo</b> was written by Paolo Bonzini for Red Hat, Inc. This manual page was adapted from the program usage information by Stephen Kitt &lt;skitt@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others). It was last modified for <b>msitools</b> version 0.93.</p>
