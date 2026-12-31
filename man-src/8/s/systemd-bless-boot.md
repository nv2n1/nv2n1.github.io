---
title: "systemd-bless-boot(8)"
name: "systemd-bless-boot"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-bless-boot/"
description: "systemd-bless-boot.service, systemd-bless-boot – Mark current boot process as successful"
---

<p>systemd-bless-boot.service, systemd-bless-boot – Mark current boot process as successful</p> <h2>SYNOPSIS</h2>
<p>systemd-bless-boot.service</p><p>/usr/lib/systemd/systemd-bless-boot</p><h2>DESCRIPTION</h2>
<p>systemd-bless-boot.service is a system service that marks the current boot process as successful. It's automatically pulled into the initial transaction when <b><a href="/docs/linux/man/8-systemd-bless-boot-generator/">systemd-bless-boot-generator</a></b>(8) detects that <b><a href="/docs/linux/man/7-systemd-boot/">systemd-boot</a></b>(7) style boot counting is used.</p>
<p>Internally, the service operates based on the <i>LoaderBootCountPath</i> EFI variable (of the vendor UUID <b>4a67b082-0a4c-41cf-b6c7-440b29bb8c4f</b>), which is passed from the boot loader to the OS. It contains a file system path (relative to the EFI system partition) of the <b>UAPI.1 Boot Loader Specification</b>[1] compliant boot loader entry file or unified kernel image file that was used to boot up the system. <b>systemd-bless-boot.service</b> removes the two &quot;tries done&quot; and &quot;tries left&quot; numeric boot counters from the filename, which indicates to future invocations of the boot loader that the entry has completed booting successfully at least once. (This service will hence rename the boot loader entry file or unified kernel image file on the first successful boot.)</p> <h2>OPTIONS</h2>
<p>The /usr/lib/systemd/systemd-bless-boot executable may also be invoked from the command line, taking one of the following command arguments:</p>
<p><b>status</b></p>
<p>The current status of the boot loader entry file or unified kernel image file is shown. This outputs one of &quot;good&quot;, &quot;bad&quot;, &quot;indeterminate&quot;, &quot;clean&quot;, &quot;dirty&quot;, depending on the state and previous invocations of the command. The string &quot;indeterminate&quot; is shown initially after boot, before it has been marked as &quot;good&quot; or &quot;bad&quot;. The string &quot;good&quot; is shown after the boot was marked as &quot;good&quot; with the <b>good</b> command below, and &quot;bad&quot; conversely after the <b>bad</b> command was invoked. The string &quot;clean&quot; is returned when boot counting is currently not in effect (which includes the case where the current entry was already marked as persistently good). The string &quot;dirty&quot; is returned when the system is booted up with a known-bad kernel (i.e. one where the tries left counter has previously reached zero already).</p><p>This command is implied if no command argument is specified.</p>
<p>Added in version 240.</p> <p><b>good</b></p>
<p>When invoked, the current boot loader entry file or unified kernel image file will be marked as &quot;good&quot;, executing the file rename operation described above. This command is intended to be invoked at the end of a successful boot. The systemd-bless-boot.service unit invokes this command.</p><p>Added in version 240.</p> <p><b>bad</b></p>
<p>When called the &quot;tries left&quot; counter in the boot loader entry file name or unified kernel image file name is set to zero, marking the boot loader entry or kernel image as &quot;bad&quot;, so that the boot loader will not consider it anymore on future boots (at least as long as there are other entries available that are not marked &quot;bad&quot; yet). This command is normally not executed, but can be used to instantly put an end to the boot counting logic if a problem is detected and persistently mark the boot entry as bad.</p><p>Added in version 240.</p> <p><b>indeterminate</b></p>
<p>This command undoes any marking of the current boot loader entry file or unified kernel image file as good or bad. This is implemented by renaming the boot loader entry file or unified kernel image file back to the path encoded in the <i>LoaderBootCountPath</i> EFI variable. Note that operation will fail if the current kernel is not booted with boot counting enabled (i.e. if the EFI variable is not set). If the boot counter already reached zero tries left on a previous boot this operation will fail too: once an entry is marked <b>bad</b> it can only be reset to <b>good</b> again, but not to <b>indeterminate</b>.</p><p>Added in version 240.</p> <p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/7-systemd-boot/">systemd-boot</a></b>(7), <b><a href="/docs/linux/man/7-systemd-special/">systemd.special</a></b>(7)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>UAPI.1 Boot Loader Specification</dd>
</dl>
<p>https://uapi-group.org/specifications/specs/boot_loader_specification</p>
