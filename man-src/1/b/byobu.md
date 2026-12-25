---

title: "byobu(1)"
name: "byobu"
section: "1"
letter: "b"
url: "/docs/linux/man/1-byobu/"
description: "byobu – wrapper script for seeding a user's byobu configuration and launching a text based window manager (either screen or tmux)"
---

<p>byobu – wrapper script for seeding a user's byobu configuration and launching a text based window manager (either screen or tmux)</p>
 <h2>SYNOPSIS</h2>
<p>byobu [options]</p><p>byobu-screen [screen options]</p><p>byobu-tmux [tmux options]</p><p>Options to byobu are simply passed through <a href="/docs/linux/man/1-screen/">screen</a>(1) or <a href="/docs/linux/man/1-tmux/">tmux</a>(1).</p><h2>DESCRIPTION</h2>
<p><b>byobu</b> is a script that launches a text based window manager (either <b><a href="/docs/linux/man/1-screen/">screen</a></b>(1) or <b><a href="/docs/linux/man/1-tmux/">tmux</a></b>(1)) in the byobu configuration. This enables the display of system information and status notifications within two lines at the bottom of the screen session. It also enables multiple tabbed terminal sessions, accessible through simple keystrokes.</p>
<p><b>byobu</b> currently defaults to using <b><a href="/docs/linux/man/1-tmux/">tmux</a></b>(1) (if present) as the backend, however, this can be overridden with the <b><a href="/docs/linux/man/1-byobu-select-backend/">byobu-select-backend</a></b>(1) utility.</p>
<p>Note that BYOBU_CONFIG_DIR=<i>$XDG_CONFIG_HOME/byobu</i> if defined, and <i>$HOME/.byobu</i> otherwise.</p>
 <h2>BACKGROUND COLORS</h2>
<p>The background colors of the <b>byobu</b> status lines can be adjusted by editing the files <i>$HOME/.byobu/color</i> (for <b>byobu-screen</b>) and <i>$HOME/.byobu/color.tmux</i> (for <b>byobu-tmux</b>). The command <b>Ctrl-Shift-F5</b> will change the background to a randomly selected color when running in <b>byobu-tmux</b> mode. Simply remove those files to return to the default color configuration.</p>
 <h2>STATUS NOTIFICATIONS</h2>
<p><b>byobu</b> supports a number of unique and interesting status notifications across the lowest two lines in the screen. Each status notification item is independently configurable, enabled and disabled by the configuration utility. The guide below helps identify each status item (in alphabetical order):</p>
<p><b>apport</b> - symbol displayed if there are pending crash reports; {!} symbol displayed on the lower bar toward the left, in black on an orange background</p>
<p><b>arch</b> - system architecture; displayed on the lower bar toward the left, in the default text color on the default background color</p>
<p><b>battery</b> - battery information; display on the lower bar toward the right; - indicates discharging, + indicates charging, = indicates fully charged; when charging or discharging, the current battery capacity as a percentage is displayed; the colours green, yellow, and red are used to give further indication of the battery's charge state; you may override the detected battery by setting BATTERY=/proc/acpi/battery/BAT0 in <i>$BYOBU_CONFIG_DIR/statusrc</i></p>
<p><b>cpu_count</b> - the number of cpu's or cores on the system; displayed in the lower bar toward the right in the default text color on the default background, followed by a trailing 'x'</p>
<p><b>cpu_freq</b> - the current frequency of the cpu in GHz; displayed in the lower bar toward the right in white text on a light blue background</p>
<p><b>cpu_temp</b> - the cpu temperature in Celsius (default) or Fahrenheit, configure TEMP=F or TEMP=C in <i>$BYOBU_CONFIG_DIR/statusrc</i>; displayed in the lower bar toward the right in yellow text on a black background; you may override the detected cpu temperature device by setting MONITORED_TEMP=/proc/acpi/whatever in <i>$BYOBU_CONFIG_DIR/statusrc</i></p>
<p><b>custom</b> - user defined custom scripts; must be executable programs of any kind in <i>$BYOBU_CONFIG_DIR/bin</i>; must be named N_NAME, where N is the frequency in seconds to refresh the status indicator, and NAME is the name of the script; N should not be less than 5 seconds; the script should echo a small amount of text to standard out, standard error is discarded; the indicator will be displayed in the lower panel, in default colors, unless you manually specify the colors in your script's output; BEWARE, cpu-intensive custom scripts may impact your overall system performance and could upset your system administrator! In fact, you can easily copy and modify <b>any</b> status script usually found in <i>/usr/lib/byobu/*</i> to your local <i>$HOME/.byobu/</i> directory. <br/> Example: <i>$BYOBU_CONFIG_DIR/bin/1000_uname</i> <br/> #!/bin/sh <br/> printf &quot;\005{= bw}%s\005{-}&quot; &quot;$(uname -r)&quot;</p>

