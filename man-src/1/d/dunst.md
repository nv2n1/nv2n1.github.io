---
title: "dunst(1)"
name: "dunst"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dunst/"
description: "dunst – a customizable and lightweight notification-daemon"
---

<p>dunst – a customizable and lightweight notification-daemon</p> <h2>SYNOPSIS</h2>
<pre><code>dunst [--config FILE] [--verbosity v] [--print] [--startup_notification]</code></pre><h2>DESCRIPTION</h2>
<p>Dunst is a highly configurable and lightweight notification daemon.</p> <h3>Autostarting dunst</h3>
<p>On most installations, dunst should be able to automatically be started by D-Bus when a notification is sent. This is not recommended when multiple notification daemons are installed, because D-Bus will not know which one to start. Other ways of autostarting dunst include starting dunst with your desktop environment or window manager's autostart functionality or via the provided systemd service.</p> <h2>COMMAND LINE OPTIONS</h2>
<dl> 
<dt><b>-h/-help/--help</b></dt> 
<dd>List all command line flags</dd> 
<dt><b>-conf/-config/--config FILE</b></dt> 
<dd>Use alternative config file. This disables the search for other config files. If it cannot be opened, dunst will issue a warning and fall back on its internal defaults. (Hint: `dunst -conf - &lt;/dev/null` can be used to enforce the defaults, i.e. for testing)</dd> 
<dt><b>-v/-version/--version</b></dt> 
<dd>Print version information.</dd> 
<dt><b>-verbosity/--verbosity</b> (values: 'crit', 'warn', 'mesg', 'info', 'debug' default 'mesg')</dt> 
<dd>Do not display log messages, which have lower precedence than specified verbosity. This won't affect printing notifications on the terminal. Use the '-print' option for this.</dd> 
<dt><b>-print/--print</b></dt> 
<dd>Print notifications to stdout. This might be useful for logging, setting up rules or using the output in other scripts.</dd> 
<dt><b>-startup_notification/--startup_notification</b></dt> 
<dd>Display a notification on startup.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>A default configuration file is included (usually /etc/xdg/dunst/dunstrc) and serves as the least important configuration file. Note: this was previously /usr/share/dunst/dunstrc. You can edit this file to change the system-wide defaults or copy it to a more important location to override its settings. See the FILES section for more details on where dunst searches for its configuration files and how settings get applied.</p>
<p>See <b>dunst</b>(5) for all possible settings.</p> <h3>NOTIFY-SEND HINTS</h3>
<p>Dunst is able to get different colors for a message via notify-send. In order to do that you have to add a hint via the -h option. The progress value can be set with a hint, too.</p>
<p>See <b>dunst</b>(5) for the list of accepted hints.</p>
<p>Some examples:</p>

<pre>    notify-send -h string:fgcolor:#ff4444
    notify-send -h string:bgcolor:#4444ff -h string:fgcolor:#ff4444 -h string:frcolor:#44ff44
    notify-send -h int:value:42 &quot;Working ...&quot;
</pre> <h2>MISCELLANEOUS</h2>
<p>Dunst can be paused via the `dunstctl set-paused true` command. To unpause dunst use `dunstctl set-paused false`. Another way is to send SIGUSR1 and SIGUSR2 to pause and unpause respectively. Pausing using dunstctl is recommended over using signals, because the meaning of the signals isn't stable and might change in the future.</p>
<p>When paused, dunst won't display any notifications, but keeps all notifications in a queue. This can for example be wrapped around a screen locker (i3lock, slock) to prevent flickering of notifications through the lock, and to read all missed notifications after returning to the computer.</p> <h2>FILES</h2>
<p>These are the base directories dunst searches for configuration files in <i>descending order of importance</i>:</p>
<dl> 
<dt>$XDG_CONFIG_HOME</dt> 
<dd>This is the most important directory. (&quot;$HOME/.config&quot; if unset or empty)</dd> 
<dt>$XDG_CONFIG_DIRS</dt> 
<dd>This, like $PATH for instance, is a :-separated list of base directories in <i>descending order of importance</i>. (<i>/etc/xdg</i> if unset or empty)</dd>
</dl>
<p>Dunst will search these directories for the following relative file paths:</p>
<dl> 
<dt><i>dunst/dunstrc</i></dt> 
<dd>This is the base config and as such the least important in a particular base directory.</dd> 
<dt><i>dunst/dunstrc.d/*.conf</i></dt> 
<dd>These are &quot;drop-ins&quot; (mind the &quot;.d&quot; suffix of the directory). They are more important than the base dunstrc in the parent directory, as they are considered to be small snippets to override settings. The last in lexical order is the most important one, so you can easily change the order by renaming them. A common approach to naming drop-ins is to prefix them with numbers, i.e.:  <pre>    00-least-important.conf
    01-foo.conf
    20-bar.conf
    99-most-important.conf
    </pre> <p>Only files with the <b>.conf</b> suffix will be read.</p> </dd>
</dl>
<p>Only settings from the last base config the corresponding drop-ins get applied. So if a dunstrc is first found in <i>~/.config/dunst/dunstrc</i>, drop-ins will be searched in <i>~/.config/dunst/dunstrc.d/*</i>. Settings in more important files override those in less important ones.</p>
<p>If you want to dynamically change the config you can simply use the command <b>dunstctl reload</b> to load the modified files. See more in <b>dunst</b>(5).</p> <h2>REPORTING BUGS</h2>
<p>Bugs and suggestions should be reported on GitHub at https://github.com/dunst-project/dunst/issues</p> <h2>COPYRIGHT</h2>
<p>Copyright 2011-2014 Sascha Kruse</p>
<p>Copyright 2014-2026 Dunst contributors</p>
<p>Dunst is released under the BSD 3-Clause License, see LICENSE for more information.</p>
<p>If you feel that copyrights are violated, please send an email to the maintainers.</p> <h2>SEE ALSO</h2>
<p><b>dunst</b>(5), <b>dunstctl</b>(1), <b><a href="/docs/linux/man/1-dmenu/">dmenu</a></b>(1), <b><a href="/docs/linux/man/1-notify-send/">notify-send</a></b>(1), <b>dunstify</b>(1)</p>
