---
title: "superio(4)"
name: "superio"
section: "4"
letter: "s"
url: "/docs/linux/man/4-superio/"
description: "superio – Super I/O controller and bus driver"
---

<p><code>superio</code> – Super I/O controller and bus driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device superio</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>superio_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>Super I/O is an I/O controller that combines various low-bandwidth devices that can be functionally unrelated otherwise. A typical Super I/O can contain devices such as</p>
<ul> <li>a floppy disk controller</li> <li>a parallel port</li> <li>a serial port</li> <li>a PS/2 mouse and keyboard controller</li> <li>a hardware monitoring controller</li> <li>a watchdog timer</li> <li>a controller for general purpose input-output</li>
</ul>
<p>The <code>superio</code> driver provides support for devices residing in the Super I/O controller that can only be accessed or discovered using the controller's interface. Some of the Super I/O devices have standardized interfaces. Such devices either use well-known legacy resources or they are advertised via ACPI or both. They can be configured either using ISA bus hints or they are auto-configured by acpi(4). The <code>superio</code> driver is not designed to interact with that kind of devices. They can be handled by their respective drivers without any knowledge of the Super I/O specifics. For instance, fdc(4) provides access to the floppy disk controller.</p>
<p>There are other Super I/O devices that do not have any standardized interface. Drivers for those devices can be written using facilities of the <code>superio</code> driver.</p>
<p>The driver itself attaches to the ISA bus as all supported controllers are accessed via LPC I/O ports.</p>
<p>The <code>superio</code> driver is unusual as it is both a controller driver for a variety of Super I/O controllers and a bus driver for supported devices in those controllers.</p> <h2>HARDWARE</h2>
<p>The <code>superio</code> driver supports a multitude of Super I/O controllers produced by Nuvoton, formerly known as Winbond, and ITE.</p> <h2>SEE ALSO</h2>
<p>superio(9)</p> <h2>HISTORY</h2>
<p>The <code>superio</code> driver was written by Andriy Gapon &lt;<a href="mailto:avg@FreeBSD.org">avg@FreeBSD.org</a>&gt;.</p>