<p><b>date</b> - the system date in YYYY-MM-DD format, or you can set this to any valid <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) you like in <i>$BYOBU_CONFIG_DIR/datetime</i>; displayed in the lower on the far right in the default text color on the default background</p>
<p><b>disk</b> - total disk space available and total used on / directory; displayed in the lower bar on the far right in white text on a light purple background; override the default directory by specifying an alternate mount point with MONITORED_DISK=/wherever in <i>$BYOBU_CONFIG_DIR/statusrc</i></p>
<p><b>disk_io</b> - instantaneous read/write througput in kB/s or MB/s over the last 3 seconds; displayed in the lower bar toward the right in white text on a light purple background with a leading '&lt;' sign indicating 'read speed' and '&gt;' sign indicating 'write speed'; override the default monitored disk by specifying an alternate device with MONITORED_DISK=/dev/sdb, and override the default DISK_IO_THRESHOLD=50 (kB/s) in <i>$BYOBU_CONFIG_DIR/statusrc</i></p>
<p><b>distro</b> - OS/distribution name of the release running on the current system as reported by <b><a href="/docs/linux/man/1-lsb_release/">lsb_release</a>(1)</b> or <i>/etc/issue</i>; displayed in the lower bar in bold black text toward the left on a grey background; you may override the detected release with DISTRO=Whatever in <i>$BYOBU_CONFIG_DIR/statusrc</i></p>
<p><b>entropy</b> - a count of the system's current entropy in bytes; displayed in the lower bar toward the right in yellow text on a dark grey background; there is a leading 'e' to indicate 'entropy'</p>
<p><b>raid</b> - note very prominently if there is a RAID failure detected, in red blinking text on a white background; the term 'RAID' notes that there is something wrong with the RAID, and if there is a rebuild/resync in progress, the percent complete is also shown</p>
<p><b>fan_speed</b> - cpu or system fan speed as reported by lm-sensors; displayed in the lower bar toward the right in black text on a grey background; there is a trailing 'rpm' for units; you may override the detected fan by setting FAN=/sys/path/to/your/fan1_input in <i>$BYOBU_CONFIG_DIR/statusrc</i></p>
<p><b>hostname</b> - the hostname of the system; displayed in the upper bar on the far right in bold black text on a grey background; there is a leading '@' symbol if the username status is also enabled</p>
<p><b>ip_address</b> - the IPv4 address of the system in dotted decimal form; displayed in the upper bar on the far right in bold black text on a grey background; you can override and display your IPv6 address by setting 'IPV6=1', and you can show your external ip address by setting 'IP_EXTERNAL=1' in <i>$BYOBU_CONFIG_DIR/statusrc</i></p>
<p><b>ip_address4</b> - the IPv4 address of the system in dotted decimal form; displayed in the upper bar on the far right in bold black text on a grey background; you can show your external ip address by setting 'IP_EXTERNAL=1' in <i>$BYOBU_CONFIG_DIR/statusrc</i></p>
<p><b>ip_address6</b> - the IPv6 address of the system; displayed in the upper bar on the far right in bold black text on a grey background; you can show your external ip address by setting 'IP_EXTERNAL=1' in <i>$BYOBU_CONFIG_DIR/statusrc</i></p>
<p><b>load_average</b> - the system load average over the last 1 minute; displayed in the lower bar toward the right in black text on a yellow background; set LOAD_AVERAGES=3 in <i>$BYOBU_CONFIG_DIR/statusrc</i> to display all three intervals (1, 5, and 15 minutes) space-separated</p>
<p><b>logo</b> - an approximation of the current operating system's logo; displayed in the lower bar on the far left; you may customize this logo by setting a chosen logo with LOGO=:-D in <i>$BYOBU_CONFIG_DIR/statusrc</i></p>
<p><b>mail</b> - system mail for the current user; the letter '[M]' is displayed in the lower bar toward the left in black text on a grey background</p>
<p><b>memory</b> - total memory available and used percentage in the system; displayed in the lower bar toward the right in white text on a green background</p>
<p><b>menu</b> - a simple indicator directing new users to use the F9 keybinding to access the byobu menu</p>
<p><b>network</b> - instantaneous upload/download bandwidth in [GMk]bps over the last 3 seconds; nothing is displayed if traffic is 0; displayed in the lower bar toward the left in white text on a purple background with a leading '^' sign indicating 'up' and 'v' sign indicating 'down'; override the default interface by specifying an alternate interface with MONITORED_NETWORK=eth1, and override the default units (bits) with NETWORK_UNITS=bytes, and override the default NETWORK_THRESHOLD=20 (kbps) in <i>$BYOBU_CONFIG_DIR/statusrc</i></p>
<p><b>notify_osd</b> - Send on-screen notification messages to screen's notification buffer</p>
<p><b>packages</b> - total number of packages installed on the system; displayed in the lower bar in yellow text on a white background inside of square brackets, '[xxx]'</p>
<p><b>processes</b> - total number of processes running on the system; displayed in the lower bar in white text on a dark yellow background with a trailing '&amp;' indicating 'background processes'</p>
<p><b>reboot_required</b> - symbol present if a reboot is required following a system update; displayed in the lower bar white text on a blue background by the symbol '(R)'; additionally, reboot_required will print '&lt;F5&gt;' in white text on a blue background, if Byobu requires you to reload your profile to affect some changes; it will also detect if your system is currently in <b>powernap</b>(8) state and if so print '.zZ'; if your system is currently performing an <b>unattended-upgrade</b>(1) you will see a white warning sign on a red background.</p>
<p><b>release</b> - OS/distribution name of the release running on the current system as reported by <b><a href="/docs/linux/man/1-lsb_release/">lsb_release</a>(1)</b> or <i>/etc/issue</i>; displayed in the lower bar in bold black text toward the left on a grey background; you may override the detected release with RELEASE=Whatever in <i>$BYOBU_CONFIG_DIR/statusrc</i>; you may also abbreviate the release string to N characters by setting RELEASE_ABBREVIATED=N in <i>$BYOBU_CONFIG_DIR/statusrc</i></p>
<p><b>services</b> - users can configure a list of services to monitor, define the SERVICES variable in <i>$BYOBU_CONFIG_DIR/statusrc</i>, a whitespace separated of services, each service should include the init name of the service, then a pipe, and then an abbreviated name or symbol to display when running (e.g. SERVICES=&quot;ssh|ssh apache2|http&quot;); displayed in the lower bar toward the center in cyan on a white background</p>
<p><b>session</b> - byobu session name (only supported in <b><a href="/docs/linux/man/1-byobu-tmux/">byobu-tmux</a></b>(1)); displayed in the lower bar on the left in underlined black text on a white background</p>
<p><b>swap</b> - total swap space and total used as a percentage of the total available; displayed in the lower bar toward the right in black text on a light green background with a trailing '%' sign</p>
<p><b>time</b> - the system time in HH:MM:SS format (by default), or you can set this to any valid <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) you like in <i>$BYOBU_CONFIG_DIR/datetime</i>; displayed in the lower bar on the far right in the default text and default background colors</p>
<p><b>time_binary</b> - only for the hard core geek, the local system time in binary; requires UTF-8 support in a VERY recent version of GNU Screen; displayed in the lower bar on the far right in the default text and background colors</p>
<p><b>time_utc</b> - the UTC system time in HH:MM format; displayed in the lower bar on the far right in dark text on a light background</p>
<p><b>updates_available</b> - the number of updates available on the system; displayed in the lower bar toward the right in white text on a red background with a trailing '!' sign; if any updates are marked 'security updates', then there will be a total of two trailing exclamation points, '!!'</p>
<p><b>uptime</b> - the total system uptime since last boot; displayed in the lower bar toward the right in blue text on a grey background</p>
<p><b>users</b> - the number of remote users logged into the system via sshd, empty if 0 users; displayed in the lower bar toward the right in red text on a grey background with a trailing '#' sign; set USERS_DISTINCT=1 to instead count the number of distinct users logged into the system (rather than open ssh sessions)</p>
<p><b>whoami</b> - the name of the user who owns the screen session; displayed in the upper bar toward the far right in bold black text on a grey background</p>
<p><b>wifi_quality</b> - the connection rate and signal quality of the wifi connection; displayed in the lower bar toward the right in black text on a cyan background; the connection rate is in 'Mb/s' and the signal quality is as a percentage with a trailing '%'; override the default interface by specifying an alternate interface with MONITORED_NETWORK=wlan0 in <i>$BYOBU_CONFIG_DIR/statusrc</i></p>
 <h2>STATUS ICONS</h2>
