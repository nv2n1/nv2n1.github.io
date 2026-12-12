---

title: "meld(1)"
name: "meld"
section: "1"
letter: "m"
url: "/docs/linux/man/1-meld/"
description: "meld – Visual diff and merge tool for the GNOME Desktop"
---

<p> <code>meld</code> &#8211; Visual diff and merge tool for the GNOME Desktop </p>
<h2>SYNOPSIS</h2>
<p> <code>meld</code> [options]<br/>
 <code>meld</code> [options] FILE1<br/>
 <code>meld</code> [options] DIR1<br/>
 <code>meld</code> [options] FILE1 FILE2 [FILE3]<br/>
 <code>meld</code> [options] DIR1 DIR2 [DIR3]</p>
<h2>DESCRIPTION</h2>
<p> <code>Meld</code> is a graphical diff viewer and merge application for the GNOME desktop. It supports 2 and 3-file diffs, recursive directory diffs, diffing of directories under version control (Bazaar, CVS, Darcs, Fossil, Git, Mercurial, Monotone), as well as the ability to manually and automatically merge file differences.</p>
<h2>OPTIONS</h2>
<dl>
<dt><code>--auto-compare, -a</code></dt>
<dd>
 Automatically compare all differing files on startup.</dd>
<dt><code>--auto-merge</code></dt>
<dd>
 Automatically merge files</dd>
<dt><code>--comparison-file=&lt;file&gt;</code></dt>
<dd>
 Load a saved comparison from a Meld comparison file</dd>
<dt><code>--diff FILE1|DIR1 FILE2|DIR2 [FILE3|DIR3]</code></dt>
<dd>
 Create a diff tab for the given files or directories. Note that &quot;<code>meld</code> &#8211;diff FILE1 FILE2&quot; is functionally equivalent to &quot;<code>meld</code> FILE1 FILE2&quot;. However, the <code>--diff</code> argument can be given multiple times for one invocation of <code>meld</code> which allows the user to automatically initiate multiple diffs when <code>meld</code> starts. See examples below.</dd>
<dt><code>--help, -h</code></dt>
<dd>
 Print application help and usage.</dd>
<dt><code>--label=&lt;label&gt;, -L &lt;label&gt;</code></dt>
<dd>
 Set application window title to &lt;label&gt;.</dd>
<dt><code>--newtab, -n</code></dt>
<dd>
 Open the comparison as a new tab in an already-running instance.</dd>
<dt><code>--output, -o</code></dt>
<dd>
 Sets the save path for the middle buffer in a three-pane merge view. This is useful for loading the middle buffer from one file and saving it to another, for example in use as a version control merge helper.</dd>
<dt><code>--unified, -u</code></dt>
<dd>
 Ignored for compatibility</dd>
<dt><code>--version</code></dt>
<dd>
 Print application version and exit.</dd></dl>
<h2>EXAMPLES</h2>
<dl>
<dt><code>meld</code></dt>
<dd>
 Run <code>meld</code> without initiating a diff.</dd>
<dt><code>meld</code> FILE1</dt>
<dd>
 Initiate a diff between FILE1 and the version-controlled copy of FILE1.</dd>
<dt><code>meld</code> DIR1</dt>
<dd>
 Initiate a recursive diff between DIR1 and the version-controlled copy of DIR1.</dd>
<dt><code>meld</code> FILE1 FILE2</dt>
<dd>
 Initiate a diff between FILE1 and FILE2.</dd>
<dt><code>meld</code> FILE1 FILE2 FILE3</dt>
<dd>
 Initiate a 3-way diff between FILE1, FILE2, and FILE3.</dd>
<dt><code>meld</code> DIR1 DIR2</dt>
<dd>
 Initiate a recursive diff between directory DIR1 and DIR2.</dd>
<dt><code>meld</code> DIR1 DIR2 DIR3</dt>
<dd>
 Initiate a recursive 3-way diff between directory DIR1, DIR2, and DIR3.</dd>
<dt><code>meld</code> &#8211;diff FILE1 FILE2 &#8211;diff FILE3 FILE4</dt>
<dd>
 Initiate a diff between FILE1 and FILE2, and a separate diff between FILE3 and FILE4.</dd></dl>
<h2>BUGS</h2>
<p> If you find a bug, please report it at <a rel="nofollow" href="https://gitlab.gnome.org/GNOME/meld/issues">https://gitlab.gnome.org/GNOME/meld/issues</a> or mail a description of the issue to meld-list [at] gnome.org.</p>
<h2>AUTHORS</h2>
<p> See the AUTHORS text file in <code>meld&#8217;s</code> source code (<a rel="nofollow" href="http://git.gnome.org/browse/meld/tree/AUTHORS">http://git.gnome.org/browse/meld/tree/AUTHORS</a>). </p>
