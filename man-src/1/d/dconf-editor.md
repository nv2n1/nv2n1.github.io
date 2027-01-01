---

title: "dconf-editor(1)"
name: "dconf-editor"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dconf-editor/"
description: "dconf-editor – Graphical editor for gsettings and dconf"
---

<p>dconf-editor – Graphical editor for gsettings and dconf</p> <h2>SYNOPSIS</h2>
<pre><code>dconf-editor [OPTIONS...]
dconf-editor [OPTIONS...] [PATH]
dconf-editor [OPTIONS...] [FIXED_SCHEMA | RELOCATABLE_SCHEMA:PATH] [KEY]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>dconf-editor</b> program provides a graphical interface for editing settings that are stored by other applications using the <i>gsettings</i> functions of the <i>glib</i> library, or in the <i>dconf</i> database. The <b><a href="/docs/linux/man/1-gsettings/">gsettings</a></b>(1) and <b><a href="/docs/linux/man/1-dconf/">dconf</a></b>(1) utilities provides similar functionality on the commandline.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>,<b> --help</b></dt> 
<dd>Prints the command-line options and exits.</dd> 
<dt><b>-v</b>,<b> --version</b></dt> 
<dd>Prints the release version and exits.</dd> 
<dt><b>--list-relocatable-schemas</b></dt> 
<dd>Prints the list of relocatable schemas and exits.</dd> 
<dt><b>--I-understand-that-changing-options-can-break-applications</b></dt> 
<dd>Launches application without showing initial warning.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-dconf/">dconf</a></b>(7) <b><a href="/docs/linux/man/1-dconf/">dconf</a></b>(1) <b><a href="/docs/linux/man/1-gsettings/">gsettings</a></b>(1)</p>