<p><b>byobu</b> displays status indicators using different icons depending on your terminal encoding. When using <b><a href="/docs/linux/man/1-byobu-tmux/">byobu-tmux</a></b>(1) with UTF-8 encoding, Unicode symbols are displayed. Otherwise, ASCII-only icons are used (such as with <b><a href="/docs/linux/man/1-byobu-screen/">byobu-screen</a></b>(1) or non-UTF-8 terminals).</p>

<dl> 
<dt><b>Unicode Icons</b> (displayed when BYOBU_BACKEND=tmux and BYOBU_CHARMAP=UTF-8):</dt> 
 
<dt><b>updates_available:</b></dt> 
<dd>! = regular updates available; ⚠ = distribution upgrades available; ‼ = security updates available</dd> 
<dt><b>reboot_required:</b></dt> 
<dd>⟳ = system reboot required; ⚠ = unattended upgrade in progress; 🗹 = kernel is live-patched</dd> 
<dt><b>disk_io:</b></dt> 
<dd>◂ = disk read activity; ▸ = disk write activity</dd> 
<dt><b>network:</b></dt> 
<dd>▴ = network upload activity; ▾ = network download activity</dd> 
<dt><b>mail:</b></dt> 
<dd>⍌ = new mail waiting</dd> 
<dt><b>session:</b></dt> 
<dd>〣 = session indicator</dd> 
<dt><b>trash:</b></dt> 
<dd>♸ = items in trash</dd> 
<dt><b>ASCII Icons</b> (displayed with screen backend or non-UTF-8 terminals):</dt> 
 
