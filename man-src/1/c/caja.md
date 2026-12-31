---

title: "caja(1)"
name: "caja"
section: "1"
letter: "c"
url: "/docs/linux/man/1-caja/"
description: "Caja – The MATE File Manager"
---

<p>Caja – The MATE File Manager</p> <h2>SYNOPSIS</h2>
<pre><code>caja [OPTIONS...] [URI...]</code></pre><h2>DESCRIPTION</h2>
<p>Caja is the default file manager for the MATE Desktop Environment. It makes it easy to manage, manipulate, and customize files and directories. Caja can access local and remote filesystems such as SSH, FTP, and WebDav (HTTP/HTTPS).</p>
<p>Caja also provides the desktop background and the icons it uses for launching links and applications, as well as accessing files, directories, the trash, and removable media like CD/DVD/BD and USB drives.</p>
<p>This manual page briefly documents the <b>caja</b> command.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--browser</b></dt> 
<dd>Open a browser window.</dd> 
<dt><b>-c, --check</b></dt> 
<dd>Perform a quick set of self-check tests.</dd> 
<dt><b>--display=DISPLAY</b></dt> 
<dd>X display to use.</dd> 
<dt><b>-g, --geometry=</b><i>GEOMETRY</i></dt> 
<dd>Create the initial window with the given geometry.</dd> 
<dt><b>-t, --tabs</b></dt> 
<dd>Open URIs in tabs.</dd> 
<dt><b>-n, --no-default-window</b></dt> 
<dd>Only create windows for explicitly specified URIs.</dd> 
<dt><b>--no-desktop</b></dt> 
<dd>Do not manage the desktop (ignore the preference set in the preferences dialog).</dd> 
<dt><b>--force-desktop</b></dt> 
<dd>Manage the desktop regardless of set preferences or environment (on new startup only)</dd> 
<dt><b>-q, --quit</b></dt> 
<dd>Quit Caja.</dd> 
<dt><b>--version</b></dt> 
<dd>Print current version information and exit.</dd> 
<dt><b>-?, -h, --help</b></dt> 
<dd>Print standard command line options.</dd> 
<dt><b>--help-all</b></dt> 
<dd>Print all command line options.</dd>
</dl>
<p>This program also accepts the standard GTK options.</p>
 <h2>EXAMPLES</h2>
<p><b>caja ftp://ftp.kernel.org/</b></p>
<p>Open a new Caja window on the Linux Kernel ftp server.</p>
<p><b>caja --no-desktop /home/user/</b></p>
<p>Open a Caja window in &quot;user's&quot; home directory without managing the desktop.</p>
<p><b>caja -g 600x400</b></p>
<p>Open a Caja window that is 600 pixels wide by 400 pixels high.</p> <h2>BUGS</h2> <h3>Should you encounter any bugs, they may be reported at:</h3>
<p>https://github.com/mate-desktop/caja/issues</p> <h2>AUTHORS</h2> <h3>This Man Page has been updated/re-written for the MATE Desktop Environment by:</h3>
<p>Adam Erdman &lt;hekel@archlinux.info&gt; (2014)</p> <h2>HISTORY</h2>
<p>This manual page was originally written by Takuo KITAME &lt;kitame@debian.org&gt; and Dafydd Harries &lt;daf@muse.19inch.net&gt; to accompany the Nautilus file manager for the GNOME Desktop Environment on Debian GNU/Linux. (2004)</p> <h2>SEE ALSO</h2> <h3>Caja documentation can be found from the &quot;Help&quot; menu, or by pressing the F1 key.</h3>
<p>Further information may also be available at: https://wiki.mate-desktop.org/docs</p>
<p><b><a href="/docs/linux/man/1-caja-file-management-properties/">caja-file-management-properties</a></b>(1), <b><a href="/docs/linux/man/1-caja-autorun-software/">caja-autorun-software</a></b>(1), <b><a href="/docs/linux/man/1-caja-connect-server/">caja-connect-server</a></b>(1)</p>
