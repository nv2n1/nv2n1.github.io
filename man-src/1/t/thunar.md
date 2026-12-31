---

title: "thunar(1)"
name: "thunar"
section: "1"
letter: "t"
url: "/docs/linux/man/1-thunar/"
description: "Thunar – File Manager for the Xfce Desktop Environment"
---

<p>Thunar – File Manager for the Xfce Desktop Environment</p> <h2>SYNOPSIS</h2>
<p>Thunar [options] [[URI]...]</p><p>Thunar [options] --bulk-rename [[URI]...]</p><p>Thunar [options] --quit</p><h2>DESCRIPTION</h2>
<p><b>Thunar</b> is a fast and easy to use file manager for the Xfce Desktop Environment. It has been designed from the ground up to be lighweight with special focus on usability. Its user interface is clean and intuitive, and does not include any confusing or useless options.</p> <h2>INVOCATION</h2>
<p><b>Thunar</b> takes a list of <i>URI</i>s for folders that should be opened in new file manager windows or files that should be selected in new file manager windows. The <i>URI</i>s may be specified as either <b>file:</b> or <b>trash:</b> URIs, absolute paths or paths relative to the current directory from which <b>Thunar</b> is being invoked. If no <i>URI</i>s are specified, the current folder will be opened in a new file manager window.</p>
<p>When the <b>--bulk-rename</b> option is specified no file managers windows will be opened, but instead the <i>URI</i>s will be passed to the bulk renamer. The bulk renamer allows one to rename several files or folders at once using different renamer modules.</p> <h3>Options</h3>
<p><b>-?</b>, <b>--help</b></p>
<p>Print brief help and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Print version information and exit.</p>
<p><b>-B</b>, <b>--bulk-rename</b></p>
<p>Open the <i>URI</i>s in a standalone window of the bulk renamer.</p>
<p><b>--daemon</b></p>
<p>Do not terminate the <b>Thunar</b> instance when the last window is closed, but keep it running to speed up opening new windows later on. This is the default when spawning <b>Thunar</b> as part of the default Xfce session or when using D-Bus activation.</p>
<p><b>--display=DISPLAY</b></p>
<p>Use the specified X <b>DISPLAY</b> for the user interface.</p>
<p><b>-q</b>, <b>--quit</b></p>
<p>Terminate any <b>Thunar</b> instance running in the background (spawned using the <b>--daemon</b> option). This command should be used whenever <b>Thunar</b> is upgraded to a new version to ensure that no old instance is reused.</p> <h2>AUTHOR</h2>
<p><b>Thunar</b> was written by Benedikt Meurer &lt;benny@xfce.org&gt;.</p>
<p>This manual page was written by Benedikt Meurer &lt;benny@xfce.org&gt;.</p>