<dt><b>updates_available:</b></dt> 
<dd>! = regular updates; /!\\ = upgrades; !! = security updates</dd> 
<dt><b>reboot_required:</b></dt> 
<dd>(R) = reboot required; /!\\ = upgrade running; [/] = live-patched</dd> 
<dt><b>disk_io:</b></dt> 
<dd>&lt; = read; &gt; = write</dd> 
<dt><b>network:</b></dt> 
<dd>^ = upload; v = download</dd> 
<dt><b>mail:</b></dt> 
<dd>[M] = new mail</dd> 
<dt><b>session:</b></dt> 
<dd>| = session indicator</dd> 
<dt><b>trash:</b></dt> 
<dd>T = trash</dd> 
<dt>To see detailed explanations of all active status indicators, press <b>Ctrl-a $</b> while running byobu.</dt> 

</dl> <h2>SESSIONS</h2>
<p>Byobu name screen sessions &quot;byobu&quot;, if unspecified. To hide sessions from <b><a href="/docs/linux/man/1-byobu-select-session/">byobu-select-session</a></b>(1), prepend a &quot;.&quot; to the beginning of the session name, like:</p>
<p> <br/> byobu -S .hidden</p>
<p>In <b><a href="/docs/linux/man/1-byobu-tmux/">byobu-tmux</a></b>(1), running <b>byobu</b> to attach to an already-running session does not, by default, reattach to that exact session object. Instead it creates a new session in the same tmux <i>session group</i> as the existing one, sharing the same set of windows and panes while giving each attaching terminal its own independent current-window focus and scrollback view. tmux names each member of the group by appending &quot;-2&quot;, &quot;-3&quot;, and so on to the original session's name, and the &quot;session&quot; status indicator (see STATUS NOTIFICATIONS above) counts every member of the group, not just one -- so opening and detaching from byobu repeatedly is expected to grow this count, and switching between group members with the window-switching keybindings will not show different window content, since the windows are shared. Every session in the group other than the original has tmux's <b>destroy-unattached</b> option set, so it is automatically destroyed as soon as you switch away from it, which is why the indicator eventually settles back down on its own.</p>
<p>To make <b>byobu</b> reattach to the exact same session instead of creating a new grouped one on every invocation, create an empty file at <i>$BYOBU_CONFIG_DIR/.reuse-session</i>:</p>
<p> <br/> touch $BYOBU_CONFIG_DIR/.reuse-session</p>
 <h2>WINDOWS</h2>
