---
title: "piboot-try(8)"
name: "piboot-try"
section: "8"
letter: "p"
url: "/docs/linux/man/8-piboot-try/"
description: "piboot-try – manages A/B boot assets for the Raspberry Pi bootloader"
---

<p>piboot-try – manages A/B boot assets for the Raspberry Pi bootloader</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>piboot-try</code></td> <td>[<b>--reboot</b>] [<b>--validate</b>] [<b>--test</b>] [<b>--reset-new</b>] [<b>--restore-old</b>]</td> </tr>
</table><table> <tr> <td><code>piboot-try</code></td> <td><b>-h</b></td> </tr>
</table><table> <tr> <td><code>piboot-try</code></td> <td><b>--help</b></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>piboot-try</b> implements the A/B boot mechanism on the Raspberry Pi for those boards using the &quot;pi-try&quot; method in the <b>flash-kernel</b>(8) database. The script expects to find boot assets in three locations on the boot partition, typically mounted under /boot/firmware (see <b>FK_BOOT_MOUNT</b> under <b>ENVIRONMENT VARIABLES</b>).</p>
<dl> 
<dt><b>current/</b></dt> 
<dd>This sub-directory must always exist and contains the current &quot;known good&quot; boot assets.</dd> 
<dt><b>new/</b></dt> 
<dd>If this sub-directory exists, it typically contains new, as yet untested boot assets, or assets that have been tested but failed and are marked &quot;bad&quot;.</dd> 
<dt><b>old/</b></dt> 
<dd>If this sub-directory exists, it contains older &quot;known good&quot; boot assets. These exist purely as a backup and are never implicitly booted.</dd>
</dl><p>Each time <b>flash-kernel</b> is run, the <b>old/</b> sub-directory will be removed (if it exists), and new boot assets will be written to the <b>new/</b> sub-directory. A <b>state</b> file will also be written (under <b>new/state</b>) indicating the status of the new boot assets. This will contain one of the following strings:</p>
<dl> 
<dt>unknown</dt> 
<dd>The initial state for new, untested boot assets.</dd> 
<dt>trying</dt> 
<dd>The state boot assets are set to immediately before rebooting to try them.</dd> 
<dt>bad</dt> 
<dd>Indicates the boot assets failed to boot successfully.</dd> 
<dt>good</dt> 
<dd>Indicates the boot assets booted successfully and passed validation.</dd>
</dl><p>The next time the Pi is booted (or rebooted), the <i>piboot-try-reboot</i> service will check the <b>new/state</b> file. If it contains &quot;unknown&quot;, this will be updated to &quot;trying&quot; and the machine will be immediately rebooted into the <i>tryboot</i> mode to test the new boot assets. In the <i>tryboot</i> mode, the boot configuration (found in <b>config.txt</b>) will direct the bootloader load assets from <b>new/</b> instead of <b>current/</b> as usual. Because the <i>tryboot</i> mode is ephemeral, any failure of the boot will cause the next boot to be from the &quot;known good&quot; assets under <b>current/</b> instead. In this case, the <i>piboot-try-reboot</i> service will write &quot;bad&quot; to the <b>new/state</b> file to prevent further attempts.</p>
<p>Alternatively, if the boot succeeds and reaches the point of running the (later) <i>piboot-try-validate</i> service, this will switch the sub-directories around such that <b>current/</b> becomes <b>old/</b> and <b>new/</b> becomes <b>current/</b>. The <b>old/state</b> and <b>current/state</b> files always contain the state &quot;good&quot; under normal circumstances.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--test</b></dt> 
<dd>Test whether new, untested boot assets are present. If they are, exit with 0, otherwise with 1. This can be used in scripts to test whether the next reboot will be a double-boot (see <b>DOUBLE BOOT</b> below).</dd> 
<dt><b>--reboot</b></dt> 
<dd>If new, untested boot assets are present, mark them as &quot;trying&quot; and immediately reboot into the <i>tryboot</i> mode to test them. This can be used in scripts to avoid the double-boot which would otherwise occur (see <b>DOUBLE BOOT</b> below).</dd> 
<dt><b>--validate</b></dt> 
<dd>Invoke the validation phase. This is typically called from the piboot-try-validate service. If we are in the <i>tryboot</i> state, mark the new assets &quot;good&quot; and move the <b>current/</b> and <b>new/</b> directories to <b>old/</b> and <b>current/</b> respectively. There should never be a need to execute this mode manually.</dd> 
<dt><b>--reset-new</b></dt> 
<dd>Reset the <b>state</b> of the boot assets under <b>new/</b> to &quot;unknown&quot;. This can be used to re-test boot assets after they have failed. This option merely resets the state. The <i>--reboot</i> option should additionally be specified if you wish to immediately test the reset assets.</dd> 
<dt><b>--restore-old</b></dt> 
<dd>Move the boot assets under <b>current/</b> back to <b>new/</b> and the boot assets under <b>old/</b> back to <b>current/</b>.</dd>
<dd>Note that after this operation, the system will be in the unusual state of having the assets under <b>new/</b> marked &quot;good&quot;. In this state, these assets will not be used. They will not be tested, or swapped in at the next boot which will simply proceed with the assets under <b>current/</b>. In this state, the next run of <b>flash-kernel</b> will overwrite the assets under <b>new/</b>. Alternatively, if you wish to re-test the assets under <b>new/</b> directly, you may use the <i>--reset-new</i> option to do so.</dd></dl> <h2>DOUBLE BOOT</h2>
<p>This setup does have the (potentially undesirable) side-effect that, when new boot assets are present the next boot (warm or cold) will necessarily be a double-boot. While this is a mild inconvenience for the assurance of a reliable boot setup, it is possible to avoid by triggering the <i>tryboot</i> mode manually.</p>
<p>The <b>piboot-try</b> script may be executed with the <i>--test</i> option. If there are new, untested boot assets present, this will return 0, indicating that the next boot would be a double-boot. If no untested boot assets exist, this will return 1. If new assets are present, you may invoke <b>piboot-try</b> with <i>--reboot</i> to manually trigger a <i>tryboot</i> mode reboot directly.</p> <h2>FILES</h2>
<dl> 
<dt><b>/etc/flash-kernel/piboot-validate</b></dt> 
<dd>This script is used by <b>piboot-try</b> to validate whether a set of boot assets has produced a &quot;good&quot; boot. It is called by the <i>piboot-try-validate</i> service, and must return 0 in the event that a boot is &quot;good&quot;, and non-zero if a boot is &quot;bad&quot;. In the latter case, after marking the assets under <b>new/</b> &quot;bad&quot;, the system will be immediately rebooted into the &quot;known good&quot; assets under <b>current/</b>.</dd>
<dd>The default script simply returns 0, in other words simply getting to the point the script can run is considered a &quot;good&quot; boot. If additional tests are defined in this script, it is recommended that such tests are confined to checking for the <i>existence</i> of kernel devices, rather than testing their operation. This avoids potentially transient issues (e.g. failure of a DHCP server) from causing a false negative, i.e. from boot assets being marked &quot;bad&quot; when they should not be.</dd></dl>
<p>The boot assets managed by <b>piboot-try</b> (and by <b>flash-kernel</b>) consist of the following files (which can be found under the three sub-directories of the boot partition):</p>
<dl> 
<dt><b>bootcode.bin</b>, <b>start*.elf</b>, <b>fixup*.dat</b></dt> 
<dd>The Pi's bootloader files (for those models where these are not present in the EEPROM).</dd> 
<dt><b>bcm*-rpi-*.dtb</b></dt> 
<dd>The base device-trees.</dd> 
<dt><b>vmlinuz</b></dt> 
<dd>The Linux kernel.</dd> 
<dt><b>cmdline.txt</b></dt> 
<dd>The Linux kernel command line.</dd> 
<dt><b>initrd.img</b></dt> 
<dd>The initial ram-disk image.</dd> 
<dt><b>overlays/*.dtbo</b></dt> 
<dd>The sub-directory containing all device-tree overlays (along with the HAT and overlay maps, and README).</dd> 
<dt><b>state</b></dt> 
<dd>The current state of this set of boot assets. May contain one of the strings &quot;good&quot;, &quot;bad&quot;, &quot;unknown&quot;, or &quot;trying&quot;.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>FK_BOOT_MOUNT</dt> 
<dd>Specify the mount point of the (FAT formatted) boot partition. Defaults to <b>/boot/firmware</b>.</dd> 
<dt>FK_ETC_VALIDATE</dt> 
<dd>Specify the script (or binary) to execute in order to validate the current boot assets. Defaults to <b>/etc/flash-kernel/piboot-validate</b>. Ideally, you should edit the script rather than override this variable, but if you need to do so, override the environment of the piboot-try-validate service.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>flash-kernel</b>(8)</p> <h2>AUTHOR</h2>
<p>Dave Jones &lt;dave.jones@canonical.com&gt;</p>
