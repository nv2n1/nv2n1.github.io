---

title: "gnumeric(1)"
name: "gnumeric"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnumeric/"
description: "gnumeric – a GNOME spreadsheet application."
---

<p>gnumeric – a GNOME spreadsheet application.</p>
 <h2>SYNOPSIS</h2>
<pre><code>gnumeric [OPTIONS] [files ... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>Gnumeric</b> is a powerful spreadsheet program created by the GNOME project. <b>Gnumeric</b> intends to compete with commercial spreadsheets by becoming fully compatible with Microsoft Excel(TM) and through the support of most popular spreadsheet file formats such as Excel(TM), Lotus 1-2-3(TM), Applix(TM), Sylk(TM), XBase(TM), Oleo(TM) and OpenOffice.org formats.</p>
<p><b>Gnumeric</b> supports advanced calculations using statistical, financial and database access functions. Plotting data is supported through an incomplete but powerful plotting system. A plugin system extends <b>gnumeric</b> , for instance enabling the export of data to the LaTeX \longtable format. Plugins can be used to define custom functionality. A rudimentary scripting API for the Python language exists and will be extended in the near future. Since <b>gnumeric</b> is <b>free</b> software, <b>gnumeric</b> can also be extended directly at the source code level by any competent programmer.</p>
<p>The program can be started from the command line as <b>gnumeric</b> or from one of the menus provided by the underlying platform. When started on the command line, <b>gnumeric</b> may be followed by the options listed below and possibly the names of files in various spreadsheet formats which will then be opened immediately. For instance, the command:</p>
<p> <br/> gnumeric myfile.gnumeric</p>
<p>will launch <b>gnumeric</b> and open the file called &quot;myfile.gnumeric&quot;. The default <b>gnumeric</b> file format is in extensible markup language (XML) which subsequently has been compressed with <b>gzip</b>.</p>
 <h2>USER OPTIONS</h2>
<p>This program follows the usual GNU command line syntax, with single letter options starting with a single dash (`-') and longer options starting with two dashes (`--').</p>
 <h3>Help options</h3>
<p><b>-?, --help</b> Show help message.</p>
<dl> 
<dt><b>--usage</b></dt> 
<dd>Displays a brief usage message.  </dd>
</dl> <h3>Gnumeric options</h3>
<dl> 
<dt><b>-v, --version</b></dt> 
<dd>Displays the version number of the installed instance of <b>gnumeric</b>.</dd> 
<dt><b>--no-splash</b></dt> 
<dd>Start <b>gnumeric</b> without showing the splash screen. The splash screen is normally shown if loading files takes too long.  </dd>
</dl> <h3>Options for window placement</h3>
<dl> 
<dt><b>-g, --geometry=WIDTHxHEIGHT+XOFF+YOFF</b></dt> 
<dd>Set the size and position of the first window. All units are in pixels. The X offset is from the left hand side of the screen, the Y offset is from the top of the screen. For example, -g=800x600+20+30 will open a gnumeric window 800 pixels wide by 600 pixels high, with the left edge of gnumeric 20 pixels from the left of the screen and the top edge of gnumeric 30 pixels from the top of the screen.</dd> 
<dt><b><b>--display=</b><i>DISPLAY</i></b></dt> 
<dd>X display to use, where DISPLAY has the form machinename:Xdisplay.Screen. Note that the machine displaying gnumeric must have granted the machine running gnumeric the right to display (see xhost).  </dd> 
<dt><b><b>--screen=</b><i>SCREEN</i></b></dt> 
<dd>X screen to use, a more compact form of the functionality described above.     </dd>
</dl> <h2>ADVANCED OPTIONS</h2> <h3>GNOME options</h3>
<dl> 
<dt><b>--disable-sound</b></dt> 
<dd>Disable sound server usage.</dd> 
<dt><b>--enable-sound</b></dt> 
<dd>Enable sound server usage.</dd> 
<dt><b>--espeaker=</b><i>HOSTNAME:PORT</i></dt> 
<dd>Host:port on which the sound server to use is running.</dd> 
<dt><b>--disable-crash-dialog</b></dt> 
<dd>Disable the bug submission dialog which appears if Gnumeric crashes.  </dd>
</dl> <h3>GTK options</h3>
<dl> 
<dt><b>--gdk-debug=</b><i>FLAGS</i></dt> 
<dd>Gdk debugging flags to set.</dd> 
<dt><b>--gdk-no-debug=</b><i>FLAGS</i></dt> 
<dd>Gdk debugging flags to unset.</dd> 
<dt><b>--sync</b></dt> 
<dd>Make X calls synchronous.</dd> 
<dt><b>--name=</b><i>NAME</i></dt> 
<dd>Program name as used by the window manager.</dd> 
<dt><b>--class=</b><i>CLASS</i></dt> 
<dd>Program class as used by the window manager.</dd> 
<dt><b>--gxid_host=</b><i>HOST</i></dt> 
<dd>The host on which to contact the gxid daemon. This overrides the GXID_HOST environment variable. This option is only available if GTK+ has been configured with --gdk-target=x11.</dd> 
<dt><b>--gxid_port=</b><i>PORT</i></dt> 
<dd>The port for the connection to gxid. This overrides the GXID_PORT environment variable. This option is only available if GTK+ has been configured with --gdk-target=x11.</dd> 
<dt><b>--gtk-debug=</b><i>FLAGS</i></dt> 
<dd>Gtk+ debugging flags to set.</dd> 
<dt><b>--gtk-no-debug=</b><i>FLAGS</i></dt> 
<dd>Gtk+ debugging flags to unset.</dd> 
<dt><b>--g-fatal-warnings</b></dt> 
<dd>Make all warnings fatal.</dd> 
<dt><b>--gtk-module=</b><i>MODULE</i></dt> 
<dd>Load an additional Gtk module.  </dd>
</dl> <h3>Session management options</h3>
<dl> 
<dt><b>--sm-client-id=</b><i>ID</i></dt> 
<dd>Specify session management ID.</dd> 
<dt><b>--sm-config-prefix=</b><i>PREFIX</i></dt> 
<dd>Specify prefix of saved configuration.</dd> 
<dt><b>--sm-disable</b></dt> 
<dd>Disable connection to session manager.   </dd>
</dl> <h2>VERSION</h2>
<p>This manual page describes <b>gnumeric</b> version 1.8.</p>
 <h2>BUGS</h2>
<p>For the list of known <b>gnumeric</b> bugs, or to report new ones please visit <i>http://bugzilla.gnome.org</i>.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ssconvert/">ssconvert</a></b>(1), <b><a href="/docs/linux/man/1-ssindex/">ssindex</a></b>(1), <b><a href="/docs/linux/man/1-ssdiff/">ssdiff</a></b>(1) <b><a href="/docs/linux/man/1-ssgrep/">ssgrep</a></b>(1)</p>
<p><b>The Gnumeric Manual</b> Available through the <b>Help</b> menu or online ⟨URL: http://www.gnome.org/projects/gnumeric/doc/gnumeric.shtml ⟩.</p>
<p>The Gnumeric Homepage ⟨URL: http://www.gnome.org/projects/gnumeric/ ⟩.</p>
<p>The GNOME project page ⟨URL: http://www.gnome.org/ ⟩.</p>
 <h2>LICENSE</h2>
<p><b>Gnumeric</b> is licensed under the terms of the General Public License (GPL), version 2 or 3. For information on this license look at the source code that came with the software or see the GNU project page ⟨URL: http://www.gnu.org/ ⟩.</p>
 <h2>COPYRIGHT</h2>
<p>The copyright on the <b>gnumeric</b> software and source code is held by the individual authors as is documented in the source code.</p>

 <h2>AUTHORS</h2> <h3>Gnumeric</h3>
<p>Jody Goldberg &lt;jody@gnome.org&gt; <br/> Miguel de Icaza &lt;miguel@gnome.org&gt; <br/> Morten Welinder &lt;terra@gnome.org&gt;</p>
<p>-- and many others. For a more complete list, see the About dialog.</p> <h3>This manual page</h3>
<p>Jan Schaumann &lt;jschauma@netmeister.org&gt; <br/> Adrian Custer &lt;acuster@gnome.org&gt;</p>