<p>Each open window in the screen session is displayed in the upper bar toward the far left. These are numbered, and include indicators as to activity in the window (see &quot;activity&quot; in <b><a href="/docs/linux/man/1-screen/">screen</a></b>(1) and <b><a href="/docs/linux/man/1-tmux/">tmux</a></b>(1) for symbol definitions). The current active window is highlighted by inverting the background/text from the rest of the window bar.</p>
<p>Users can create a list of windows to launch at startup in <i>$BYOBU_CONFIG_DIR/windows</i> and <i>$BYOBU_CONFIG_DIR/windows.tmux</i>. This file is the same syntax as <i>~/.screenrc</i> and <i>~/.tmuxrc</i>, each line specifying a window, as described in <b><a href="/docs/linux/man/1-screen/">screen</a></b>(1) or <b><a href="/docs/linux/man/1-tmux/">tmux</a></b>(1).</p>
<p>User can also launch Byobu with unique window sets. Users can store these as <i>$BYOBU_CONFIG_DIR/windows.[NAME]</i> and <i>$BYOBU_CONFIG_DIR/windows.tmux.[NAME]</i>, and launch Byobu with the environment variable <b>BYOBU_WINDOWS</b>=NAME.</p>
<p>For example: <br/> $ cat $BYOBU_CONFIG_DIR/windows.ssh_sessions <br/> screen -t localhost bash <br/> screen -t aussie ssh root@aussie <br/> screen -t beagle ssh root@beagle <br/> screen -t collie ssh root@collie</p>
<p>Then: <br/> $ BYOBU_WINDOWS=ssh_sessions byobu</p>
<p>For example: <br/> $ cat $BYOBU_CONFIG_DIR/windows.tmux.split4 <br/> new-session 'bash' ; <br/> new-window -n term1 ; <br/> new-window -n term2 ; <br/> new-window -n ssh ssh 10.9.8.7 ; <br/> split-window ; <br/> split-window ; <br/> split-window ; <br/> select-layout tiled ; <br/> select-pane -t 0</p>
<p>Then: <br/> $ BYOBU_WINDOWS=split4 byobu</p>
 <h2>UNITS OF MEASURE</h2>
<p>byobu uses binary for capacity measurements of KB, MB, GB, and TB. This means multiples of 1024 rather than multiples of 1000, in accordance with JEDEC Standard 100B.01 for memory capacity measurements. See: <br/> * http://en.wikipedia.org/wiki/JEDEC_memory_standards</p>
<p>byobu uses decimal for measurements of network data transfer, meaning multiple of 1000, rather than 1024. See: <br/> * http://en.wikipedia.org/wiki/Data_rate_units</p>
 <h2>KEYBINDINGS</h2>
