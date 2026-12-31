---

title: "meld(1)"
name: "meld"
section: "1"
letter: "m"
url: "/docs/linux/man/1-meld/"
description: "meld – Visual diff and merge tool for the GNOME Desktop"
---

<p><b>meld</b> - Visual diff and merge tool for the GNOME Desktop</p> <h2>SYNOPSIS</h2>
<pre><code>meld [options]
meld [options] FILE1
meld [options] DIR1
meld [options] FILE1 FILE2 [FILE3]
meld [options] DIR1 DIR2 [DIR3]</code></pre><h2>DESCRIPTION</h2>
<p><b>Meld</b> is a graphical diff viewer and merge application for the GNOME desktop. It supports 2 and 3-file diffs, recursive directory diffs, diffing of directories under version control (Bazaar, CVS, Darcs, Fossil, Git, Mercurial, Monotone), as well as the ability to manually and automatically merge file differences.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--auto-compare, -a</b></dt> 
<dd>Automatically compare all differing files on startup.</dd> 
<dt><b>--auto-merge</b></dt> 
<dd>Automatically merge files</dd> 
<dt><b>--comparison-file=&lt;file&gt;</b></dt> 
<dd>Load a saved comparison from a Meld comparison file</dd> 
<dt><b>--diff FILE1|DIR1 FILE2|DIR2 [FILE3|DIR3]</b></dt> 
<dd>Create a diff tab for the given files or directories. Note that &quot;<b>meld</b> --diff FILE1 FILE2&quot; is functionally equivalent to &quot;<b>meld</b> FILE1 FILE2&quot;. However, the <b>--diff</b> argument can be given multiple times for one invocation of <b>meld</b> which allows the user to automatically initiate multiple diffs when <b>meld</b> starts. See examples below.</dd> 
<dt><b>--help, -h</b></dt> 
<dd>Print application help and usage.</dd> 
<dt><b>--label=&lt;label&gt;, -L &lt;label&gt;</b></dt> 
<dd>Set application window title to &lt;label&gt;.</dd> 
<dt><b>--newtab, -n</b></dt> 
<dd>Open the comparison as a new tab in an already-running instance.</dd> 
<dt><b>--output, -o</b></dt> 
<dd>Sets the save path for the middle buffer in a three-pane merge view. This is useful for loading the middle buffer from one file and saving it to another, for example in use as a version control merge helper.</dd> 
<dt><b>--unified, -u</b></dt> 
<dd>Ignored for compatibility</dd> 
<dt><b>--version</b></dt> 
<dd>Print application version and exit.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>meld</b></dt> 
<dd>Run <b>meld</b> without initiating a diff.</dd> 
<dt><b>meld</b> FILE1</dt> 
<dd>Initiate a diff between FILE1 and the version-controlled copy of FILE1.</dd> 
<dt><b>meld</b> DIR1</dt> 
<dd>Initiate a recursive diff between DIR1 and the version-controlled copy of DIR1.</dd> 
<dt><b>meld</b> FILE1 FILE2</dt> 
<dd>Initiate a diff between FILE1 and FILE2.</dd> 
<dt><b>meld</b> FILE1 FILE2 FILE3</dt> 
<dd>Initiate a 3-way diff between FILE1, FILE2, and FILE3.</dd> 
<dt><b>meld</b> DIR1 DIR2</dt> 
<dd>Initiate a recursive diff between directory DIR1 and DIR2.</dd> 
<dt><b>meld</b> DIR1 DIR2 DIR3</dt> 
<dd>Initiate a recursive 3-way diff between directory DIR1, DIR2, and DIR3.</dd> 
<dt><b>meld</b> --diff FILE1 FILE2 --diff FILE3 FILE4</dt> 
<dd>Initiate a diff between FILE1 and FILE2, and a separate diff between FILE3 and FILE4.</dd>
</dl> <h2>BUGS</h2>
<p>If you find a bug, please report it at https://gitlab.gnome.org/GNOME/meld/issues or mail a description of the issue to meld-list@gnome.org.</p> <h2>AUTHORS</h2>
<p>See the AUTHORS text file in <b>meld's</b> source code (http://git.gnome.org/browse/meld/tree/AUTHORS).</p>
