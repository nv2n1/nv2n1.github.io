---
title: "podman-system-renumber(1)"
name: "podman-system-renumber"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-system-renumber/"
description: "podman-system-renumber – Migrate lock numbers to handle a change in maximum number of locks"
---

<p>podman-system-renumber – Migrate lock numbers to handle a change in maximum number of locks</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman system renumber</code></pre><h2>DESCRIPTION</h2>
<p><b>podman system renumber</b> renumbers locks used by containers and pods.</p>

<p>Each Podman container and pod is allocated a lock at creation time, up to a maximum number controlled by the <b>num_locks</b> parameter in <b>containers.conf</b>.</p>

<p>When all available locks are exhausted, no further containers and pods can be created until some existing containers and pods are removed. This can be avoided by increasing the number of locks available via modifying <b>containers.conf</b> and subsequently running <b>podman system renumber</b> to prepare the new locks (and reallocate lock numbers to fit the new struct).</p>

<p><b>podman system renumber</b> must be called after any changes to <b>num_locks</b> - failure to do so results in errors starting Podman as the number of locks available conflicts with the configured number of locks.</p>

<p><b>podman system renumber</b> can also be used to migrate 1.0 and earlier versions of Podman, which used a different locking scheme, to the new locking model. It is not strictly required to do this, but it is highly recommended to do so as deadlocks can occur otherwise.</p>

<p>If possible, avoid calling <b>podman system renumber</b> while there are other Podman processes running.</p>
 <h2>EXAMPLES</h2>
<p>Renumber container and pod locks after modifying the num_locks setting in containers.conf.</p>

<pre>$ podman system renumber
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-system(1)</b>, <b>containers.conf(5)</b></p>
 <h2>HISTORY</h2>
<p>February 2019, Originally compiled by Matt Heon (mheon at redhat dot com)</p>
