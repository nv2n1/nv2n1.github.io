---

title: "libinput-list-devices(1)"
name: "libinput-list-devices"
section: "1"
letter: "l"
url: "/docs/linux/man/1-libinput-list-devices/"
description: "libinput-list-devices – list local devices as recognized by libinput and default values of their configuration"
---

<p>libinput-list-devices – list local devices as recognized by libinput and default values of their configuration</p> <h2>SYNOPSIS</h2>
<p>libinput list-devices [--help]</p><p>libinput list-devices /dev/input/event0 [/dev/input/event1...]</p><h2>DESCRIPTION</h2>
<p>The <b>libinput list-devices</b> tool creates a libinput context on the default seat &quot;seat0&quot; and lists devices recognized by libinput. Each device shows available configurations the respective default configuration setting.</p>
<p>For options that allow more settings than &quot;enabled/disabled&quot;, all available ones are listed. The default setting is prefixed by an asterisk (*).</p>
<p>If one or more event node paths are given, only those devices are listed. By default all devices recognized by libinput are listed.</p>
<p>This tool usually needs to be run as root to have access to the /dev/input/eventX nodes.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print help</dd> 
<dt><b>--verbose</b></dt> 
<dd>Use verbose output</dd>
</dl> <h2>NOTES</h2>
<p>libinput-list-devices only lists available configuration options for a feature. In some cases a device may support a specific feature but does not expose configuration for it, e.g. when using the device without that particular feature does not make sense. A lack of a configuration option thus does not necessarily mean that this feature does not work.</p>
<p>A device may be recognized by libinput but not handled by the X.Org libinput driver or the Wayland compositor.</p>
<p>An <a href="/docs/linux/man/5-xorg-conf/">xorg.conf</a>(5) configuration entry or Wayland compositor setting may have changed configurations on a device. The <b>libinput list-devices</b> tool only shows the device's default configuration, not the current configuration.</p> <h2>LIBINPUT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-libinput/">libinput</a>(1)</b> suite</p>
