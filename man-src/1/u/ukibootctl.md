---
title: "ukibootctl(1)"
name: "ukibootctl"
section: "1"
letter: "u"
url: "/docs/linux/man/1-ukibootctl/"
description: "ukibootctl – query and update the active UKIBoot boot slot"
---

<p>ukibootctl – query and update the active UKIBoot boot slot</p> <h2>SYNOPSIS</h2>
<pre><code>ukibootctl [OPTIONS] COMMAND [...]</code></pre><h2>DESCRIPTION</h2>
<p><b>ukibootctl</b> queries and manipulates the UKIBoot A/B boot control data stored in the <b>ukibootctl</b> partition. It is used to inspect the current slot state and to drive the A/B update workflow: preparing a switch to the inactive slot before an update, finalizing the switch afterwards, and marking a slot as successfully booted.</p>
<p>The boot control protocol is modelled on Android Verified Boot v2. Each of the two slots (A and B) carries a priority, a count of remaining boot tries and a successful-boot flag.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--verbose</b></dt> 
<dd>Show verbose output.</dd> 
<dt><b>--help</b></dt> 
<dd>Show a brief help message and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Show the program version and exit.</dd> 
<dt><b>--partition=</b><i>PATH</i></dt> 
<dd>Path to the ukibootctl partition. Default: <i>/dev/disk/by-partlabel/ukibootctl</i>.</dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt><b>init</b></dt> 
<dd>Initialize the boot control data with default values.</dd> 
<dt><b>dump</b></dt> 
<dd>Dump the current boot options for both slots.</dd> 
<dt><b>get-active</b></dt> 
<dd>Show the current active slot as recorded on disk.</dd> 
<dt><b>get-booted</b></dt> 
<dd>Show the slot the running system was booted from, as determined from the <b>androidboot.slot_suffix</b> kernel command line key.</dd> 
<dt><b>prepare-switch </b><i>SLOT</i></dt> 
<dd>Prepare to switch to <i>SLOT</i>. Run this before writing an update to the inactive slot. The other slot is kept bootable and the new slot is marked non-bootable until finalized.</dd> 
<dt><b>finalize-switch </b><i>SLOT</i></dt> 
<dd>Finalize the switch to <i>SLOT</i>. Run this after the update has been written. The new slot is given the highest priority and a fixed number of boot tries.</dd> 
<dt><b>mark-successful </b><i>[</i><b>SLOT</b><i>]</i></dt> 
<dd>Mark a boot as successful, clearing the remaining boot tries. If <i>SLOT</i> is omitted the currently booted slot is used. Run this once the system has booted and is known to be healthy.</dd>
</dl> <h2>SLOT NAMING</h2>
<p>Slots are identified as <b>0</b> (slot A, <b>ukiboot_a</b>) and <b>1</b> (slot B, <b>ukiboot_b</b>).</p> <h2>EXIT STATUS</h2>
<p><b>ukibootctl</b> exits 0 on success and non-zero on failure.</p> <h2>SEE ALSO</h2>
<p><b>ukibootimg</b>(1)</p> <h2>AUTHOR</h2>
<p>UKIBoot was written by Alexander Larsson &lt;alexl@redhat.com&gt;.</p>
<p>This manual page was written by Christopher Obbard &lt;obbardc@debian.org&gt; for the Debian GNU/Linux project.</p>
