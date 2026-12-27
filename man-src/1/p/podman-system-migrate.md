---
title: "podman-system-migrate(1)"
name: "podman-system-migrate"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-system-migrate/"
description: "podman-system-migrate – Migrate existing containers to a new podman version"
---

<p>podman-system-migrate – Migrate existing containers to a new podman version</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman system migrate [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>podman system migrate</b> migrates containers to the latest podman version.</p>

<p><b>podman system migrate</b> takes care of migrating existing containers to the latest version of podman if any change is necessary.</p>

<p>&quot;Rootless Podman uses a pause process to keep the unprivileged namespaces alive. This prevents any change to the <b>/etc/subuid</b> and <b>/etc/subgid</b> files from being propagated to the rootless containers while the pause process is running.</p>

<p>For these changes to be propagated, it is necessary to first stop all running containers associated with the user and to also stop the pause process and delete its pid file. Instead of doing it manually, <b>podman</b> <b>system migrate</b> can be used to stop both the running containers and the pause process. The <b>/etc/subuid</b> and <b>/etc/subgid</b> files can then be edited or changed with usermod to recreate the user namespace with the newly configured mappings.</p>
 <h2>OPTIONS</h2> <h3><b>--migrate-db</b></h3>
<p>Migrate from the legacy BoltDB database to SQLite. Support for BoltDB will be removed in Podman 6.0. Podman will display a warning if this migration is necessary. To ensure complete migration, all other Podman commands must be shut down before database migration. In particular, systemd-activated services like <b>podman system service</b> and Quadlets should be manually stopped prior to migration. If you are unsure please reboot instead and run any podman command afterwards which will trigger the migration automatically as we can ensure there that no other parallel commands can interfere with the database. The legacy database will not be removed, just renamed, so no permanent data loss should occur even on failure.</p>
 <h3><b>--new-runtime</b>=<i>runtime</i></h3>
<p>Set a new OCI runtime for all containers. This can be used after a system upgrade which changes the default OCI runtime to move all containers to the new runtime. There are no guarantees that the containers continue to work under the new runtime, as some runtimes support differing options and configurations.</p>
 <h2>EXAMPLES</h2>
<p>Normal invocation</p>

<pre>### No output is expected from this command.
$ podman system migrate
</pre>

<p>Migration to a new OCI runtime (e.g., from crun to runc)</p>

<pre>### Create a container using the current default runtime (e.g., crun)
$ podman create --name test-alpine alpine
### Confirm the current runtime
$ podman container inspect test-alpine | grep OCIRuntime
          &quot;OCIRuntime&quot;: &quot;crun&quot;,
### Migrate all containers to use a new runtime (e.g., runc)
$ podman system migrate --new-runtime runc
### Verify the container is now using the new runtime
$ podman container inspect test-alpine | grep OCIRuntime
          &quot;OCIRuntime&quot;: &quot;runc&quot;,
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-system(1)</b>, <b><a href="/docs/linux/man/8-usermod/">usermod</a>(8)</b></p>
 <h2>HISTORY</h2>
<p>April 2019, Originally compiled by Giuseppe Scrivano (gscrivan at redhat dot com)</p>
