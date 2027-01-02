---
title: "vis-open(1)"
name: "vis-open"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vis-open/"
description: "vis-open – Interactively select a file to open"
---

<p><code>vis-open</code> – Interactively select a file to open</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>vis-open</code></td> <td>[<code>-p</code> <var>prompt</var>] [<code>-f</code>] [<var>--</var>] [<var>files</var>]</td> </tr>
</table><table> <tr> <td><code>vis-open</code></td> <td><code>-h</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>vis-open</code> takes a list of filenames and directories on the command-line and displays them in a menu for the user to select one. If the user selects a directory (including <code>..</code>), the directory contents are displayed as a fresh menu. Once the user has selected a filename, its absolute path is printed to standard output.</p>
<p><code>vis-open</code> uses vis-menu(1) as its user-interface, so see that page for more details.</p>
<dl> 
<dt><code>-p</code> <var>prompt</var></dt> 
<dd>Display <var>prompt</var> before the list of items. This is passed straight through to vis-menu(1).</dd> 
<dt><code>-f</code></dt> 
<dd>Normally, if <code>vis-open</code> is provided with a single filename or directory argument, it will automatically select it (printing the filename to standard output, or presenting a new menu with the contents of the directory). If <code>-f</code> is provided, <code>vis-open</code> will always present the arguments it's given, even if there's only one.</dd> 
<dt><code>--</code></dt> 
<dd>If this token is encountered before the first non-option argument, all following arguments will be treated as menu-items, even if they would otherwise be valid command-line options. <p>If encountered after the first non-option argument, or after a previous instance of <code>--</code> it is treated as a menu-item.</p> </dd> 
<dt><var>files</var></dt> 
<dd>File and directory names to be presented to the user. If a name does not exist on the filesystem and the user selects it, it is treated as a file.</dd> 
<dt><code>-h</code></dt> 
<dd>If present, <code>vis-open</code> prints a usage summary and exits, ignoring any other flag and arguments.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>vis-open</code> utility exits 0 on success, and &gt;0 if an error occurs.</p>
<p>In particular, like vis-menu(1), <code>vis-open</code> prints nothing and sets its exit status to 1 if the user refused to select a file.</p> <h2>EXAMPLES</h2> <pre>CHOICE=$(vis-open -p &quot;Select a file to stat&quot;)
if [ $? -gt 0 ]; then
	echo &quot;No selection was made, or an error occurred&quot;
else
	stat &quot;$CHOICE&quot;
fi</pre> <h2>SEE ALSO</h2>
<p>vis(1), vis-menu(1)</p> <h2>BUGS</h2>
<p>Because <code>vis-open</code> uses <a href="/docs/linux/man/1-ls/">ls</a>(1) to obtain the contents of a directory, weird things might happen if you have control-characters in your filenames.</p>