<p>byobu keybindings can be user defined in /usr/share/byobu/keybindings/ (or within .screenrc if byobu-export was used). The common key bindings are:</p>
<p><b>F2</b> - Create a new window</p>
<p><b>F3</b> - Move to previous window</p>
<p><b>F4</b> - Move to next window</p>
<p><b>F5</b> - Reload profile</p>
<p><b>F6</b> - Detach from this session</p>
<p><b>F7</b> - Enter copy/scrollback mode</p>
<p><b>F8</b> - Re-title a window</p>
<p><b>F9</b> - Configuration Menu</p>
<p><b>F12</b> - Lock this terminal</p>
<p><b>shift-F2</b> - Split the screen horizontally</p>
<p><b>ctrl-F2</b> - Split the screen vertically</p>
<p><b>shift-F3</b> - Shift the focus to the previous split region</p>
<p><b>shift-F4</b> - Shift the focus to the next split region</p>
<p><b>shift-F5</b> - Join all splits</p>
<p><b>ctrl-F6</b> - Remove this split</p>
<p><b>ctrl-F5</b> - Reconnect GPG and SSH sockets</p>
<p><b>shift-F6</b> - Detach, but do not logout</p>
<p><b>alt-pgup</b> - Enter scrollback mode</p>
<p><b>alt-pgdn</b> - Enter scrollback mode</p>
<p><b>Ctrl-a $</b> - show detailed status</p>
<p><b>Ctrl-a R</b> - Reload profile</p>
<p><b>Ctrl-a !</b> - Toggle key bindings on and off (screen backend)</p>
<p><b>Shift-F12</b> - Toggle byobu F-key bindings on and off (tmux backend)</p>
<p><b>Ctrl-a k</b> - Kill the current window</p>
<p><b>Ctrl-a ~</b> - Save the current window's scrollback buffer</p>
 <h2>SCROLLBACK, COPY, PASTE MODES</h2>
<p>Each window in Byobu has up to 10,000 lines of scrollback history, which you can enter and navigate using the <b>alt-pgup</b> and <b>alt-pgdn</b> keys. Exit this scrollback mode by hitting <b>enter</b>. You can also easily copy and paste text from scrollback mode. To do so, enter scrollback using <b>alt-pgup</b> or <b>alt-pgdn</b>, press the <b>spacebar</b> to start highlighting text, use <b>up/down/left/right/pgup/pgdn</b> to select the text, and press <b>enter</b> to copy the text. You can then paste the text using <b>alt-insert</b> or <b>ctrl-a-]</b>.</p>
 <h2>BUGS</h2>
