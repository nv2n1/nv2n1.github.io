---
title: "ukbd(4)"
name: "ukbd"
section: "4"
letter: "u"
url: "/docs/linux/man/4-ukbd/"
description: "ukbd – USB keyboard driver"
---

<p><code>ukbd</code> – USB keyboard driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device ukbd</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>ukbd_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ukbd</code> driver provides support for keyboards that attach to the USB port. usb(4) and one of uhci(4) or ohci(4) must be configured in the kernel as well.</p> <h2>CONFIGURATION</h2>
<p>By default, the keyboard subsystem does not create the appropriate devices yet. Make sure you reconfigure your kernel with the following option in the kernel config file:</p>

<p><code>options KBD_INSTALL_CDEV</code></p>
<p>If both an AT keyboard USB keyboards are used at the same time, the AT keyboard will appear as kbd0 in /dev. The USB keyboards will be kbd1, kbd2, etc. You can see some information about the keyboard with the following command:</p>

<p><code>kbdcontrol -i &lt; /dev/kbd1</code></p>
<p>or load a keymap with</p>

<p><code>kbdcontrol -l keymaps/pt.iso &lt; /dev/kbd1</code></p>
<p>See kbdcontrol(1) for more possible options.</p>
<p>You can swap console keyboards by using the command</p>

<p><code>kbdcontrol -k /dev/kbd1</code></p>
<p>From this point on, the first USB keyboard will be the keyboard to be used by the console.</p>
<p>If you want to use a USB keyboard as your default and not use an AT keyboard at all, you will have to remove the <code>device atkbd</code> line from the kernel configuration file. Because of the device initialization order, the USB keyboard will be detected <i>after</i> the console driver initializes itself and you have to explicitly tell the console driver to use the existence of the USB keyboard. This can be done in one of the following two ways.</p>
<p>Run the following command as a part of system initialization:</p>

<p><code>kbdcontrol -k /dev/kbd0 &lt; /dev/ttyv0 &gt; /dev/null</code></p>
<p>(Note that as the USB keyboard is the only keyboard, it is accessed as /dev/kbd0) or otherwise tell the console driver to periodically look for a keyboard by setting a flag in the kernel configuration file:</p>

<p><code>device sc0 at isa? flags 0x100</code></p>
<p>With the above flag, the console driver will try to detect any keyboard in the system if it did not detect one while it was initialized at boot time.</p> <h2>DRIVER CONFIGURATION</h2>
<p><code>options KBD_INSTALL_CDEV</code></p>
<p>Make the keyboards available through a character device in /dev.</p>

<p><code>options UKBD_DFLT_KEYMAP</code></p>
<p><code>makeoptions UKBD_DFLT_KEYMAP=fr.iso</code></p>
<p>The above lines will put the French ISO keymap in the ukbd driver. You can specify any keymap in /usr/share/syscons/keymaps or /usr/share/vt/keymaps (depending on the console driver being used) with this option.</p>

<p><code>options KBD_DISABLE_KEYMAP_LOADING</code></p>
<p>Do not allow the user to change the keymap. Note that these options also affect the AT keyboard driver, atkbd(4).</p> <h2>SYSCTL VARIABLES</h2>
<p>The following variables are available as both <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables and loader(8) tunables:</p>
<dl> 
<dt><var>hw.usb.ukbd.debug</var></dt> 
<dd>Debug output level, where 0 is debugging disabled and larger values increase debug message verbosity. Default is 0.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/dev/kbd*</dt> 
<dd>blocking device nodes</dd>
</dl> <h2>EXAMPLES</h2>
<p><code>device ukbd</code></p>
<p>Add the <code>ukbd</code> driver to the kernel.</p> <h2>SEE ALSO</h2>
<p>kbdcontrol(1), ohci(4), syscons(4), uhci(4), usb(4), vt(4), config(8)</p> <h2>AUTHORS</h2>
<p>The <code>ukbd</code> driver was written by Lennart Augustsson &lt;<a href="mailto:augustss@cs.chalmers.se">augustss@cs.chalmers.se</a>&gt; for NetBSD and was substantially rewritten for FreeBSD by Kazutaka YOKOTA &lt;<a href="mailto:yokota@zodiac.mech.utsunomiya-u.ac.jp">yokota@zodiac.mech.utsunomiya-u.ac.jp</a>&gt;.</p>
<p>This manual page was written by Nick Hibma &lt;<a href="mailto:n_hibma@FreeBSD.org">n_hibma@FreeBSD.org</a>&gt; with a large amount of input from Kazutaka YOKOTA &lt;<a href="mailto:yokota@zodiac.mech.utsunomiya-u.ac.jp">yokota@zodiac.mech.utsunomiya-u.ac.jp</a>&gt;.</p>
