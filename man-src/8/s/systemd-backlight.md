---

title: "systemd-backlight(8)"
name: "systemd-backlight"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-backlight/"
description: "systemd-backlight@.service, systemd-backlight – Load and save the display backlight brightness at boot and shutdown"
---

<p>systemd-backlight@.service, systemd-backlight – Load and save the display backlight brightness at boot and shutdown</p> <h2>SYNOPSIS</h2>
<p>systemd-backlight@.service</p><p>/usr/lib/systemd/systemd-backlight save [backlight|leds]:DEVICE</p><p>/usr/lib/systemd/systemd-backlight load [backlight|leds]:DEVICE</p><h2>DESCRIPTION</h2>
<p>systemd-backlight@.service is a service that restores the brightness of a display backlight or LED (e.g. keyboard backlight) device at early boot, and saves it at shutdown. The brightness is stored in /var/lib/systemd/backlight/.</p>
<p>On restoring brightness of a display backlight device, <b>systemd-backlight</b> reads <i>ID_BACKLIGHT_CLAMP</i> udev property, that takes a boolean value or a percentage (needs to be suffixed with &quot;%&quot;, e.g. &quot;30%&quot;). When a percentage is specified, the saved brightness is clamped to a value of at least 1 or the specified percentage of the maximum brightness, whichever is greater. When unset or set to true, the brightness is clamped in the same way with percentage 5%. When false, the saved brightness will not be clamped, and loaded as is.</p>
<p>On restoring brightness of a LED device, <b>systemd-backlight</b> reads <i>ID_LEDS_CLAMP</i> udev property, that also takes a boolean value or a percentage. When a percentage is specified, the saved brightness is clamped to the specified percentage of the maximum brightness. When set to true, the brightness is clamped in the same way with percentage 5%. When unset or set to false, the saved brightness will not be clamped, and loaded as is.</p> <h2>KERNEL COMMAND LINE</h2>
<p>systemd-backlight understands the following kernel command line parameter:</p>
<p><i>systemd.restore_state=</i></p>
<p>Takes a boolean argument. Defaults to &quot;1&quot;. If &quot;0&quot;, does not restore the backlight settings on boot. However, settings will still be stored on shutdown.</p><p>Added in version 209.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1)</p>
