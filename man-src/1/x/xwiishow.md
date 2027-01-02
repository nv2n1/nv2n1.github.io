---
title: "xwiishow(1)"
name: "xwiishow"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xwiishow/"
description: "xwiishow – Test connected Wii Remote devices"
---

<p>xwiishow – Test connected Wii Remote devices</p>
 <h2>SYNOPSIS</h2>
<pre><code>xwiishow [-h]
xwiishow list
xwiishow &lt;num&gt;
xwiishow /sys/bus/hid/devices/&lt;device&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>xwiishow</b> tool, when called without arguments, shows a short usage information. If the <b>list</b> parameter is given, it lists all connected Wii Remotes. Each connected Wii Remote is given a number. If you pass this number to <b>xwiishow</b> then this device is opened and the UI shows a graphical representation of the device. Instead of passing this number you can also pass an absolute path to the device-root in the sysfs directory.</p>
<p>In the ncurses-based interface you can press 'q' to quit the application, 'r' to toggle the rumble motor and 'a' to toggle the accelerometer. See the xwiishow help text for a more comprehensive list of shortcuts.</p>
 <h2>EXAMPLES</h2>
<p><b>$ xwiishow list</b></p>
 <pre>No device path given. Listing devices:
  Found device: /sys/devices/pci0000:00/0000:00:1d.1/usb3/3-2/3-2:1.0/bluetooth/hci0/hci0:11/0005:057E:0306.0001
End of device list</pre> 
<p><b>$ xwiishow /sys/devices/pci0000:00/0000:00:1d.1/usb3/3-2/3-2:1.0/bluetooth/hci0/hci0:11/0005:057E:0306.0001</b> <br/> &lt;ncurses based interface&gt;</p>
 <h2>BUGS</h2>
<p>This tool is quite incomplete. It does not support all interfaces that are provided by the wiimote kernel driver. However, it provides enough functionality to test whether a Wii Remote is detected properly.</p>
<p>The tool reads the input devices directly so you might need root rights to properly access the Wii Remote.</p>
 <h2>AUTHOR</h2>
<p>David Herrmann &lt;dh.herrmann@googlemail.com&gt; <br/> The XWiimote Project: http://dvdhrm.github.io/xwiimote</p>
 <h2>SEE ALSO</h2>
<p><b>xwiimote</b>(7), <b>libxwiimote</b>(7),</p>
