---
title: "podman-auto-update(1)"
name: "podman-auto-update"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-auto-update/"
description: "podman-auto-update – Auto update containers according to their auto-update policy"
---

<p>podman-auto-update – Auto update containers according to their auto-update policy</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman auto-update [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>podman auto-update</b> pulls down new container images and restarts containers configured for auto updates. To make use of auto updates, the container or Kubernetes workloads must run inside a systemd unit. After a successful update of an image, the containers using the image get updated by restarting the systemd units they run in. Please refer to <b>podman-systemd.unit(5)</b> on how to run Podman under systemd.</p>

<p>To configure a container for auto updates, it must be created with the <b>io.containers.autoupdate</b> label or the <b>AutoUpdate</b> field in <b>podman-systemd.unit(5)</b> with one of the following two values:</p>
<ul> <li><b>registry</b>: If the label is present and set to <b>registry</b>, Podman reaches out to the corresponding registry to check if the image has been updated. The label <b>image</b> is an alternative to <b>registry</b> maintained for backwards compatibility. An image is considered updated if the digest in the local storage is different than the one of the remote image. If an image must be updated, Podman pulls it down and restarts the systemd unit executing the container. The registry policy requires a fully-qualified image reference (e.g., quay.io/podman/stable:latest) to be used to create the container. This enforcement is necessary to know which image to actually check and pull. If an image ID was used, Podman would not know which image to check/pull anymore.</li> <li><b>local</b>: If the autoupdate label is set to <b>local</b>, Podman compares the image digest of the container to the one in the local container storage. If they differ, the local image is considered to be newer and the systemd unit gets restarted.  </li>
</ul> <h3>Auto Updates and Kubernetes YAML</h3>
<p>Podman supports auto updates for Kubernetes workloads. The auto-update policy can be configured directly via <b>podman-systemd.unit(5)</b> or inside the Kubernetes YAML with the Podman-specific annotations mentioned below:</p>
<ul> <li><b>io.containers.autoupdate</b>: &quot;registry|local&quot; to apply the auto-update policy to all containers</li> <li><b>io.containers.autoupdate/$container</b>: &quot;registry|local&quot; to apply the auto-update policy to <b>$container</b> only</li> <li><b>io.containers.sdnotify</b>: &quot;conmon|container&quot; to apply the sdnotify policy to all containers</li> <li><b>io.containers.sdnotify/$container</b>: &quot;conmon|container&quot; to apply the sdnotify policy to <b>$container</b> only  </li>
</ul>
<p>By default, the autoupdate policy is set to &quot;disabled&quot;, the sdnotify policy is set to &quot;conmon&quot;.</p>
 <h3>Systemd Unit and Timer</h3>
<p>Podman ships with a <b>podman-auto-update.service</b> systemd unit. This unit is triggered daily at midnight by the <b>podman-auto-update.timer</b> systemd timer. The timer can be altered for custom time-based updates if desired. The unit can further be invoked by other systemd units (e.g., via the dependency tree) or manually via <b>systemctl start podman-auto-update.service</b>.</p>
 <h2>OPTIONS</h2> <h3><b>--authfile</b>=<i>path</i></h3>
<p>Path of the authentication file. Default is <b>${XDG_RUNTIME_DIR}/containers/auth.json</b> on Linux, and <b>$HOME/.config/containers/auth.json</b> on Windows/macOS. The file is created by <b>podman login</b>. If the authorization state is not found there, <b>$HOME/.docker/config.json</b> is checked, which is set using <b>docker login</b>.</p>

<p>Note: There is also the option to override the default path of the authentication file by setting the <b>REGISTRY_AUTH_FILE</b> environment variable. This can be done with <b>export REGISTRY_AUTH_FILE=</b><i>path</i><b></b><i>.</i></p>

<p>Alternatively, the <b>io.containers.autoupdate.authfile</b> container label can be configured. In that case, Podman will use the specified label's value instead.</p>
 <h3><b>--dry-run</b></h3>
<p>Check for the availability of new images but do not perform any pull operation or restart any service or container. The <b>UPDATED</b> field indicates the availability of a new image with &quot;pending&quot;.</p>
 <h3><b>--format</b>=<i>format</i></h3>
<p>Change the default output format. This can be of a supported type like 'json' or a Go template. Valid placeholders for the Go template are listed below:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b></b><b>Placeholder</b><b></b><b></b></td> <td><b></b><b>Description</b><b></b><b></b></td> </tr> <tr> <td>.Container</td> <td>ID and name of the container</td> </tr> <tr> <td>.ContainerID</td> <td>ID of the container</td> </tr> <tr> <td>.ContainerName</td> <td>Name of the container</td> </tr> <tr> <td>.Image</td> <td>Name of the image</td> </tr> <tr> <td>.Policy</td> <td>Auto-update policy of the container</td> </tr> <tr> <td>.Unit</td> <td>Name of the systemd unit</td> </tr> <tr> <td>.Updated</td> <td>Update status: true,false,failed,pending</td> </tr>
</table>
 <h3><b>--rollback</b></h3>
<p>If restarting a systemd unit after updating the image has failed, rollback to using the previous image and restart the unit another time. Default is true.</p>

<p>Note that detecting if a systemd unit has failed is best done by the container sending the READY message via SDNOTIFY. This way, restarting the unit waits until having received the message or a timeout kicked in. Without that, restarting the systemd unit may succeed even if the container has failed shortly after.</p>

<p>For a container to send the READY message via SDNOTIFY it must be created with the <b>--sdnotify=container</b> option (see podman-run(1)). The application running inside the container can then execute <b>systemd-notify --ready</b> when ready or use the sdnotify bindings of the specific programming language (e.g., <a href="/docs/linux/man/3-sd_notify/">sd_notify</a>(3)).</p>
 <h3><b>--tls-verify</b></h3>
<p>Require HTTPS and verify certificates when contacting registries (default: <b>true</b>). If explicitly set to <b>true</b>, TLS verification is used. If set to <b>false</b>, TLS verification is not used. If not specified, TLS verification is used unless the target registry is listed as an insecure registry in <b>containers-registries.conf(5)</b></p>
 <h2>EXAMPLES</h2>
<p>Create a Quadlet file configured for auto updates:</p>

<pre>$ cat ~/.config/containers/systemd/sleep.container
[Container]
Image=registry.fedoraproject.org/fedora:latest
Exec=sleep infinity
AutoUpdate=registry
</pre>

<p>Generate a systemd service from the Quadlet file by reloading the systemd user daemon:</p>

<pre>$ systemctl --user daemon-reload
</pre>

<p>Start the systemd service and make sure the container is running</p>

<pre>$ systemctl --user start sleep.service
$ podman ps
CONTAINER ID  IMAGE                                     COMMAND         CREATED        STATUS        PORTS       NAMES
f8e4759798d4  registry.fedoraproject.org/fedora:latest  sleep infinity  2 seconds ago  Up 2 seconds              systemd-sleep
</pre>

<p>Check if a new image is available via <b>--dry-run</b>:</p>

<pre>$ podman auto-update --dry-run --format &quot;{{.Image}} {{.Updated}}&quot;
registry.fedoraproject.org/fedora:latest   pending
</pre>

<p>Update the service:</p>

<pre>$ podman auto-update
UNIT           CONTAINER                     IMAGE                                     POLICY      UPDATED
sleep.service  f8e4759798d4 (systemd-sleep)  registry.fedoraproject.org/fedora:latest  registry    true
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-generate-systemd(1)</b>, <b>podman-run(1)</b>, <b>podman-systemd.unit(5)</b>, <b><a href="/docs/linux/man/3-sd_notify/">sd_notify</a>(3)</b>, <b><a href="/docs/linux/man/5-systemd-unit/">systemd.unit</a>(5)</b></p>
