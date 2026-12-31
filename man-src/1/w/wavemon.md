---

title: "wavemon(1)"
name: "wavemon"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wavemon/"
description: "wavemon – a wireless network monitor"
---

<p>wavemon – a wireless network monitor</p> <h2>SYNOPSIS</h2>
<pre><code>wavemon [-h] [-i ifname ] [-g] [-v]</code></pre><h2>DESCRIPTION</h2>
<p><i>wavemon</i> is a ncurses-based monitoring application for wireless network devices. It plots levels in real-time as well as showing wireless and network related device information.</p>
<p>The <i>wavemon</i> interface splits into different &quot;screens&quot;. Each screen presents information in a specific manner. For example, the &quot;info&quot; screen shows current levels as bargraphs, whereas the &quot;level&quot; screen represents the same levels as a moving histogram.</p>
<p>On startup, you'll see (depending on configuration) one of the different monitor screens. At the bottom, you'll find a <i>menu-bar</i> listing the screens and their activating keys. Each screen is activated by either the corresponding function key (F1..10), its numeric shortcut (1..0), or the underlined shortcut letter of the screen name. The following <i>screens</i> can be selected:</p>
<dl> 
<dt><b>Info (F1 or 'i')</b></dt> 
<dd>This is the most comprehensive screen. It displays a condensed overview of wireless-specific parameters and network statistics, as well as bar graphs. The layout is arranged into several sub-sections. <p>The <b>Interface</b> section at the top shows information about the monitoring interface, including interface name, type, ESSID, and available encryption formats.</p> <p>Below, in the <b>Levels</b> section, you can see up to four bargraphs showing (1) relative signal quality and (2) signal level in dBm. If the wireless driver also supports noise level information, additionally (3) noise level in dBm and (4) Signal-Noise-Ratio (SNR) in dB are shown. The colour of the signal level bargraph changes from red to yellow and green at fixed levels. If thresholds have been set, two arrows on the signal level graph will show the positions of the current thresholds.</p> <p>The <b>Statistics</b> section displays packet and byte counters and a few other packet-related statistics.</p> <p>The subsequent <b>Info</b> subsection lists the current operational mode and configuration of the wireless interface. What parameters are actually shown depends on the capabilities and selected mode of your network device.</p> <p>Lastly, the <b>Network</b> section shows network-level parameters. The MAC-address is resolved from <b><a href="/docs/linux/man/5-ethers/">ethers</a></b>(5). The IPv4 address is shown in CIDR notation (RFC 4632 <i>address</i><b>/</b><i>prefix_len</i> format). Since often those two values also determine the broadcast address (last 32 - <i>prefix_len</i> bits set to 1), that address is shown only if it does not derive from the interface address and prefix length. Likewise, the interface MTU is shown only if it differs from the default Ethernet MTU of 1500 bytes.</p> </dd> 
<dt><b>Level histogram (F2 or 'l')</b></dt> 
<dd>This is a full-screen histogram plot showing the evolution of the signal level over time. The screen is partitioned into a grid, with dBm levels shown in green at the right hand side.</dd> 
<dt><b>Scan window (F3 or 's')</b></dt> 
<dd>A periodically updated network scan, showing access points and other wireless clients. It is sorted depending on <i>sort_order</i> and <i>sort_ascending</i>, see <b><a href="/docs/linux/man/5-wavemonrc/">wavemonrc</a></b>(5). Each entry starts with the ESSID, followed by the colour-coded MAC address and the signal/channel information. A green/red MAC address indicates an (un-)encrypted access point, the colour changes to yellow for non-access points (in this case the mode is shown at the end of the line). The uncoloured information following the MAC address lists relative and absolute signal strengths, channel, frequency, and station-specific information. The station-specific information includes the station type (ESS for Access Point, IBSS for Ad-Hoc network), station count and channel utilisation. <p>A status line at the bottom informs about the current sort order and a few statistics, such as most (least) crowded channels (least crowded channels are listed when sorting by descending channel).</p> <p>The <i>sort_order</i> can also directly be changed via these keyboard shortcuts: <i>a</i>scending, <i>d</i>escending; by <i>e</i>ssid, <i>s</i>ignal, <i>c</i>hannel (<i>C</i> also with signal), <i>m</i>ac address, or by <i>o</i>pen access (<i>O</i> also with signal).</p> <p>Please note that sorting order changes at the time new data comes in, not when the setting is activated.</p> <p>You can <i>filter</i> the bands via these keyboard shortcuts: <i>2</i> (2.4GHz only), <i>5</i> (5GHz only), and <i>b</i> (both bands). Hidden ESSIDs can be excluded from display via the <i>h</i> shortcut.</p>  </dd> 
<dt><b>Preferences (F7 or 'p')</b></dt> 
<dd>This screen allows you to change all program options such as interface and level scale parameters, and to save the new settings to the configuration file. Select a parameter with &lt;up&gt; and &lt;down&gt;, then change the value with &lt;left&gt; and &lt;right&gt;. Please refer to <b><a href="/docs/linux/man/5-wavemonrc/">wavemonrc</a></b>(5) for an in-depth description of applicable settings.</dd> 
<dt><b>Help (F8 or 'h')</b></dt> 
<dd>This page might show an online-help.</dd> 
<dt><b>About (F9 or 'a')</b></dt> 
<dd>Release information and contact URLs.</dd> 
<dt><b>Quit (F10 or 'q')</b></dt> 
<dd>Exit <i>wavemon</i>.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i </b><i>interface</i></dt> 
<dd>override autodetection and use the specified <i>interface</i>.</dd> 
<dt><b>-g</b></dt> 
<dd>check screen <i>geometry</i>: a minimum size is required for proper display; this flag adds a check to ensure it is sufficiently large. Enable this if window does not display properly.</dd> 
<dt><b>-h</b></dt> 
<dd>print help and exit.</dd> 
<dt><b>-v</b></dt> 
<dd>print version information and exit.</dd>
</dl> <h2>Troubleshooting</h2>
<ul> <li><i>wavemon</i> will exit with <b>'no supported wireless interfaces found'</b> if no usable wireless interfaces were detected. Check if your wireless interface is otherwise usable, using e.g. <b><a href="/docs/linux/man/8-iw/">iw</a></b>(8). If your interface is not listed, causes can be a missing (or not loaded) kernel module; or missing firmware, which some cards need to operate.  </li> <li>Some operations, such as displaying encryption information or performing scans, require <b>CAP_NET_ADMIN</b> privileges (see <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)). For non-root users, these can be enabled by installing <i>wavemon</i> setuid-root.  </li> <li>Running <i>wavemon</i> inside <b><a href="/docs/linux/man/1-screen/">screen</a></b>(1) may cause garbled output on certain locales. This can be fixed calling screen like this: <pre>$ LC_ALL=C screen
    </pre> </li>
</ul> <h2>FILES</h2>
<dl> 
<dt>$XDG_CONFIG_HOME/wavemon/wavemonrc</dt> 
<dd>The local per-user configuration file.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Jan Morgenstern &lt;jan@jm-music.de&gt;.</p> <h2>REPORTING BUGS</h2>
<p>Open an issue on <i>https://github.com/uoaerg/wavemon/issues</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-wavemonrc/">wavemonrc</a></b>(5), <b><a href="/docs/linux/man/5-ethers/">ethers</a></b>(5), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7), <b><a href="/docs/linux/man/8-iw/">iw</a></b>(8), <b><a href="/docs/linux/man/1-locale/">locale</a></b>(1)</p>
