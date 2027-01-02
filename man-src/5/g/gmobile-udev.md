---
title: "gmobile.udev(5)"
name: "gmobile-udev"
section: "5"
letter: "g"
url: "/docs/linux/man/5-gmobile-udev/"
description: "gmobile.udev – Device configuration for gmobile"
---

<p>gmobile.udev - Device configuration for gmobile</p> <h2>DESCRIPTION</h2>
<p><b>gmobile</b> allows one to configure certain aspects through udev's hwdb &lt;https://www.freedesktop.org/software/systemd/man/hwdb.html&gt;</p>
<p>The following properties are supported:</p> <h2>WAKEUP KEYS</h2>
<p>An input device's wakeup keys specify which keys unblank the screen of an idle device. By default all keys are wakeup keys. The default can be changed on a per keyboard level via</p> 
<pre>GM_WAKEUP_KEY_DEFAULT=0
</pre>
<p>The behaviour of individual keys can be changed by giving their keycodes e.g.</p> 
<pre>GM_WAKEUP_KEY_&lt;keycode&gt;=[0|1]
</pre>
<p>The keycode is the linux event code.</p>
<p>Note that gmobile merely provides that information. The Wayland compositor is responsible for applying it.</p>
<p>For details on how to add these properties to hwdb see below.</p> <h2>TORCH BRIGHTNESS</h2>
<p>A LED that is uses as camera flash can also be used as torch. The minimum torch brightness should still be visible to the user to avoid battery drain. This is usually the case at level <b>1</b>. The <b>GM_TORCH_MIN_BRIGHTNESS</b> allows to override this value.</p> 
<pre>GM_TORCH_MIN_BRIGHTNESS=10
</pre>
<p>Note that gmobile merely provides that information. The applications using the flash as torch is responsible for applying it.</p>
<p>For details on how to add these properties to hwdb see below.</p> <h2>CONFIGURING HWDB</h2>
<p>The hwdb contains a set of match rules that assign udev properties that become available when the device is connected. This section only describes the hwdb in relation to gmobile, it is not full documentation on how the hwdb works. For that please see the <b><a href="/docs/linux/man/7-hwdb/">hwdb</a>(7)</b> man page.</p>
<p>gmobile's use of the hwdb is limited to properties systemd and custom rules files (where available) provide.</p> <h3>Querying the hwdb</h3>
<p>gmobile currently only uses device nodes in the form of <b>/dev/input/eventX</b> where X is the number of the specific device. Running <b>libinput debug-events</b> lists all devices currently available to libinput and their event node name:</p> 
<pre>$&gt; sudo libinput debug-events
-event0   DEVICE_ADDED            gpio-keys                         seat0 default group1  cap:k
-event2   DEVICE_ADDED            30370000.snvs:snvs-powerkey       seat0 default group2  cap:k
-event3   DEVICE_ADDED            generic ft5x06 (f0)               seat0 default group3  cap:t ntouches 10 calib
...
</pre>
<p>Note the event node name for your device and translate it into a syspath in the form of <b>/sys/class/input/eventX</b>. This path can be supplied to <b>udevadm</b> <b>info</b></p> 
<pre>$&gt; udevadm info -p /sys/class/input/event0/
P: /devices/platform/gpio-keys/input/input0/event0
M: event0
R: 0
U: input
D: c 13:64
N: input/event0
L: 0
S: input/by-path/platform-gpio-keys-event
E: DEVPATH=/devices/platform/gpio-keys/input/input0/event0
E: SUBSYSTEM=input
E: DEVNAME=/dev/input/event0
E: MAJOR=13
E: MINOR=64
E: USEC_INITIALIZED=5327886
E: ID_INPUT=1
E: ID_INPUT_KEY=1
E: ID_PATH=platform-gpio-keys
E: ID_PATH_TAG=platform-gpio-keys
E: GM_WAKEUP_KEY_114=0
E: GM_WAKEUP_KEY_115=0
…
</pre>
<p>Lines starting with <b>E:</b> are udev properties available to applications. Properties added by gmobile all have a <i>GM_</i> prefix. They are only present if a hwdb entry matches.</p> <h3>Reloading the hwdb</h3>
<p>The actual hwdb is stored in a binary file on-disk and must be updated manually whenever a <b>.hwdb</b> file changes. This is required both when a user manually edits the <b>.hwdb</b> file or when gmobile ships an updated set of entries.</p>
<p>To update the binary file on-disk, run:</p> 
<pre>sudo systemd-hwdb update
</pre>
<p>Then, to trigger a reload of all properties on your device, run:</p> 
<pre>sudo udevadm trigger /sys/class/input/eventX
</pre>
<p>Then check with <b>udevadm info</b> whether the properties were updated, see <i>Querying the hwdb</i>. If a new property does not appear on the device, use <b>udevadm</b> <b>test</b> to check for error messages by udev and the hwdb (e.g. syntax errors in the udev rules files).</p> 
<pre>sudo udevadm test /sys/class/input/eventX
</pre>
<h3>Modifying the hwdb</h3>
<p>This section applies to users that need to add, change, or remove a hwdb entry for their device. Note that <b>the hwdb is not part of the public API</b> <b>and may change at any time</b>. Once a device has been made to work, the change must be submitted to the gmobile repository &lt;https://gitlab.gnome.org/World/Phosh/gmobile&gt;.</p>
<p>hwdb entries are only applied if a udev rules calls out to the hwdb with the right match format. gmobile ships with a set of rules to query the hwdb, the different rules are reflected by their prefix. Again, <b>this is not part</b> <b>of the public API</b>. gmobile's matches are composed of a literal &quot;gmobile&quot;, then either the device name (prefixed with <i>name:</i>) followed by the machine's first device tree compatible (prefixed with <i>dt:</i>) or dmi modalias. For example:</p> 
<pre>gmobile:name:gpio-keys:dt:purism,librem5*
</pre>
<p>The device name is available in the device's <i>/sys/class/input/eventX/device/name</i> while the device tree compatible is available in <i>/sys/firmware/devicetree/base/compatible</i>.</p>
<p>The hwdb match string is the first portion of the hwdb entry. The second portion is the property to set. Each hwdb entry may match on multiple devices and may apply multiple properties. For example:</p> 
<pre>gmobile:name:gpio-keys:dt:purism,librem5*
  GM_WAKEUP_KEY_114=0
  GM_WAKEUP_KEY_115=0
</pre>
<p>In the example above the matching gpio-keys device will have both properties applied.</p>
<p>The hwdb does not allow removing properties. Where a property must be unset, it should be set to 0.</p>
<p>For testing any user-specific hwdb entries should be placed in a file <i>/etc/udev/hwdb.d/99-gmobile.hwdb</i> but please make sure to submit them upstream as the hwdb format might change without notice.</p> <h2>See also</h2>
<p><b><a href="/docs/linux/man/7-hwdb/">hwdb</a>(7)</b> <b><a href="/docs/linux/man/8-systemd-hwdb/">systemd-hwdb</a>(8)</b> <b>phoc(1)</b> <b>phosh(1)</b></p>
