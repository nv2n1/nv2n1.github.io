---
title: "tlp-stat(8)"
name: "tlp-stat"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tlp-stat/"
description: "tlp-stat – show power management settings"
---

<p>tlp-stat &#8211; show power management settings</p>
<h2>Synopsis</h2>
<p><code>tlp-stat </code><i>[option]</i> </p>
<h2>Description</h2>
<p>This command shows the configuration, affected power management settings and additional system info. </p>
<h2>Options</h2>
<dl>
<dt><code>-b, --battery</code></dt>
<dd>Show battery data. </dd>
<dt><code>-c, --config</code></dt>
<dd>Show configuration. </dd>
<dt><code>-d, --disk</code></dt>
<dd>Show disk data. </dd>
<dt><code>-e, --pcie</code></dt>
<dd>Show PCI(e) device data. </dd>
<dt><code>-p, --processor</code></dt>
<dd>Show processor data. </dd>
<dt><code>-r, --rfkill</code></dt>
<dd>Show radio device data. </dd>
<dt><code>-s, --system</code></dt>
<dd>Show system information. </dd>
<dt><code>-t, --temp</code></dt>
<dd>Show temperatures and fan speed. </dd>
<dt><code>-u, --usb</code></dt>
<dd>Show USB device data. </dd>
<dt><code>-w, --warn</code></dt>
<dd>Show warnings. </dd>
<dt><code>-P, --pev</code></dt>
<dd>Monitor power supply udev events. </dd>
<dt><code>-T, --trace</code></dt>
<dd>Show trace output. </dd>
<dt><code>-v, --verbose</code></dt>
<dd>Be more verbose. </dd>
</dl>
<h2>Files</h2>
<p><i>/etc/default/tlp</i></p>
<dl>
<dd>System configuration file containing all power management settings. </dd>
</dl>
<h2>See Also</h2>
<p><code><a href="/docs/linux/man/8-tlp/">tlp</a></code>(8). </p>
<h2>Author</h2>
<p>Thomas Koch &lt;linrunner at gmx.net&gt;</p>
