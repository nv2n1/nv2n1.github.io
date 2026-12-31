---

title: "cairo-dock(1)"
name: "cairo-dock"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cairo-dock/"
description: "cairo-dock – A dock to launch your programs easily."
---

<p>cairo-dock – A dock to launch your programs easily.</p>
 <h2>SYNOPSIS</h2>
<pre><code>cairo-dock [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>Cairo-Dock</b> is a pretty, light and convenient interface to your desktop, able to replace advantageously your system panel!</p>
<p>It features <b>multi-docks, taskbar, launchers</b> and a lot of useful <b>applets.</b> <br/> <b>Applets</b> can be detached from the dock to act as desktop <b>widgets.</b> <br/> Numerous ready-to-use <b>themes</b> are downloadable in 1 click, and can be easily customized at your convenience. <br/> It can use <b>hardware acceleration</b> (OpenGL) to be very fast and low on CPU.</p>
<p>It's recommended to install the PLUG-INS package ( <b>cairo-dock-plug-ins</b> ) to have access to more views, dialogues and many plug-ins and applets.</p>
<p>Some <b>screenshots</b> are available : <br/> http://pics.glx-dock.org</p>
<p><b>Development site:</b> <br/> https://launchpad.net/cairo-dock</p>
 <h2>OPTIONS</h2>
<p>You can launch <b>Cairo-Dock</b> with several options : <br/> (Note : you can use these options in one block. For example : cairo-dock -oia )</p>
<dl> 
<dt><b>-c, --cairo</b></dt> 
<dd>Force Cairo backend. Use this option if you have issue with the OpenGL mode.</dd> 
<dt><b>-o, --opengl</b></dt> 
<dd>Force OpenGL backend. Cairo-Dock with OpenGL/Hardware acceleration.</dd> 
<dt><b>-O, --indirect-opengl</b></dt> 
<dd>Use OpenGL backend with indirect rendering. There are very few case where this option should be used.</dd> 
<dt><b>-A, --ask-backend</b></dt> 
<dd>Ask again on startup which backend to use.</dd> 
<dt><b>-l, --log [option]</b></dt> 
<dd>Log verbosity (options : debug, message, warning, critical, error - default is 'warning'). <br/> For example : cairo-dock -l debug</dd> 
<dt><b>-F, --colors</b></dt> 
<dd>Force to display some output messages with colors even if these messages are not displayed into a tty.</dd> 
<dt><b>-w, --wait</b></dt> 
<dd>Wait for N seconds before starting. This is useful if you notice some problems when the dock starts with the session.</dd> 
<dt><b>-a, --keep-above</b></dt> 
<dd>Force to keep the dock above other windows.</dd> 
<dt><b>-s, --no-sticky</b></dt> 
<dd>Don't make the dock appear on all desktops.</dd> 
<dt><b>-e, --env</b></dt> 
<dd>Force the dock to consider this environment (gnome, xfce, etc.) - it may crash the dock if not set properly.</dd> 
<dt><b>-d, --dir</b></dt> 
<dd>Force the dock to load the configuration in this directory (default is ~/.config/cairo-dock).</dd> 
<dt><b>-m, --maintenance</b></dt> 
<dd>Allow to edit the config before the dock is started and show the config panel on startup.</dd> 
<dt><b>-x, --exclude</b></dt> 
<dd>Exclude a given plug-in from activating (it is still loaded though).</dd> 
<dt><b>-f, --safe-mode</b></dt> 
<dd>Don't load any plug-ins and show the theme manager on startup.</dd> 
<dt><b>-W, --metacity-workaround</b></dt> 
<dd>Work around some bugs in Metacity Window-Manager (invisible dialogs or sub-docks)</dd> 
<dt><b>-M, --modules-dir</b></dt> 
<dd>Ask the dock to load additional modules contained in this directory (though it is unsafe for your dock to load unofficial modules).</dd> 
<dt><b>-T, --testing</b></dt> 
<dd>For debugging purpose only. The crash manager will not be started to hunt down the bugs.</dd> 
<dt><b>-E, --easter-eggs</b></dt> 
<dd>For debugging purpose only. Some hidden and still unstable options will be activated.</dd> 
<dt><b>-S, --server</b></dt> 
<dd>Address of a server containing additional themes. This will overwrite the default server address.</dd> 
<dt><b>-k, --locked</b></dt> 
<dd>Lock the dock so that any modification is impossible for users.  </dd>
</dl> <h2>OTHER</h2>
<p>Some other options with an output in the terminal :</p>
<dl> 
<dt><b>-v, --version</b></dt> 
<dd>Print version and quit.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show the help and quit.</dd> 
<dt><b>-C, --capuccino</b></dt> 
<dd>Cairo-Dock makes anything, including coffee !  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>~/.config/cairo-dock/</b></dt> 
<dd>Your config files are saved in this repertory. You can use '-d' option to change it.</dd> 
<dt><b>/usr/share/cairo-dock/</b></dt> 
<dd>Data files for Cairo-Dock.</dd> 
<dt><b>/usr/lib/cairo-dock/</b></dt> 
<dd>Binary files for Cairo-Dock and its plug-ins.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Most of the <b>Cairo-Dock</b> project was written by <b>Fabrice Rey</b> (fabounet) &lt;fabounet@glx-dock.org&gt;.</p>
<p>The <b>Cairo-Dock Team</b> is currently formed by <b>Fabounet</b> (Fabrice Rey) and <b>Matttbe</b> (Matthieu Baerts). <br/> With the help of <b>Eduardo Mucelli</b> for our third-party applets.</p>
<p>Thanks to our former developers: <b>Mav</b> (Yann Sladek), <b>Tofe</b> (Christophe Chapuis), <b>Nochka85</b> (Yann Dulieu), <b>ChanGFu</b> (Rémy Robertson), <b>Paradoxxx Zero</b> (Florian Mounier), <b>Necropotame</b> (Adrien Pilleboue), <b>Rom1</b> (Romain Perol), <b>Ctaf</b> , <b>Augur</b> and <b>SQP</b> as well as numerous beta testers and contributors: lylambda, taiebot65, Franksuse64, ppmt, etc. see the 'About' menu in the dock and this web page. <br/> http://glx-dock.org/userlist_messages.php</p>
<p>Don't hesitate to contribute to this project ;) <br/> Please have a look at this wiki page: <br/> http://glx-dock.org/ww_page.php?p=How%20to%20help%20us</p>
<p>This manual page was started by Julien Lavergne &lt;julien.lavergne@gmail.com&gt;, for the Debian project (but may be used by others). <br/> Updated by Matthieu Baerts (matttbe) &lt;matttbe@gmail.com&gt;.</p>
 <h2>BUGS</h2>
<p>Your bug is maybe a <b>recurrent problem</b> (black background, window at startup (use -c or -o), problem with OpenGL, etc.). Please go to: <br/> http://www.glx-dock.org/ww_page.php?p=Recurrents%20problems</p>
<p>For any other bugs, you can post them on Cairo-Dock forum: <br/> http://forum.glx-dock.org <br/> or on Launchpad <br/> https://bugs.launchpad.net/cairo-dock</p>
 <h2>WEBSITE</h2>
<p>&lt; <b>http://glx-dock.org</b> &gt;</p>
