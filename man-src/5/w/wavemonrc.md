---
title: "wavemonrc(5)"
name: "wavemonrc"
section: "5"
letter: "w"
url: "/docs/linux/man/5-wavemonrc/"
description: "$XDG_CONFIG_HOME/wavemon/wavemonrc – wavemon configuration file"
---

<p>$XDG_CONFIG_HOME/wavemon/wavemonrc – wavemon configuration file</p> <h2>DESCRIPTION</h2>
<p><i>wavemonrc</i> is the per-user configuration file for <b><a href="/docs/linux/man/1-wavemon/">wavemon</a></b>(1). This page describes its individual configuration options. Each corresponds to a configuration item of the <i>Preferences</i> screen (F7 key), whose on-screen name is shown in parentheses.</p>
<p><b>interface = &lt;ifname&gt;</b></p>
<p>(Interface)</p><p>Selects the wireless interface to use.</p>
<p><b>cisco_mac = (on|off)</b></p>
<p>(Cisco-style MAC addresses)</p><p>If enabled, display MAC addresses using lower-case hex digits separated by dots rather than colons.</p>
<p><b>scan_filter_band = (2.4ghz|5ghz|both)</b></p>
<p>(Scan band selection)</p><p>Filter bands in the scan window: <i>2.4ghz</i> (2.4GHz only), <i>5ghz</i> (5GHz only), or <i>both</i> (show both bands).</p>
<p><b>scan_hidden_essids = (on|off)</b></p>
<p>(Scan hidden ESSIDs)</p><p>Whether the scan window should include hidden ESSIDs.</p>
<p><b>sort_order = (channel|essid|mac|signal|open|chan/sig|open/sig)</b></p>
<p>(Scan sort type)</p><p>Determines the ordering used in the scan window: <i>channel</i> sorts by channel number, <i>essid</i> by access point name, <i>mac</i> by MAC address, <i>signal</i> by signal strength, and <i>open</i> by openness. The combined variants <i>chan/sig</i> and <i>open/sig</i> sort first by channel/openness and then by signal strength. It also affects the status line at the bottom: normally the most crowded channels are listed, sorting by <i>channel</i> in descending order switches to least crowded ones instead.</p>
<p><b>sort_ascending = (on|off)</b></p>
<p>(Scan sort direction)</p><p>Sets the direction of the <i>sort_order</i>: ascending (on) or descending (off).</p>
<p><b>stat_updates = &lt;n&gt;</b></p>
<p>(Statistics updates)</p><p>Time interval for polling new statistics (including scan refresh). Range: 10..4000ms.</p>
<p><b>lhist_slot_size = &lt;n&gt;</b></p>
<p>(Histogram update cycles)</p><p>Number of samples used per each histogram slot. For example, if the stat_updates interval is 500ms and the histogram slot size is 4, the histogram is moved one slot further every 2 seconds. Range: 1..64.</p>
<p><b>meter_smoothness = &lt;n&gt;</b></p>
<p>(Level meter smoothness)</p><p>Determines the responsiveness of level meters, tracking the moving average rather than following each new sample. The given value specifies the percentage of the history (the 'inertia') of preceding samples. A value of 0 disables this option. Range: 0..99%.</p>
<p><b>info_updates = &lt;n&gt;</b></p>
<p>(Dynamic info updates)</p><p>Sets refresh rate for dynamic device parameters (e.g. bitrate) and the refresh interval for the Scan window (F3). Range: 1..60s.</p>
<p><b>override_auto_scale = (on|off)</b></p>
<p>(Override scale autodetect)</p><p>Override the auto-scaling of the bar graphs and histogram, allowing you to set your own scales.</p>
<p><b>min_signal_level, max_signal_level = &lt;n&gt;</b></p>
<p>(Minimum signal level, Maximum signal level)</p><p>Set the left and right boundaries of the signal level scales. Ranges: -100..-39 (minimum) and -40..-10dBm (maximum).</p>
<p><b>transparent_bg = (on|off)</b></p>
<p>(Use a transparent background)</p><p>Use a transparent background instead of black. This is enabled by default and can only be turned off via the startup file.</p>
<p><b>startup_screen = (info|histogram|scan window)</b></p>
<p>(Startup screen)</p><p>Which of the screens appears at program startup.</p> <h2>AUTHOR</h2>
<p>Written by Jan Morgenstern &lt;jan@jm-music.de&gt;.</p> <h2>REPORTING BUGS</h2>
<p>Open an issue on <i>https://github.com/uoaerg/wavemon/issues</i>.</p>