<p>For Byobu colors to work properly, older versions of GNU Screen require a 1-line patch to adjust MAX_WINMSG_REND in screen.c. The change is in GNU Screen's upstream source control system as of 2010-01-26, but GNU Screen has not released a new upstream version in several years. You can disable colors entirely by setting MONOCHROME=1 in <i>$BYOBU_CONFIG_DIR/statusrc</i>. For more information, see: <br/> * http://savannah.gnu.org/bugs/?22146</p>
<p>PuTTY users have reported that the F2, F3, and F4 shortcut keys are not working properly. PuTTY sends the same escape sequences as the linux console for F1-F4 by default. You can fix this problem in the PuTTY config, Terminal -&gt; Keyboard -&gt; Function keys: Xterm R6. See: <i>http://www.mail-archive.com/screen-users@gnu.org/msg01525.html</i></p>
<p>PuTTY users should configure enable UTF-8 characters in order to fix status refresh issues. You can fix this problem in the PuTTY configuration, Window -&gt; Translation: select UTF-8.</p>
<p>PuTTY users should avoid resizing their window to one character tall, as this can sometimes crash <b>byobu-screen</b>.</p>
<p>Apple Mac OSX terminal users have reported 'flashing text'. You can fix this in the advanced settings of the terminal application, with 'Declare Terminal As: xterm-color'.</p>
<p>Apple Mac keyboard users may need to specify a vt100 terminal by adding this to your OSX profile, in order to get Byobu's function keys and colors to work: <br/> alias ssh='TERM=vt100 ssh'</p>
<p>URxvt users have reported that Ctrl+Shift+F-key combinations do not work by default, because URxvt does not send the expected escape sequences for those key chords. You can fix this by adding the following to <i>~/.Xresources</i> (then running <b>xrdb -merge ~/.Xresources</b>):</p>
<pre>  URxvt.keysym.S-C-F1:  string:\033[11@
  URxvt.keysym.S-C-F2:  string:\033[12@
  URxvt.keysym.S-C-F3:  string:\033[13@
  URxvt.keysym.S-C-F4:  string:\033[14@
  URxvt.keysym.S-C-F5:  string:\033[15@
  URxvt.keysym.S-C-F6:  string:\033[17@
  URxvt.keysym.S-C-F7:  string:\033[18@
  URxvt.keysym.S-C-F8:  string:\033[19@
  URxvt.keysym.S-C-F9:  string:\033[20@
  URxvt.keysym.S-C-F10: string:\033[21@
  URxvt.keysym.S-C-F11: string:\033[23@
  URxvt.keysym.S-C-F12: string:\033[24@</pre><p>See: <i>https://github.com/dustinkirkland/byobu/issues/108</i></p><p>Users of a non-UTF-8 locale (such as cs_CZ charset ISO-8859-2), may need to add &quot;defutf8 off&quot; to <i>~/.screenrc</i>, if some characters are rendering as &quot;?&quot;.</p>
<p>Users who customize their PS1 prompt need to put this setting in <i>~/.bashrc</i>, rather than <i>~/.profile</i>, in order for it to work correctly with Byobu.</p>
<p>If you run <b><a href="/docs/linux/man/1-byobu/">byobu</a></b>(1) under <b><a href="/docs/linux/man/8-sudo/">sudo</a></b>(8), you <b>must</b> use the -H option, such that the user's $HOME directory environment variable is set properly. Otherwise, <b><a href="/docs/linux/man/1-byobu/">byobu</a></b>(1) will create a bunch of directories in the $SUDO_USER's $HOME, but will be owned by root. To prevent this from happening, <b><a href="/docs/linux/man/1-byobu/">byobu</a></b>(1) will simply refuse to run if $USER does not own $HOME.</p>
<p>Byobu requires a suitable <b><a href="/docs/linux/man/3-ulimit/">ulimit</a></b>(3) values to run. If you get an error at startup saying, 'pipe: too many open files', then check your ulimit -a values, as your &quot;open files&quot; or &quot;max user processes&quot; are too low. In this case, you will probably need to run simple <b><a href="/docs/linux/man/1-screen/">screen</a></b>(1)</p>
 <h2>SEE ALSO</h2>
<dl> 
<dt><b><a href="/docs/linux/man/1-screen/">screen</a></b>(1), <b><a href="/docs/linux/man/1-byobu-config/">byobu-config</a></b>(1), <b><a href="/docs/linux/man/1-byobu-export/">byobu-export</a></b>(1), <b><a href="/docs/linux/man/1-byobu-status/">byobu-status</a></b>(1), <b>byobu-status-detail</b><b>(1), </b><b>byobu-enable</b><b>(1), </b><b>byobu-launch</b><b>(1), </b><b>byobu-select-backend</b><b>(1), </b><b>tmux</b><b>(1)</b></dt> 
 
<dt><i>https://byobu.org</i></dt> 

</dl> <h2>AUTHOR</h2>
<p>This manpage and the utility were written by Dustin Kirkland &lt;kirkland@byobu.org&gt; for Ubuntu systems (but may be used by others). Permission is granted to copy, distribute and/or modify this document and the utility under the terms of the GNU General Public License, Version 3 published by the Free Software Foundation.</p>
<p>The complete text of the GNU General Public License can be found in <i>/usr/share/common-licenses/GPL</i> on Debian/Ubuntu systems, or in <i>/usr/share/doc/fedora-release-*/GPL</i> on Fedora systems, or on the web at <i>http://www.gnu.org/licenses/gpl.txt</i>.</p>
