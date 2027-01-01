---
title: "clevis-luks-unlockers(7)"
name: "clevis-luks-unlockers"
section: "7"
letter: "c"
url: "/docs/linux/man/7-clevis-luks-unlockers/"
description: "clevis-luks-unlockers – Overview of clevis luks unlockers"
---

<p>clevis-luks-unlockers – Overview of clevis luks unlockers</p> <h2>OVERVIEW</h2>
<p>Clevis provides unlockers for LUKS volumes which can use LUKS policy:</p>

<p>•clevis-luks-unlock - Unlocks manually using the command line.</p>

<p>•dracut - Unlocks automatically during early boot.</p>

<p>•systemd - Unlocks automatically during late boot.</p>

<p>•udisks2 - Unlocks automatically in a GNOME desktop session.</p>
<p>Once a LUKS volume is bound using <b>clevis luks bind</b>, it can be unlocked using any of the above unlockers without using a password.</p> <h2>MANUAL UNLOCKING</h2>
<p>You can unlock a LUKS volume manually using the following command:</p>
 <pre>$ sudo clevis luks unlock -d /dev/sda</pre> <p>For more information, see <i></i><b>clevis-luks-unlock</b><i>(1)</i><b> &lt;clevis-luks-unlock.1.adoc&gt;.</b></p> <h2>EARLY BOOT UNLOCKING</h2>
<p>If Clevis integration does not already ship in your initramfs, you may need to rebuild your initramfs with this command:</p>
 <pre>$ sudo dracut -f</pre> <p>Once Clevis is integrated into your initramfs, a simple reboot should unlock your root volume. Note, however, that early boot integration only works for the root volume. Non-root volumes should use the late boot unlocker.</p>
<p>Dracut will not bring up your network by default. You can either have it come up via DHCP by using rd.neednet=1 in kernel cmdline or you can specify custom network parameters, such as static IP configuration, please consult the dracut documentation.</p>
<p>DHCP can be easily added to early boot by setting it in a configuration file and rebuilding initramfs afterwards</p>
 <pre>$ echo 'kernel_cmdline=&quot;rd.neednet=1&quot;' | sudo tee /etc/dracut.conf.d/clevis.conf
$ sudo dracut -f</pre> <h2>LATE BOOT UNLOCKING</h2>
<p>You can enable late boot unlocking by executing the following command:</p>
 <pre>$ sudo systemctl enable clevis-luks-askpass.path</pre> <p>After a reboot, Clevis will attempt to unlock all devices listed in <b>/etc/crypttab</b> that have clevis bindings when systemd prompts for their passwords.</p> <h2>DESKTOP UNLOCKING</h2>
<p>When the udisks2 unlocker is installed, your GNOME desktop session should unlock LUKS removable devices configured with Clevis automatically. You may need to restart your desktop session after installation for the unlocker to be loaded.</p> <h2>SEE ALSO</h2>
<p><i></i><b>clevis-luks-unlock</b><i>(1)</i><b> &lt;clevis-luks-unlock.1.adoc&gt;</b> <b></b><i></i><b>clevis-luks-bind</b><i>(1)</i><b> &lt;clevis-luks-bind.1.adoc&gt;</b></p>
