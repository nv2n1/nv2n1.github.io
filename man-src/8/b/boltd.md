---
title: "boltd(8)"
name: "boltd"
section: "8"
letter: "b"
url: "/docs/linux/man/8-boltd/"
description: "boltd – thunderbolt device managing system daemon"
---

<p>boltd – thunderbolt device managing system daemon</p> <h2>SYNOPSIS</h2>
<pre><code>boltd [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>boltd is the thunderbolt device manager daemon. Its goal is to enable the secure and convenient use of thunderbolt devices by using the security features of modern thunderbolt controllers. It provides the org.freedesktop.bolt name on the system bus. boltd is autostarted via systemd/udev if a thunderbolt device is connected.</p>
<p>The thunderbolt I/O technology works by bridging PCIe between the controllers on each end of the connection, which in turn means that devices connected via Thunderbolt are ultimately connected via PCIe. Therefore thunderbolt can achieve very high connection speeds, fast enough to even drive external graphics cards. The downside is that it also makes certain attacks possible. To mitigate these security problems, the latest version — known as Thunderbolt 3 — supports different <b>security levels</b>:</p>
<p><b>none</b></p>
<p>No security. The behavior is identical to previous Thunderbolt versions.</p>
<p><b>dponly</b></p>
<p>No PCIe tunnels are created at all, but DisplayPort tunnels are allowed and will work.</p>
<p><b>user</b></p>
<p>Connected devices must be authorized by the user. Only then will the PCIe tunnels be activated.</p>
<p><b>secure</b></p>
<p>Basically the same as user mode, but additionally a key will be written to the device the first time the device is connected. This key will then be used to verify the identity of the connected device.</p>
<p><b>usbonly</b></p>
<p>One PCIe tunnel is created to a usb controller in a thunderbolt dock; no other downstream PCIe tunnels are authorized (needs 4.17 kernel and recent hardware).</p>
<p>The primary task of <b>boltd</b> is to authorize thunderbolt peripherals if the security level is either user or secure. It provides a D-Bus API to list devices, enroll them (authorize and store them in the local database) and forget them again (remove previously enrolled devices). It also emits signals if new devices are connected (or removed). During enrollment devices can be set to be automatically authorized as soon as they are connected. A command line tool, called <a href="/docs/linux/man/1-boltctl/">boltctl</a>(1), can be used to control the daemon and perform all the above mentioned tasks.</p>
<p>The pre-boot access control list (<b>BootACL</b>) feature is active when supported by the firmware and when <i>boltd</i> is running on a new enough Linux kernel (&gt;= 4.17). The <i>BootACL</i> is a list of UUIDs, that can be written to the thunderbolt controller. If enabled in the BIOS, all devices in that list will be authorized by the firmware during pre-boot, which means these devices can be used in the BIOS setup and also during Linux early boot. NB: <b>no device verification</b> is done, even when the security level is set to <i>secure</i> mode in the BIOS, i.e. the maximal effective security level for devices in the <i>BootACL</i> is only <i>user</i>. If <i>BootACL</i> support is present, all new devices will be automatically added. Devices that are <i>forgotten</i> (removed from <i>boltd</i>) will also be removed from the <i>BootACL</i>. When a controller is offline, changes to the <i>BootACL</i> will be written to a journal and synchronized back when the controller is online again.</p>
<p><i>IOMMU</i> support: if the hardware and firmware support using the input–output memory management unit (IOMMU) to restrict direct memory access to certain safe regions, boltd will detect that feature and change its behavior: As long as iommu support is active, as indicated by the iommu_dma_protection sysfs attribute of the domain controller, new devices will be automatically enrolled with the <i>iommu</i> policy and existing devices with <i>iommu</i> (or <i>auto</i>) policy will be automatically authorized by boltd without any user interaction. When iommu is not active, devices that were enrolled with the <i>iommu</i> policy will not be authorized automatically. The status of iommu support can be inspected by using <b>boltctl domains</b>.</p> <h2>OPTIONS</h2>
<p><b>-h, --help</b></p>
<p>Prints a short help text and exits.</p>
<p><b>--version</b></p>
<p>Shows the version number and exits.</p>
<p><b>-r, --replace</b></p>
<p>Replace the currently running boltd instance.</p>
<p><b>--journal</b></p>
<p>Force logging to the journal.</p>
<p><b>-v, --verbose</b></p>
<p>Print debug output.</p> <h2>ENVIRONMENT</h2>
<p><b>RUNTIME_DIRECTORY</b></p>
<p>Specifies the path where the daemon stores data that only has to live as long as the current boot. Will be set automatically when started via systemd (&gt;= 240). If not set the default path for runtime data is <i>/run/boltd</i>.</p>
<p><b>STATE_DIRECTORY</b></p>
<p>Specifies the path where the daemon stores device information, including the keys used for authorization. Overwrites the path that was set at compile time. Will be set automatically when started via systemd (&gt;= 240).</p>
<p><b>BOLT_DBPATH</b></p>
<p>Same as STATE_DIRECTORY but takes precedence over that, if set.</p> <h2>EXIT STATUS</h2>
<p>On success 0 is returned, a non-zero failure code otherwise.</p> <h2>AUTHOR</h2>
<p>Written by Christian Kellner &lt;ckellner@redhat.com&gt;.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-boltctl/">boltctl</a>(1)</p>
