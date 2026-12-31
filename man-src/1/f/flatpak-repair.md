---

title: "flatpak-repair(1)"
name: "flatpak-repair"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-repair/"
description: "flatpak-repair – Repair a flatpak installation"
---

<p>flatpak-repair – Repair a flatpak installation</p> <h2>SYNOPSIS</h2>
<pre><code>flatpak repair [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p>Repair a flatpak installation by pruning and reinstalling invalid objects. The repair command does all of the following:</p>

<p>•Scan all locally available refs, removing any that don't correspond to a deployed ref.</p>

<p>•Verify each commit they point to, removing any invalid objects and noting any missing objects.</p>

<p>•Remove any refs that had an invalid object, and any non-partial refs that had missing objects.</p>

<p>•Prune all objects not referenced by a ref, which gets rid of any possibly invalid non-scanned objects.</p>

<p>•Enumerate all deployed refs and re-install any that are not in the repo (or are partial for a non-subdir deploy).</p>
<p>Note that <b>flatpak repair</b> has to be run with root privileges to operate on the system installation.</p>
<p>An alternative command for repairing OSTree repositories is ostree fsck.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show help options and exit.</p>
<p><b>-u</b>, <b>--user</b></p>
<p>Repair per-user installation.</p>
<p><b>--system</b></p>
<p>Repair system-wide installation.</p>
<p><b>--installation=NAME</b></p>
<p>Repair the system-wide installation specified by NAME among those defined in /etc/flatpak/installations.d/. Using --installation=default is equivalent to using --system.</p>
<p><b>--dry-run</b></p>
<p>Only report inconsistencies, don't make any changes</p>
<p><b>--reinstall-all</b></p>
<p>Reinstall all refs, regardless of whether they were removed from the repo or not</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Print debug information during command processing.</p>
<p><b>--ostree-verbose</b></p>
<p>Print OSTree debug information during command processing.</p> <h2>EXAMPLES</h2>
<p><b>$ sudo flatpak repair</b></p>
<p><b>$ flatpak repair --user</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-flatpak/">flatpak</a></b>(1), <b>ostree-fsck</b>(1)</p>
