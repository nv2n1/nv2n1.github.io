---

title: "i3status(1)"
name: "i3status"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i3status/"
description: "i3status – Generates a status line for i3bar, dzen2, xmobar or lemonbar"
---

<p>i3status – Generates a status line for i3bar, dzen2, xmobar or lemonbar</p> <h2>SYNOPSIS</h2>
<pre><code>i3status [-c configfile] [-h] [-v] [--run-once]</code></pre><h2>OPTIONS</h2>
<p>-c --config</p>
<p>Specifies an alternate configuration file path. By default, i3status looks for configuration files in the following order:</p>
<p>1.~/.config/i3status/config (or $XDG_CONFIG_HOME/i3status/config if set)</p>

<p>2./etc/xdg/i3status/config (or $XDG_CONFIG_DIRS/i3status/config if set)</p>

<p>3.~/.i3status.conf</p>

<p>4./etc/i3status.conf</p> <p>-h --help</p>
<p>Print the verison and a minimal syntax.</p>
<p>-v --version</p>
<p>Print the version and any build configuration.</p>
<p>--run-once</p>
<p>Only run once instead of looping.</p> <h2>DESCRIPTION</h2>
<p>i3status is a small program for generating a status bar for i3bar, dzen2, xmobar, lemonbar or similar programs. It is designed to be very efficient by issuing a very small number of system calls, as one generally wants to update such a status line every second. This ensures that even under high load, your status bar is updated correctly. Also, it saves a bit of energy by not hogging your CPU as much as spawning the corresponding amount of shell commands would.</p> <h2>CONFIGURATION</h2>
<p>The basic idea of i3status is that you can specify which &quot;modules&quot; should be used (the order directive). You can then configure each module with its own section. For every module, you can specify the output format. See below for a complete reference.</p>
<p><b>Sample configuration</b>.</p>
 <pre>general {
        output_format = &quot;dzen2&quot;
        colors = true
        interval = 5
}
order += &quot;ipv6&quot;
order += &quot;disk /&quot;
order += &quot;run_watch DHCP&quot;
order += &quot;run_watch VPNC&quot;
order += &quot;path_exists VPN&quot;
order += &quot;wireless wlan0&quot;
order += &quot;ethernet eth0&quot;
order += &quot;battery 0&quot;
order += &quot;cpu_temperature 0&quot;
order += &quot;memory&quot;
order += &quot;load&quot;
order += &quot;tztime local&quot;
order += &quot;tztime berlin&quot;
wireless wlan0 {
        format_up = &quot;W: (%quality at %essid, %bitrate) %ip&quot;
        format_down = &quot;W: down&quot;
}
ethernet eth0 {
        format_up = &quot;E: %ip (%speed)&quot;
        format_down = &quot;E: down&quot;
}
battery 0 {
        format = &quot;%status %percentage %remaining %emptytime&quot;
        format_down = &quot;No battery&quot;
        status_chr = &quot;⚡ CHR&quot;
        status_bat = &quot;🔋 BAT&quot;
        status_unk = &quot;? UNK&quot;
        status_full = &quot;☻ FULL&quot;
        status_idle = &quot;☻ IDLE&quot;
        path = &quot;/sys/class/power_supply/BAT%d/uevent&quot;
        low_threshold = 10
}
run_watch DHCP {
        pidfile = &quot;/var/run/dhclient*.pid&quot;
}
run_watch VPNC {
        # file containing the PID of a vpnc process
        pidfile = &quot;/var/run/vpnc/pid&quot;
}
path_exists VPN {
        # path exists when a VPN tunnel launched by nmcli/nm-applet is active
        path = &quot;/proc/sys/net/ipv4/conf/tun0&quot;
}
tztime local {
        format = &quot;%Y-%m-%d %H:%M:%S&quot;
        hide_if_equals_localtime = true
}
tztime berlin {
        format = &quot;%Y-%m-%d %H:%M:%S %Z&quot;
        timezone = &quot;Europe/Berlin&quot;
}
load {
        format = &quot;%5min&quot;
}
cpu_temperature 0 {
        format = &quot;T: %degrees °C&quot;
        path = &quot;/sys/devices/platform/coretemp.0/temp1_input&quot;
}
memory {
        format = &quot;%used&quot;
        threshold_degraded = &quot;10%&quot;
        format_degraded = &quot;MEMORY: %free&quot;
}
disk &quot;/&quot; {
        format = &quot;%free&quot;
}
read_file uptime {
        path = &quot;/proc/uptime&quot;
}</pre>  <h3>General</h3>
<p>The colors directive will disable all colors if you set it to false. You can also specify the colors that will be used to display &quot;good&quot;, &quot;degraded&quot; or &quot;bad&quot; values using the color_good, color_degraded or color_bad directives, respectively. Those directives are only used if color support is not disabled by the colors directive. The input format for color values is the canonical RGB hexadecimal triplet (with no separators between the colors), prefixed by a hash character (&quot;#&quot;).</p>
<p><b>Example configuration</b>:</p>
 <pre>color_good = &quot;#00FF00&quot;</pre> <p>Likewise, you can use the color_separator directive to specify the color that will be used to paint the separator bar. The separator is always output in color, even when colors are disabled by the colors directive. This option has no effect when output_format is set to i3bar or none.</p>
<p>The interval directive specifies the time in seconds for which i3status will sleep before printing the next status line.</p>
<p>Using output_format you can choose which format strings i3status should use in its output. Currently available are:</p>
<p>i3bar</p>
<p>i3bar comes with i3 and provides a workspace bar which does the right thing in multi-monitor situations. It also comes with tray support and can display the i3status output. This output type uses JSON to pass as much meta-information to i3bar as possible (like colors, which blocks can be shortened in which way, etc.).</p>
<p>dzen2</p>
<p>Dzen is a general purpose messaging, notification and menuing program for X11. It was designed to be scriptable in any language and integrate well with window managers like dwm, wmii and xmonad though it will work with any window manager</p>
<p>xmobar</p>
<p>xmobar is a minimalistic, text based, status bar. It was designed to work with the xmonad Window Manager.</p>
<p>lemonbar</p>
<p>lemonbar is a lightweight bar based entirely on XCB. It has full UTF-8 support and is EWMH compliant.</p>
<p>term</p>
<p>Use ANSI Escape sequences to produce a terminal-output as close as possible to the graphical outputs. This makes debugging your config file a little bit easier because the terminal-output of i3status becomes much more readable, but should only used for such quick glances, because it will only support very basic output-features (for example you only get 3 bits of color depth).</p>
<p>none</p>
<p>Does not use any color codes. Separates values by the pipe symbol by default. This should be used with i3bar and can be used for custom scripts.</p>
<p>It’s also possible to use the color_good, color_degraded, color_bad directives to define specific colors per module. If one of these directives is defined in a module section its value will override the value defined in the general section just for this module.</p>
<p>If you don’t fancy the vertical separators between modules i3status/i3bar uses by default, you can employ the separator directive to configure how modules are separated. You can also disable the default separator altogether by setting it to the empty string. You might then define separation as part of a module’s format string. This is your only option when using the i3bar output format as the separator is drawn by i3bar directly otherwise. For the other output formats, the provided non-empty string will be automatically enclosed with the necessary coloring bits if color support is enabled.</p>
<p>i3bar supports Pango markup, allowing your format strings to specify font, color, size, etc. by setting the markup directive to &quot;pango&quot;. Note that the ampersand (&quot;&amp;&quot;), less-than (&quot;&lt;&quot;), greater-than (&quot;&gt;&quot;), single-quote (&quot;'&quot;), and double-quote (&quot;&quot;&quot;) characters need to be replaced with &quot;&amp;amp;&quot;, &quot;&amp;lt;&quot;, &quot;&amp;gt;&quot;, &quot;&amp;apos;&quot;, and &quot;&amp;quot;&quot; respectively. This is done automatically for generated content (e.g. wireless ESSID, time).</p>
<p><b>Example configuration</b>:</p>
 <pre>general {
    output_format = &quot;xmobar&quot;
    separator = &quot;  &quot;
}
order += &quot;load&quot;
order += &quot;disk /&quot;
load {
    format = &quot;[ load: %1min, %5min, %15min ]&quot;
}
disk &quot;/&quot; {
    format = &quot;%avail&quot;
}</pre> <h3>IPv6</h3>
<p>This module gets the IPv6 address used for outgoing connections (that is, the best available public IPv6 address on your computer) and the interface it is assigned to.</p>
<p><b>Example format_up</b>: %iface: %ip</p>
<p><b>Example format_down</b>: no IPv6</p> <h3>Disk</h3>
<p>Gets used, free, available and total amount of bytes on the given mounted filesystem.</p>
<p>These values can also be expressed in percentages with the percentage_used, percentage_free, percentage_avail and percentage_used_of_avail formats.</p>
<p>Byte sizes are presented in a human readable format using a set of prefixes whose type can be specified via the &quot;prefix_type&quot; option. Three sets of prefixes are available:</p>
<p>binary</p>
<p>IEC prefixes (Ki, Mi, Gi, Ti) represent multiples of powers of 1024. This is the default.</p>
<p>decimal</p>
<p>SI prefixes (k, M, G, T) represent multiples of powers of 1000.</p>
<p>custom</p>
<p>The custom prefixes (K, M, G, T) represent multiples of powers of 1024.</p>
<p>It is possible to define a low_threshold that causes the disk text to be displayed using color_bad. The low_threshold type can be of threshold_type &quot;bytes_free&quot;, &quot;bytes_avail&quot;, &quot;percentage_free&quot;, or &quot;percentage_avail&quot;, where the former two can be prepended by a generic prefix (k, m, g, t) having prefix_type. So, if you configure low_threshold to 2, threshold_type to &quot;gbytes_avail&quot;, and prefix_type to &quot;binary&quot;, and the remaining available disk space is below 2 GiB, it will be colored bad. If not specified, threshold_type is assumed to be &quot;percentage_avail&quot; and low_threshold to be set to 0, which implies no coloring at all. You can customize the output format when below low_threshold with format_below_threshold.</p>
<p>You can define a different format with the option &quot;format_not_mounted&quot; which is used if the path does not exist or is not a mount point. Defaults to &quot;&quot;.</p>
<p><b>Example order</b>: disk /mnt/usbstick</p>
<p><b>Example format</b>: %free (%avail)/ %total</p>
<p><b>Example format</b>: %percentage_used used, %percentage_free free, %percentage_avail avail</p>
<p><b>Example prefix_type</b>: custom</p>
<p><b>Example low_threshold</b>: 5</p>
<p><b>Example format_below_threshold</b>: Warning: %percentage_avail</p>
<p><b>Example threshold_type</b>: percentage_free</p> <h3>Run-watch</h3>
<p>Expands the given path to a pidfile and checks if the process ID found inside is valid (that is, if the process is running). You can use this to check if a specific application, such as a VPN client or your DHCP client is running. There also is an option format_down. You can hide the output with format_down=&quot;&quot;.</p>
<p><b>Example order</b>: run_watch DHCP</p>
<p><b>Example format</b>: %title: %status</p> <h3>Path-exists</h3>
<p>Checks if the given path exists in the filesystem. You can use this to check if something is active, like for example a VPN tunnel managed by NetworkManager. There also is an option format_down. You can hide the output with format_down=&quot;&quot;.</p>
<p><b>Example order</b>: path_exists VPN</p>
<p><b>Example format</b>: %title: %status</p> <h3>Wireless</h3>
<p>Gets the link quality, frequency and ESSID of the given wireless network interface. You can specify different format strings for the network being connected or not connected. The quality is padded with leading zeroes by default; to pad with something else use format_bitrate, format_noise, format_quality or format_signal.</p>
<p>The special interface name _first_ will be replaced by the first wireless network interface found on the system (excluding devices starting with &quot;lo&quot;).</p>
<p><b>Example order</b>: wireless wlan0</p>
<p><b>Example format_up</b>: W: (%quality at %essid, %bitrate / %frequency) %ip</p>
<p><b>Example format_down</b>: W: down</p>
<p><b>Example format_bitrate</b>: &quot;%g %cb/s&quot;</p>
<p><b>Example format_noise</b>: &quot;%03d%s&quot;</p>
<p><b>Example format_quality</b>: &quot;%03d%s&quot;</p>
<p><b>Example format_signal</b>: &quot;%03d%s&quot;</p> <h3>Ethernet</h3>
<p>Gets the IP address and (if possible) the link speed of the given ethernet interface. If no IPv4 address is available and an IPv6 address is, it will be displayed.</p>
<p>The special interface name _first_ will be replaced by the first non-wireless network interface found on the system (excluding devices starting with &quot;lo&quot;).</p>
<p><b>Example order</b>: ethernet eth0</p>
<p><b>Example format_up</b>: E: %ip (%speed)</p>
<p><b>Example format_down</b>: E: down</p> <h3>Battery</h3>
<p>Gets the status (charging, discharging, unknown, full), percentage, remaining time and power consumption (in Watts) of the given battery and when it’s estimated to be empty. If you want to use the last full capacity instead of the design capacity (when using the design capacity, it may happen that your battery is at 23% when fully charged because it’s old. In general, I want to see it this way, because it tells me how worn off my battery is.), just specify last_full_capacity = true. You can show seconds in the remaining time and empty time estimations by setting hide_seconds = false.</p>
<p>If you want the battery percentage to be shown in another format, use format_percentage. integer_battery_capacity = true is a legacy option for format_percentage = &quot;%.00f%s&quot;</p>
<p>If your battery is represented in a non-standard path in /sys, be sure to modify the path property accordingly, i.e. pointing to the uevent file on your system. The first occurrence of %d gets replaced with the battery number, but you can just hard-code a path as well.</p>
<p>It is possible to define a low_threshold that causes the battery text to be colored color_bad. The low_threshold type can be of threshold_type &quot;time&quot; or &quot;percentage&quot;. So, if you configure low_threshold to 10 and threshold_type to &quot;time&quot;, and your battery lasts another 9 minutes, it will be colored color_bad.</p>
<p>To show an aggregate of all batteries in the system, use &quot;all&quot; as the number. In this case (for Linux), the /sys path must contain the &quot;%d&quot; sequence. Otherwise, the number indicates the battery index as reported in /sys.</p>
<p>Optionally custom strings including any UTF-8 symbols can be used for different battery states. This makes it possible to display individual symbols for each state (charging, discharging, unknown, full). Of course it will also work with special iconic fonts, such as FontAwesome. If any of these special status strings are omitted, the default (CHR, BAT, UNK, FULL) is used.</p>
<p><b>Example order (for the first battery)</b>: battery 0</p>
<p><b>Example order (aggregate of all batteries)</b>: battery all</p>
<p><b>Example format</b>: %status %remaining (%emptytime %consumption)</p>
<p><b>Example format_down</b>: No battery</p>
<p><b>Example format_percentage</b>: &quot;%.02f%s&quot;</p>
<p><b>Example status_chr</b>: ⚡ CHR</p>
<p><b>Example status_bat</b>: 🔋 BAT</p>
<p><b>Example status_unk</b>: ? UNK</p>
<p><b>Example status_full</b>: ☻ FULL</p>
<p><b>Example low_threshold</b>: 30</p>
<p><b>Example threshold_type</b>: time</p>
<p><b>Example path (%d replaced by title number)</b>: /sys/class/power_supply/CMB%d/uevent</p>
<p><b>Example path (ignoring the number)</b>: /sys/class/power_supply/CMB1/uevent</p> <h3>CPU-Temperature</h3>
<p>Gets the temperature of the given thermal zone. It is possible to define a max_threshold that will color the temperature red in case the specified thermal zone is getting too hot. Defaults to 75 degrees C. The output format when above max_threshold can be customized with format_above_threshold.</p>
<p><b>Example order</b>: cpu_temperature 0</p>
<p><b>Example format</b>: T: %degrees °C</p>
<p><b>Example max_threshold</b>: 42</p>
<p><b>Example format_above_threshold</b>: Warning T above threshold: %degrees °C</p>
<p><b>Example path</b>: /sys/devices/platform/coretemp.0/temp1_input</p> <h3>CPU Usage</h3>
<p>Gets the percentual CPU usage from /proc/stat (Linux) or sysctl(3) (FreeBSD/OpenBSD).</p>
<p>It is possible to define a max_threshold that will color the load value with color_bad in case the CPU average over the last interval is getting higher than the configured threshold. Defaults to 95. The output format when above max_threshold can be customized with format_above_threshold.</p>
<p>It is possible to define a degraded_threshold that will color the load value with color_degraded in case the CPU average over the last interval is getting higher than the configured threshold. Defaults to 90. The output format when above degraded threshold can be customized with format_above_degraded_threshold.</p>
<p>For displaying the Nth CPU usage, you can use the %cpu&lt;N&gt; format string, starting from %cpu0. This feature is currently not supported in FreeBSD.</p>
<p><b>Example order</b>: cpu_usage</p>
<p><b>Example format</b>: all: %usage CPU_0: %cpu0 CPU_1: %cpu1</p>
<p><b>Example max_threshold</b>: 75</p>
<p><b>Example format_above_threshold</b>: Warning above threshold: %usage</p>
<p><b>Example degraded_threshold</b>: 25</p>
<p><b>Example format_above_degraded_threshold</b>: Warning above degraded threshold: %usage</p> <h3>Memory</h3>
<p>Gets the memory usage from system on a Linux system from /proc/meminfo. Other systems are currently not supported.</p>
<p>As format placeholders, total, used, free, available and shared are available. These will print human readable values. It’s also possible to prefix the placeholders with percentage_ to get a value in percent.</p>
<p>It’s possible to define a threshold_degraded and a threshold_critical to color the status bar output in color_degraded or color_bad, if the available memory falls below the given threshold. Possible values of the threshold can be any integer, suffixed with an iec symbol (T, G, M, K). Alternatively, the integer can be suffixed by a percent sign, which then gets evaluated relatively to total memory.</p>
<p>If the format_degraded parameter is given and either the critical or the degraded threshold applies, format_degraded will get used as format string. It acts equivalently to format.</p>
<p>It’s also possible to define the unit for the various format placeholders. As /proc/meminfo returns the memory in kB they will be converted to the given unit. If no unit is given or the auto option is used, the conversion will select the maximum possible unit.</p>
<p>As the converted format placeholder will be a decimal number, the number of decimals can be configured via the decimals option. If no such option is given the converted format placeholder will have one decimal.</p>
<p>As Linux' meminfo doesn’t expose the overall memory in use, there are multiple methods to distinguish the actually used memory.</p>
<p><b>Example memory_used_method</b>: memavailable (&quot;total memory&quot; - &quot;MemAvailable&quot;, matches free command)</p>
<p><b>Example memory_used_method</b>: classical (&quot;total memory&quot; - &quot;free&quot; - &quot;buffers&quot; - &quot;cache&quot;, matches gnome system monitor)</p>
<p><b>Example order</b>: memory</p>
<p><b>Example format</b>: %free %available (%used) / %total</p>
<p><b>Example format</b>: %percentage_used used, %percentage_free free, %percentage_shared shared</p>
<p><b>Example unit</b>: auto, Ki, Mi, Gi, Ti</p>
<p><b>Example decimals</b>: 0, 1, 2, 3</p>
<p><b>Example threshold_degraded</b>: 10%</p>
<p><b>Example threshold_critical</b>: 5%</p>
<p><b>Example format_degraded</b>: Memory LOW: %free</p> <h3>Load</h3>
<p>Gets the system load (number of processes waiting for CPU time in the last 1, 5 and 15 minutes). It is possible to define a max_threshold that will color the load value color_bad in case the load average of the last minute is getting higher than the configured threshold. Defaults to 5. The output format when above max_threshold can be customized with format_above_threshold.</p>
<p><b>Example order</b>: load</p>
<p><b>Example format</b>: %1min %5min %15min</p>
<p><b>Example max_threshold</b>: &quot;0.1&quot;</p>
<p><b>Example format_above_threshold</b>: Warning: %1min %5min %15min</p> <h3>Time</h3>
<p>Outputs the current time in the local timezone. To use a different timezone, you can set the TZ environment variable, or use the tztime module. See <a href="/docs/linux/man/3-strftime/">strftime</a>(3) for details on the format string.</p>
<p><b>Example order</b>: time</p>
<p><b>Example format</b>: %Y-%m-%d %H:%M:%S</p> <h3>TzTime</h3>
<p>Outputs the current time in the given timezone. If no timezone is given, local time will be used. See <a href="/docs/linux/man/3-strftime/">strftime</a>(3) for details on the format string. The system’s timezone database is usually installed in /usr/share/zoneinfo. Files below that path make for valid timezone strings, e.g. for /usr/share/zoneinfo/Europe/Berlin you can set timezone to Europe/Berlin in the tztime module. To override the locale settings of your environment, set the locale option. To display time only when the set timezone has different time from localtime, set hide_if_equals_localtime to true.</p>
<p><b>Example order</b>: tztime berlin</p>
<p><b>Example format</b>: %Y-%m-%d %H:%M:%S %Z</p>
<p><b>Example timezone</b>: Europe/Berlin</p>
<p><b>Example locale</b>: de_DE.UTF-8</p>
<p>If you would like to use markup in this section, there is a separate format_time option that is automatically escaped. Its output then replaces %time in the format string.</p>
<p><b>Example configuration (markup)</b>:</p>
 <pre>tztime berlin {
        format = &quot;&lt;span foreground='#ffffff'&gt;time:&lt;/span&gt; %time&quot;
        format_time = &quot;%H:%M %Z&quot;
        timezone = &quot;Europe/Berlin&quot;
        hide_if_equals_localtime = true
}</pre> <h3>DDate</h3>
<p>Outputs the current discordian date in user-specified format. See <a href="/docs/linux/man/1-ddate/">ddate</a>(1) for details on the format string. <b>Note</b>: Neither <b>%.</b> nor <b>%X</b> are implemented yet.</p>
<p><b>Example order</b>: ddate</p>
<p><b>Example format</b>: %{%a, %b %d%}, %Y%N - %H</p> <h3>Volume</h3>
<p>Outputs the volume of the specified mixer on the specified device. PulseAudio and ALSA (Linux only) are supported. If PulseAudio is absent, a simplified configuration can be used on FreeBSD and OpenBSD due to the lack of ALSA, the device and mixer options can be ignored on these systems. On these systems the OSS API is used instead to query /dev/mixer directly if mixer_idx is -1, otherwise /dev/mixer+mixer_idx+.</p>
<p>To get PulseAudio volume information, one must use the following format in the device line:</p>
 <pre>device = &quot;pulse&quot;</pre> <p>or</p>
 <pre>device = &quot;pulse:N&quot;</pre> <p>where N is the index or name of the PulseAudio sink. You can obtain the name of the sink with the following command:</p>
 <pre>$ pacmd list-sinks | grep name:
           name: &lt;alsa_output.pci-0000_00_14.2.analog-stereo&gt;</pre> <p>The name is what’s inside the angle brackets, not including them. If no sink is specified the default sink is used. If the device string is missing or is set to &quot;default&quot;, PulseAudio will be tried if detected and will fallback to ALSA (Linux) or OSS (FreeBSD/OpenBSD).</p>
<p><b>Example order</b>: volume master</p>
<p><b>Example format</b>: ♪ (%devicename): %volume</p>
<p><b>Example format_muted</b>: ♪ (%devicename): 0%%</p>
<p><b>Example configuration</b>:</p>
 <pre>volume master {
        format = &quot;♪: %volume&quot;
        format_muted = &quot;♪: muted (%volume)&quot;
        device = &quot;default&quot;
        mixer = &quot;Master&quot;
        mixer_idx = 0
}</pre> <p><b>Example configuration (PulseAudio)</b>:</p>
 <pre>volume master {
        format = &quot;♪: %volume&quot;
        format_muted = &quot;♪: muted (%volume)&quot;
        device = &quot;pulse:1&quot;
}</pre>  <pre>volume master {
        format = &quot;♪: %volume&quot;
        format_muted = &quot;♪: muted (%volume)&quot;
        device = &quot;pulse:alsa_output.pci-0000_00_14.2.analog-stereo&quot;
}</pre> <h3>File Contents</h3>
<p>Outputs the contents of the specified file. You can use this to check contents of files on your system, for example /proc/uptime. By default the function only reads the first 254 characters of the file, if you want to override this set the Max_characters option. It will never read beyond the first 4095 characters. If the file is not found &quot;no file&quot; will be printed, if the file can’t be read &quot;error read&quot; will be printed.</p>
<p><b>Example order</b>: read_file UPTIME</p>
<p><b>Example format</b>: &quot;%title: %content&quot;</p>
<p><b>Example format_bad</b>: &quot;%title - %errno: %error&quot;</p>
<p><b>Example path</b>: &quot;/proc/uptime&quot;</p>
<p><b>Example Max_characters</b>: 255</p> <h2>UNIVERSAL MODULE OPTIONS</h2>
<p>When using the i3bar output format, there are a few additional options that can be used with all modules to customize their appearance:</p>
<p>align</p>
<p>The alignment policy to use when the minimum width (see below) is not reached. Either center (default), right or left.</p>
<p>min_width</p>
<p>The minimum width (in pixels) the module should occupy. If the module takes less space than the specified size, the block will be padded to the left and/or the right side, according to the defined alignment policy. This is useful when you want to prevent the whole status line from shifting when values take more or less space between each iteration. The option can also be a string. In this case, the width of the given text determines the minimum width of the block. This is useful when you want to set a sensible minimum width regardless of which font you are using, and at what particular size. Please note that a number enclosed with quotes will still be treated as a number.</p>
<p>separator</p>
<p>A boolean value which specifies whether a separator line should be drawn after this block. The default is true, meaning the separator line will be drawn. Note that if you disable the separator line, there will still be a gap after the block, unless you also use separator_block_width.</p>
<p>separator_block_width</p>
<p>The amount of pixels to leave blank after the block. In the middle of this gap, a separator symbol will be drawn unless separator is disabled. This is why the specified width should leave enough space for the separator symbol.</p>
<p><b>Example configuration</b>:</p>
 <pre>disk &quot;/&quot; {
    format = &quot;%avail&quot;
    align = &quot;left&quot;
    min_width = 100
    separator = false
    separator_block_width = 1
}</pre> <h2>USING I3STATUS WITH DZEN2</h2>
<p>After installing dzen2, you can directly use it with i3status. Just ensure that output_format is set to dzen2. <b>Note</b>: min_width is not supported.</p>
<p><b>Example for usage of i3status with dzen2</b>:</p>
 <pre>i3status | dzen2 -fg white -ta r -w 1280 \
-fn &quot;-misc-fixed-medium-r-normal--13-120-75-75-C-70-iso8859-1&quot;</pre> <h2>USING I3STATUS WITH XMOBAR</h2>
<p>To get xmobar to start, you might need to copy the default configuration file to ~/.xmobarrc. Also, ensure that the output_format option for i3status is set to xmobar. <b>Note</b>: min_width is not supported.</p>
<p><b>Example for usage of i3status with xmobar</b>:</p>
 <pre>i3status | xmobar -o -t &quot;%StdinReader%&quot; -c &quot;[Run StdinReader]&quot;</pre> <h2>WHAT ABOUT CPU FREQUENCY?</h2>
<p>While talking about specific things, please understand this section as a general explanation why your favorite information is not included in i3status.</p>
<p>Let’s talk about CPU frequency specifically. Many people don’t understand how frequency scaling works precisely. The generally recommended CPU frequency governor (&quot;ondemand&quot;) changes the CPU frequency far more often than i3status could display it. The display number is therefore often incorrect and doesn’t tell you anything useful either.</p>
<p>In general, i3status wants to display things which you would look at occasionally anyways, like the current date/time, whether you are connected to a WiFi network or not, and if you have enough disk space to fit that 4.3 GiB download.</p>
<p>However, if you need to look at some kind of information more than once in a while, you are probably better off with a script doing that, which pops up. After all, the point of computers is not to burden you with additional boring tasks like repeatedly checking a number.</p> <h2>EXTERNAL SCRIPTS/PROGRAMS WITH I3STATUS</h2>
<p>In i3status, we don’t want to implement process management again. Therefore, there is no module to run arbitrary scripts or commands. Instead, you should use your shell, for example like this:</p>
<p><b>Example for prepending the i3status output</b>:</p>
 <pre>#!/bin/sh
# shell script to prepend i3status with more stuff
i3status | while :
do
        read line
        echo &quot;mystuff | $line&quot; || exit 1
done</pre> <p>Put that in some script, say .bin/my_i3status.sh and execute that instead of i3status.</p>
<p>Note that if you want to use the JSON output format (with colors in i3bar), you need to use a slightly more complex wrapper script. There are examples in the contrib/ folder, see <b>https://github.com/i3/i3status/tree/master/contrib</b></p> <h2>SIGNALS</h2>
<p>When receiving SIGUSR1, i3status’s nanosleep() will be interrupted and thus you will force an update. You can use killall -USR1 i3status to force an update after changing the system volume, for example.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-strftime/">strftime</a>(3), <a href="/docs/linux/man/1-date/">date</a>(1), <a href="/docs/linux/man/3-glob/">glob</a>(3), <a href="/docs/linux/man/1-dzen2/">dzen2</a>(1), xmobar(1)</p> <h2>AUTHORS</h2>
<p>Michael Stapelberg and contributors</p>
<p>Thorsten Toepper</p>
<p>Baptiste Daroussin</p>
<p>Axel Wagner</p>
<p>Fernando Tarlá Cardoso Lemos</p>
