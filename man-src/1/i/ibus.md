---

title: "ibus(1)"
name: "ibus"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ibus/"
description: "ibus – command line utility for ibus"
---

<p><b>ibus</b> - command line utility for ibus</p>
 <h2>SYNOPSIS</h2>
<pre><code>ibus COMMAND [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>IBus is an Intelligent Input Bus. It is a new input framework for Linux OS. It provides full featured and user friendly input method user interface. It also may help developers to develop input method easily.</p>

<p><b>ibus</b> is a command line utility which can restart or exit ibus-daemon, get or set the current ibus engine or list the ibus engines.</p>

<p>Homepage: https://github.com/ibus/ibus/wiki</p>
 <h2>COMMAND</h2>
<dl> 
<dt><b>help</b></dt> 
<dd>Show the commands list.</dd> 
<dt><b>engine</b> [<b>ENGINE_NAME</b>]</dt> 
<dd>Show the curent ibus engine when <b>ENGINE_NAME</b> is not given. Set <b>ENGINE_NAME</b> to the current ibus engine.</dd> 
<dt><b>exit</b></dt> 
<dd>Exit ibus-daemon.</dd> 
<dt><b>list-engine</b></dt> 
<dd>Show ibus engines list.</dd> 
<dt><b>restart</b> [<b>--type=TYPE|--verbose|--help</b>]</dt> 
<dd>Restart ibus-daemon. This command tries to restart ibus-daemon via systemd firstly and directly secondary by default. If <b>--type=systemd</b> is given, It tries to restart via systemd only. If <b>--type=direct</b> is given, It tries to restart with an IBus API only. GNOME desktop runs ibus-daemon via systemd and other desktops run ibus-daemon directly.</dd> 
<dt><b>start</b> [<b>--type=TYPE|--verbose|--help</b>]</dt> 
<dd>Start ibus-daemon. This command tries to start ibus-daemon via systemd firstly and directly secondary by default. If <b>--type=systemd</b> is given, It tries to start as a background process via systemd only. If <b>--type=direct</b> is given, It tries to start directly only as a foreground process and other option arguments of ibus command are sent to ibus-daemon. E.g. ibus start <b>--type=direct</b> <b>--xim</b> &amp; GNOME desktop runs ibus-daemon via systemd and other desktops run ibus-daemon directly.</dd> 
<dt><b>version</b></dt> 
<dd>Show the ibus version.</dd> 
<dt><b>read-cache</b> [<b>--system|--file=FILE|--help</b>]</dt> 
<dd>Show the content of the user registry cache if <b>--system</b> is not given. Show the content of the system registry cache if <b>--system</b> is given. Show the content of the custom registry cache <b>FILE</b> if <b>--file=FILE</b> is given.</dd> 
<dt><b>write-cache</b> [<b>--system|--file=FILE|--help</b>]</dt> 
<dd>Save the user registry cache if <b>--system</b> is not given. Save the system registry cache if <b>--system</b> is given. Save the custom registry cache <b>FILE</b> if <b>--file=FILE</b> is given. <p>By default, it reads the component XML files from the standard component directory (<i>/usr/share/ibus/component</i>), you can set <i>IBUS_COMPONENT_PATH</i> environment variable for custom component directories, separated by ':'.</p> </dd> 
<dt><b>address</b></dt> 
<dd>Show the D-Bus address of ibus-daemon.</dd> 
<dt><b>read-config</b></dt> 
<dd>Print the setting values in a gsettings configuration file.</dd> 
<dt><b>reset-config</b></dt> 
<dd>Reset the user setting values to the default ones in a gsettings configuration file.</dd> 
<dt><b>watch</b></dt> 
<dd>Under construction.</dd> 
<dt><b>emoji</b> [<b>--font=FONT|--lang=LANG|--help|--partial-match</b>]</dt> 
<dd>Launch IBus Emojier ( <b>ibus-emoji (1)</b> ) and save the selected emoji to your clipboard. Can choose an emoji font with <b>--font</b> option. Can choose a language of emoji annotations with <b>--lang</b> option. If LANG=&quot;en&quot;, IBus Emojier loads /usr/share/ibus/dicts/emoji-en.dict . <b>--partial-match</b> option enables to match annotations with a partial string. These settings are available with <b>ibus-setup (1)</b> utility.</dd> 
<dt><b>im-module</b> [<b>--type=TYPE|--help</b>]</dt> 
<dd>Show an internal im-module value in a virtual GTK application. If IBus is installed and configured properly, the output is &quot;ibus&quot;. This sub-command is useful for some users who build IBus from the source codes and check the configurations. Currently the sub-command supports GTK applications only and the default is GTK3. If you wish to check a GTK4 application, you can specify <b>--type=gtk4</b> option and you can choose one of &quot;gtk2&quot;, &quot;gtk3&quot; and &quot;gtk4&quot;.  </dd>
</dl> <h2>BUGS</h2>
<p>If you find a bug, please report it at https://github.com/ibus/ibus/issues</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-ibus-emoji/">ibus-emoji</a></b>(7)</p>
