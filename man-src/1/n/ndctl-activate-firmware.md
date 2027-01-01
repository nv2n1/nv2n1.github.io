---
title: "ndctl-activate-firmware(1)"
name: "ndctl-activate-firmware"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ndctl-activate-firmware/"
description: "ndctl-activate-firmware – activate staged firmware on memory devices"
---

<p>ndctl-activate-firmware – activate staged firmware on memory devices</p> <h2>SYNOPSIS</h2>
<pre><code>ndctl activate-firmware [&lt;bus-id&gt; &lt;bus-id2&gt; ... &lt;bus-idN&gt;] [&lt;options&gt;]</code></pre><p>Some persistent memory devices run a firmware locally on the device / "DIMM" to perform tasks like media management, capacity provisioning, and health monitoring. The process of updating that firmware typically involves a reboot because it has implications for in-flight memory transactions. However, reboots can be costly for systems that can not tolerate extended downtime.</p><p>The kernel detects platforms that expose support for runtime-firmware-activation (FWA). The ndctl update-firmware stages new firmware binaries, but if the platform supports FWA it will additionally arm the devices for activation. Then ndctl activate-firmware may attempt to activate the firmware live. However, if the platform indicates that the memory controller will be taken off-line for the duration of the update "activate_method == suspend" then the default policy for firmware activation is to inject a truncated hibernate cycle to freeze devices and applications before the hard quiesce is injected by the platform, and then resume the system.</p><p>DANGER the activate-firmware command includes a --force option to tell the driver bypass the hibernation cycle and perform the update "live". I.e. it arranges for applications and devices to race the platform injected quiesce period. This option should only be used explicit knowledge that the platform quiesce time will not trigger completion timeout violations for any devices in the system.</p><h2>EXAMPLES</h2>
<p>Check for any buses that support activation without triggering an activation:</p>
 <pre># ndctl activate-firmware all --dry-run
ACPI.NFIT: ndbus1: has no devices that support firmware update.
nfit_test.1: ndbus3: has no devices that support firmware update.
e820: ndbus0: has no devices that support firmware update.
[
  {
    &quot;provider&quot;:&quot;nfit_test.0&quot;,
    &quot;dev&quot;:&quot;ndbus1&quot;,
    &quot;scrub_state&quot;:&quot;idle&quot;,
    &quot;firmware&quot;:{
      &quot;activate_method&quot;:&quot;suspend&quot;,
      &quot;activate_state&quot;:&quot;idle&quot;
    },
    &quot;dimms&quot;:[
      {
...</pre> <p>Check that a specific bus supports activation without performing an activation:</p>
 <pre># ndctl activate-firmware nfit_test.0 --dry-run --force
[
  {
    &quot;provider&quot;:&quot;nfit_test.0&quot;,
    &quot;dev&quot;:&quot;ndbus2&quot;,
    &quot;scrub_state&quot;:&quot;idle&quot;,
    &quot;firmware&quot;:{
      &quot;activate_method&quot;:&quot;suspend&quot;,
      &quot;activate_state&quot;:&quot;idle&quot;
    },
    &quot;dimms&quot;:[
...
]</pre> <p>The result is equivalent to <i>ndctl list -BFDu</i> upon successful activation.</p>
<p>The <i>ndctl list</i> command can also enumerate the default activation method:</p>
 <pre># ndctl list -b nfit_test.0 -BF
[
  {
    &quot;provider&quot;:&quot;nfit_test.0&quot;,
    &quot;dev&quot;:&quot;ndbus2&quot;,
    &quot;scrub_state&quot;:&quot;idle&quot;,
    &quot;firmware&quot;:{
      &quot;activate_method&quot;:&quot;suspend&quot;,
      &quot;activate_state&quot;:&quot;idle&quot;
    }
  }
]</pre> <h2>OPTIONS</h2>
<p>-n, --dry-run</p>
<p>Perform all actions related to activation including honoring --idle and --force, but skip the final execution of the activation. The overrides are undone before the command completes. Any failed overrides will be reported as error messages.</p>
<p>-I, --idle</p>
<p>Implied by default, this option controls whether the platform will attempt to increase the completion timeout of all devices in the system and validate that the max completion timeout satisfies the time needed to perform the activation. This validation step can be overridden by specifying --no-idle.</p>
<p>-f, --force</p>
<p>The activation method defaults to the reported &quot;bus.firmware.activate_method&quot; property. When the method is &quot;live&quot; then this --force option is ignored. When the method is &quot;reset&quot; no runtime activation is attempted. When the method is &quot;suspend&quot; this option indicates to the driver to bypass the hibernate cycle to activate firmware. in the bus When the reported &quot;activate_method&quot; is &quot;suspend&quot; the kernel driver may support overriding the suspend requirement and instead issue the firmware-activation live. <b>CAUTION</b> this may lead to undefined system behavior if device completion timeouts are violated for in-flight memory operations.</p>
<p>-v, --verbose</p>
<p>Emit debug messages for the firmware activation procedure</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2016 - 2022, Intel Corporation. License GPLv2: GNU GPL version 2 <i></i> &lt;http://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>ndctl-update-firmware(1), <i>Intel Optane PMem DSM Interface</i> &lt;https://pmem.io/documents/IntelOptanePMem_DSM_Interface-V2.0.pdf&gt;</p>
