---

title: "flatpak-repair(1)"
name: "flatpak-repair"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-repair/"
description: "flatpak-repair – Repair a flatpak installation"
---

<p> flatpak-repair &#8211; Repair a flatpak installation </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>flatpak repair</code> [OPTION&#8230;]</dt></dl>
<h2>DESCRIPTION</h2>
<dd>Repair a flatpak installation by pruning and reinstalling invalid objects. The repair command does all of the following: </dd>
<dl>
<dd> &bull; Scan all locally available refs, removing any that don&#8217;t correspond to a deployed ref.</dd></dl>
<dl>
<dd> &bull; Verify each commit they point to, removing any invalid objects and noting any missing objects.</dd></dl>
<dl>
<dd> &bull; Remove any refs that had an invalid object, and any non-partial refs that had missing objects.</dd></dl>
<dl>
<dd> &bull; Prune all objects not referenced by a ref, which gets rid of any possibly invalid non-scanned objects.</dd></dl>
<dl>
<dd> &bull; Enumerate all deployed refs and re-install any that are not in the repo (or are partial for a non-subdir deploy).</dd></dl>
<p> Note that <code>flatpak repair</code> has to be run with root privileges to operate on the system installation. </p>
<p> An alternative command for repairing OSTree repositories is ostree fsck.</p>
<h2>OPTIONS</h2>
<p> The following options are understood: </p>
<p> <code>-h</code>, <code>--help</code></p>
<dl>
<dd> Show help options and exit.</dd></dl>
<p> <code>--user</code></p>
<dl>
<dd> Repair per-user installation.</dd></dl>
<p> <code>--system</code></p>
<dl>
<dd> Repair system-wide installation.</dd></dl>
<p> <code>--installation=NAME</code></p>
<dl>
<dd> Repair the system-wide installation specified by NAME among those defined in /etc/flatpak/installations.d/. Using &#8211;installation=default is equivalent to using &#8211;system.</dd></dl>
<p> <code>--dry-run</code></p>
<dl>
<dd> Only report inconsistencies, don&#8217;t make any changes</dd></dl>
<p> <code>--reinstall-all</code></p>
<dl>
<dd> Reinstall all refs, regardless of whether they were removed from the repo or not</dd></dl>
<p> <code>-v</code>, <code>--verbose</code></p>
<dl>
<dd> Print debug information during command processing.</dd></dl>
<p> <code>--ostree-verbose</code></p>
<dl>
<dd> Print OSTree debug information during command processing.</dd></dl>
<h2>EXAMPLES</h2>
<p> <code>$ sudo flatpak repair</code> </p>
<p> <code>$ flatpak repair --user</code></p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-flatpak/">flatpak</a></code>(1), <code>ostree-fsck</code>(1) </p>
