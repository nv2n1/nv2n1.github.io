---
title: "devctl(4)"
name: "devctl"
section: "4"
letter: "d"
url: "/docs/linux/man/4-devctl/"
description: "devctl – device event reporting and device control interface"
---

<p><code>devctl</code> – device event reporting and device control interface</p> <h2>DESCRIPTION</h2>
<p>The <code>devctl</code> device is used to report device events from the kernel. Future versions will allow for some device control as well.</p> <h2>IMPLEMENTATION NOTES</h2>
<p>This design allows only one reader for /dev/devctl. This is not desirable in the long run, but will get a lot of hair out of this implementation. Maybe we should make this device a clonable device.</p>
<p>Also note: we specifically do not attach a device to the <var>device_t</var> tree to avoid potential chicken and egg problems. One could argue that all of this belongs to the root node. One could also further argue that the sysctl(3) interface that we have now might more properly be an <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) interface.</p>
<p><code>SIGIO</code> support is included in the driver. However, the author is not sure that the <code>SIGIO</code> support is done correctly. It was copied from a driver that had <code>SIGIO</code> support that likely has not been tested since FreeBSD 3.4 or FreeBSD 2.2.8!</p>
<p>The read channel for this device is used to report changes to userland in realtime. We return one record at a time. If you try to read this device a character at a time, you will lose the rest of the data. Listening programs are expected to cope.</p>
<p>The sysctl <var>hw.bus.devctl_queue</var> can be used to control queue length. It is set to 0 to disable <code>devctl</code> when no devd(8) is running.</p> <h2>PROTOCOL</h2>
<p>The <code>devctl</code> device uses an ASCII protocol. The driver returns one record at a time to its readers. Each record is terminated with a newline. The first character of the record is the event type.</p>

<table> <tr> <td><i>Type</i></td> <td>Description</td> </tr> <tr> <td>!</td> <td>A notify event, such as a link state change.</td> </tr> <tr> <td>+</td> <td>Device node in tree attached.</td> </tr> <tr> <td>-</td> <td>Device node in tree detached.</td> </tr> <tr> <td>?</td> <td>Unknown device detected.</td> </tr>
</table> <h3>Message Formats</h3>
<p>Except for the first character in the record, attach and detach messages have the same format.</p>

<p><var>T</var><var>dev</var> <code>at</code> <var>parent</var> <code>on</code> <var>location</var></p>

<table> <tr> <td><i>Part</i></td> <td>Description</td> </tr> <tr> <td><var>T</var></td> <td>+ or -</td> </tr> <tr> <td><var>dev</var></td> <td>The device name that was attached/detached.</td> </tr> <tr> <td><var>parent</var></td> <td>The device name of the parent bus that attached the device.</td> </tr> <tr> <td><var>location</var></td> <td>Bus specific location information.</td> </tr>
</table>
<p>The nomatch messages can be used to load devices driver. If you load a device driver, then one of two things can happen. If the device driver attaches to something, you will get a device attached message. If it does not, then nothing will happen.</p>
<p>The attach and detach messages arrive after the event. This means one cannot use the attach message to load an alternate driver. The attach message driver has already claimed this device. One cannot use the detach messages to flush data to the device. The device is already gone.</p> <h2>SEE ALSO</h2>
<p>devd(8)</p>
