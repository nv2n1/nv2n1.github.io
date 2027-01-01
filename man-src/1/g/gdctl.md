---
title: "gdctl(1)"
name: "gdctl"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdctl/"
description: "gdctl – GNOME Display Controller"
---

<p>gdctl - GNOME Display Controller</p> <h2>SYNOPSIS</h2>
<pre><code>gdctl [-h] COMMAND ...</code></pre><h2>DESCRIPTION</h2>
<p>gdctl provides means to show the active monitor configuration, and set new monitor configuration using command line arguments.</p>
<p>It requires a compositor that supports the <b>org.gnome.Mutter.DisplayConfig</b> D-Bus API, such as GNOME Shell.</p> <h2>COMMANDS</h2>
<p><b>show</b></p> <p>Show the current display configuration</p><p><b>set</b></p> <p>Set a new display configuration</p><p><b>pref</b></p> <p>Set display related preferences.</p><h2>SHOW OPTIONS</h2>
<p><b>--help</b>, <b>-h</b></p> <p>Show a help message and exit.</p><p><b>--modes</b>, <b>-m</b></p> <p>List available monitor modes.</p><p><b>--properties</b>, <b>-p</b></p> <p>List properties.</p><p><b>--verbose</b>, <b>-v</b></p> <p>Display all available information (equivalent to <b>--modes --properties</b>).</p><h2>SET OPTIONS</h2>
<p><b>--help</b>, <b>-h</b></p> <p>Show a help message and exit.</p><p><b>--persistent</b>, <b>-P</b></p> <p>Store applied configuration on persistent storage and restore when applicable.</p><p><b>--verbose</b>, <b>-v</b></p> <p>Print configuration to standard out before applying it.</p><p><b>--verify</b>, <b>-V</b></p> <p>Only verify, without applying, the configuration.</p><p><b>--layout-mode LAYOUT-MODE</b>, <b>-l</b></p> <p>Specify the layout mode the configuration should use. Either <b>logical</b>, or <b>physical</b>.</p><p><b>--logical-monitor</b>, <b>-L</b></p> <p>Add and configure a logical monitor. See LOGICAL MONITOR OPTIONS.</p><p><b>--for-lease-monitor CONNECTOR</b>, <b>-e CONNECTOR</b></p> <p>Set a monitor, that is not part of any logical monitor, available for lease.</p><h2>LOGICAL MONITOR OPTIONS</h2>
<p><b>--monitor CONNECTOR</b>, <b>-M CONNECTOR</b></p> <p>Add a monitor to the currently configured logical monitor. All monitors within the same logical monitor must have the same monitor resolution.</p><p><b>--primary</b>, <b>-p</b></p> <p>Mark currently configured logical monitor as primary.</p><p><b>--scale SCALE</b>, <b>-s SCALE</b></p> <p>Scale monitors within the currently configured logical monitor with <b>SCALE</b>. Must be a scale supported by all monitors and their configured modes.</p><p><b>--transform TRANSFORM</b>, <b>-t TRANSFORM</b></p> <p>Transform monitors within the currently configured logical monitor using <b>TRANSFORM</b>. Possible transforms are <b>normal</b>, <b>90</b>, <b>180</b>, <b>270</b>, <b>flipped</b>, <b>flipped-90</b>, <b>flipped-270</b> and <b>flipped-180</b>.</p><p><b>--x X</b>, <b>-x X</b></p> <p>Set the X position of the currently configured logical monitor.</p><p><b>--y Y</b>, <b>-y Y</b> Y position</p> <p>Set the Y position of the currently configured logical monitor.</p><p><b>--right-of CONNECTOR</b></p> <p>Place the logical monitor to the right of the logical monitor <b>CONNECTOR</b> belongs to.</p><p><b>--left-of CONNECTOR</b> Place left of other monitor</p> <p>Place the logical monitor to the left of the logical monitor <b>CONNECTOR</b> belongs to.</p><p><b>--above CONNECTOR</b></p> <p>Place the logical monitor above the logical monitor <b>CONNECTOR</b> belongs to.</p><p><b>--below CONNECTOR</b></p> <p>Place the logical monitor below the logical monitor <b>CONNECTOR</b> belongs to.</p><h2>MONITOR OPTIONS</h2>
<p><b>--mode MODE</b>, <b>-m MODE</b></p> <p>Set the mode of the monitor.</p><p><b>--color-mode COLOR-MODE</b>, <b>-c COLOR-MODE</b></p> <p>Set the color mode of the monitor. Available color modes are <b>default</b>, <b>sdr-native</b> and <b>bt2100</b>.</p><p><b>--rgb-range RGB-RANGE</b>, <b>-r RGB-RANGE</b></p> <p>Set the RGB quantization range of the monitor. Available ranges are <b>auto</b>, <b>full</b> and <b>limited</b> (16:235).</p><h2>PREFS OPTIONS</h2>
<p><b>--monitor CONNECTOR</b>, <b>-M CONNECTOR</b></p> <p>Change monitor preferences. See MONITOR PREFS OPTIONS.</p><h2>MONITOR PREFS OPTIONS</h2>
<p><b>--luminance LUMINANCE</b>, <b>-l LUMINANCE</b></p> <p>Set the luminance of the monitor for the current color mode.</p><p><b>--reset-luminance</b></p> <p>Reset the luminance of the monitor for the current color mode to its default.</p><h2>EXAMPLES</h2>
<p>Mirror DP-1 and eDP-1, and place DP-2, transformed by 270 degrees, to the right of the two mirrored monitors.</p> 
<pre>gdctl set --logical-monitor
          --primary
          --monitor DP-1
          --monitor eDP-1
          --logical-monitor
          --monitor DP-2
          --right-of DP-1
          --transform 270
</pre>
<p>Set eDP-1 and DP-2 as available for lease.</p> 
<pre>gdctl set --logical-monitor
          --primary
          --monitor DP-1
          --for-lease-monitor eDP-1
          --for-lease-monitor DP-2
</pre>
<h2>BUGS</h2>
<p>The bug tracker can be reached by visiting the website &lt;https://gitlab.gnome.org/GNOME/mutter/-/issues&gt;. Before sending a bug report, please verify that you have the latest version of gnome-shell. Many bugs (major and minor) are fixed at each release, and if yours is out of date, the problem may already have been solved.</p> <h2>ADDITIONAL INFORMATION</h2>
<p>For further information, visit the website &lt;https://gitlab.gnome.org/GNOME/mutter/-/blob/main/README.md&gt;.</p>
