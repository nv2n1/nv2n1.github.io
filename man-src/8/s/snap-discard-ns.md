---
title: "snap-discard-ns(8)"
name: "snap-discard-ns"
section: "8"
letter: "s"
url: "/docs/linux/man/8-snap-discard-ns/"
description: "snap-discard-ns – internal tool for discarding preserved namespaces of snappy applications"
---

<p>snap-discard-ns - internal tool for discarding preserved namespaces of snappy applications</p> <h2>SYNOPSIS</h2>
<pre><code>snap-discard-ns [--snap-already-locked|--from-snap-confine] SNAP_INSTANCE_NAME</code></pre><h2>DESCRIPTION</h2>
<p>The <i>snap-discard-ns</i> is a program used internally by <i>snapd</i> to discard a preserved mount namespace of a particular snap.</p> <h2>OPTIONS</h2>
<p>The --snap-already-locked is used to indicate that the snap lock has already been taken, which snap-discard-ns verifies internally. The --from-snap-confine option is an alias for this option but is used only internally when calling snap-discard-ns from snap-confine.</p> <h2>ENVIRONMENT</h2>
<p><i>snap-discard-ns</i> responds to the following environment variables</p> <dl> 
<dt><b><i>SNAP_CONFINE_DEBUG</i>:</b></dt> 
<dd>When defined the program will print additional diagnostic information about the actions being performed. All the output goes to stderr.</dd>
</dl><h2>FILES</h2>
<p><i>snap-discard-ns</i> uses the following files:</p>
<p><i>/run/snapd/ns/$SNAP_INSTNACE_NAME.mnt</i>: <i>/run/snapd/ns/$SNAP_INSTNACE_NAME.*.mnt</i>:</p> <p>The preserved mount namespace that is unmounted and removed by <i>snap-discard-ns</i>. The second form is for the per-user mount namespace.</p><p><i>/run/snapd/ns/snap.$SNAP_INSTNACE_NAME.fstab</i>: <i>/run/snapd/ns/snap.$SNAP_INSTNACE_NAME.*.user-fstab</i>:</p> <p>The current mount profile of a preserved mount namespace that is removed by <i>snap-discard-ns</i>.</p><h2>BUGS</h2>
<p>Please report all bugs with &lt;https://bugs.launchpad.net/snapd/+filebug&gt;</p> <h2>Author</h2>
<p>zygmunt.krynicki@canonical.com</p> <h2>Copyright</h2>
<p>Canonical Ltd.</p>
