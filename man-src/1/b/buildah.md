---
title: "buildah(1)"
name: "buildah"
section: "1"
letter: "b"
url: "/docs/linux/man/1-buildah/"
description: "Buildah – A command line tool that facilitates building OCI container images."
---

<p>Buildah – A command line tool that facilitates building OCI container images.</p>
 <h2>SYNOPSIS</h2>
<pre><code>buildah [OPTIONS] COMMAND [ARG...]</code></pre><h2>DESCRIPTION</h2>
<p>The Buildah package provides a command line tool which can be used to:</p>

<pre>* Create a working container, either from scratch or using an image as a starting point.
* Mount a working container's root filesystem for manipulation.
* Unmount a working container's root filesystem.
* Use the updated contents of a container's root filesystem as a filesystem layer to create a new image.
* Delete a working container or an image.
* Rename a local container.
</pre>
 <h2>OPTIONS</h2>
<p><b>--cgroup-manager</b>=<i>manager</i></p>

<p>The CGroup manager to use for container cgroups. Supported values are cgroupfs or systemd. Default is systemd unless overridden in the containers.conf file.</p>

<p>Note: Setting this flag can cause certain commands to break when called on containers previously created by the other CGroup manager type. Note: CGroup manager is not supported in rootless mode when using CGroups Version V1.</p>

<p><b>--imagestore</b> <i>path</i></p>

<p>Path under which content for pulled and built images will be stored. By default, the configured <b>--root</b> location is used for pulled and built images as well as containers. If the storage driver is <i>overlay</i>, then any images which have previously been written to the <b>--root</b> location will still be available.</p>

<p>This will override the <i>imagestore</i> option in containers-storage.conf(5).</p>

<p><b>--log-level</b> <i>level</i></p>

<p>The log level to be used. Either &quot;trace&quot;, &quot;debug&quot;, &quot;info&quot;, &quot;warn&quot;, &quot;error&quot;, &quot;fatal&quot;, or &quot;panic&quot;, defaulting to &quot;warn&quot;.</p>

<p><b>--help, -h</b></p>

<p>Show help</p>

<p><b>--registries-conf</b> <i>path</i></p>

<p>Pathname of the configuration file which specifies which container registries should be consulted when completing image names which do not include a registry or domain portion. It is not recommended that this option be used, as the default behavior of using the system-wide configuration (<i>/etc/containers/registries.conf</i>) is most often preferred.</p>

<p><b>--registries-conf-dir</b> <i>path</i></p>

<p>Pathname of the directory which contains configuration snippets which specify registries which should be consulted when completing image names which do not include a registry or domain portion. It is not recommended that this option be used, as the default behavior of using the system-wide configuration (<i>/etc/containers/registries.d</i>) is most often preferred.</p>

<p><b>--root</b> <i>path</i></p>

<p>Storage root dir (default: &quot;/var/lib/containers/storage&quot; for UID 0, &quot;$HOME/.local/share/containers/storage&quot; for other users). The default root dir is configured in /etc/containers/storage.conf.</p>

<p><b>--runroot</b> <i>path</i></p>

<p>Storage state dir (default: &quot;/run/containers/storage&quot; for UID 0, &quot;/run/user/$UID&quot; for other users). The default state dir is configured in /etc/containers/storage.conf.</p>

<p><b>--short-name-alias-conf</b> <i>path</i></p>

<p>Pathname of the file which contains cached mappings between short image names and their corresponding fully-qualified names. It is used for mapping from names of images specified using short names like &quot;ubi8&quot; which don't include a registry component and a corresponding fully-specified name which includes a registry and any other components, such as &quot;registry.access.redhat.com/ubi8&quot;. It is not recommended that this option be used, as the default behavior of using the system-wide cache (<i>/var/cache/containers/short-name-aliases.conf</i>) or per-user cache (<i>$HOME/.cache/containers/short-name-aliases.conf</i>) to supplement system-wide defaults is most often preferred.</p>

<p><b>--storage-driver</b> <b>value</b></p>

<p>Storage driver. The default storage driver for UID 0 is configured in /etc/containers/storage.conf (<b>$HOME/.config/containers/storage.conf</b> in rootless mode), and is <i>vfs</i> for other users. The <b>STORAGE_DRIVER</b> environment variable overrides the default. The --storage-driver specified driver overrides all.</p>

<p>Examples: &quot;overlay&quot;, &quot;vfs&quot;</p>

<p>Overriding this option will cause the <i>storage-opt</i> settings in /etc/containers/storage.conf to be ignored. The user must specify additional options via the <b>--storage-opt</b> flag.</p>

<p><b>--storage-opt</b> <b>value</b></p>

<p>Storage driver option, Default storage driver options are configured in /etc/containers/storage.conf (<b>$HOME/.config/containers/storage.conf</b> in rootless mode). The <b>STORAGE_OPTS</b> environment variable overrides the default. The --storage-opt specified options overrides all.</p>

<p><b>--transient-store</b> <i>bool-value</i></p>

<p>Store metadata about containers under the storage state directory (<b>--runroot</b>), with the intention that records about them will be removed when the system is rebooted. Additional garbage collection must still be performed at boot-time, so this option should remain disabled in most configurations. (default: false)</p>

<p><b>--userns-gid-map</b> <i>mapping</i></p>

<p>Directly specifies a GID mapping which should be used to set ownership, at the filesystem level, on the working container's contents. Commands run when handling <b>RUN</b> instructions will default to being run in their own user namespaces, configured using the UID and GID maps.</p>

<p>Entries in this map take the form of one or more colon-separated triples of a starting in-container GID, a corresponding starting host-level GID, and the number of consecutive IDs which the map entry represents.</p>

<p>This option overrides the <i>remap-gids</i> setting in the <i>options</i> section of /etc/containers/storage.conf.</p>

<p>If this option is not specified, but a global --userns-gid-map setting is supplied, settings from the global option will be used.</p>

<p>If none of --userns-uid-map-user, --userns-gid-map-group, or --userns-gid-map are specified, but --userns-uid-map is specified, the GID map will be set to use the same numeric values as the UID map.</p>

<p><b>NOTE:</b> When this option is specified by a rootless user, the specified mappings are relative to the rootless usernamespace in the container, rather than being relative to the host as it would be when run rootful.</p>

<p><b>--userns-uid-map</b> <i>mapping</i></p>

<p>Directly specifies a UID mapping which should be used to set ownership, at the filesystem level, on the working container's contents. Commands run when handling <b>RUN</b> instructions will default to being run in their own user namespaces, configured using the UID and GID maps.</p>

<p>Entries in this map take the form of one or more colon-separated triples of a starting in-container UID, a corresponding starting host-level UID, and the number of consecutive IDs which the map entry represents.</p>

<p>This option overrides the <i>remap-uids</i> setting in the <i>options</i> section of /etc/containers/storage.conf.</p>

<p>If this option is not specified, but a global --userns-uid-map setting is supplied, settings from the global option will be used.</p>

<p>If none of --userns-uid-map-user, --userns-gid-map-group, or --userns-uid-map are specified, but --userns-gid-map is specified, the UID map will be set to use the same numeric values as the GID map.</p>

<p><b>NOTE:</b> When this option is specified by a rootless user, the specified mappings are relative to the rootless usernamespace in the container, rather than being relative to the host as it would be when run rootful.</p>

<p><b>--version</b>, <b>-v</b></p>

<p>Print the version</p>
 <h2>Environment Variables</h2>
<p>Buildah can set up environment variables from the env entry in the [engine] table in the <a href="/docs/linux/man/5-containers-conf/">containers.conf</a>(5). These variables can be overridden by passing environment variables before the <b>buildah</b> commands.</p>
 <h2>COMMANDS</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Command</b></td> <td><b>Man Page</b></td> <td><b>Description</b></td> </tr> <tr> <td>add</td> <td>buildah-add(1)</td> <td>Add the contents of a file, URL, or a directory to the container.</td> </tr> <tr> <td>build</td> <td>buildah-build(1)</td> <td>Builds an OCI image using instructions in one or more Containerfiles.</td> </tr> <tr> <td>commit</td> <td>buildah-commit(1)</td> <td>Create an image from a working container.</td> </tr> <tr> <td>config</td> <td>buildah-config(1)</td> <td>Update image configuration settings.</td> </tr> <tr> <td>containers</td> <td>buildah-containers(1)</td> <td>List the working containers and their base images.</td> </tr> <tr> <td>copy</td> <td>buildah-copy(1)</td> <td>Copies the contents of a file, URL, or directory into a container's working directory.</td> </tr> <tr> <td>from</td> <td>buildah-from(1)</td> <td>Creates a new working container, either from scratch or using a specified image as a starting point.</td> </tr> <tr> <td>images</td> <td>buildah-images(1)</td> <td>List images in local storage.</td> </tr> <tr> <td>info</td> <td>buildah-info(1)</td> <td>Display Buildah system information.</td> </tr> <tr> <td>inspect</td> <td>buildah-inspect(1)</td> <td>Inspects the configuration of a container or image</td> </tr> <tr> <td>login</td> <td>buildah-login(1)</td> <td>Login to a container registry.</td> </tr> <tr> <td>logout</td> <td>buildah-logout(1)</td> <td>Logout of a container registry</td> </tr> <tr> <td>manifest</td> <td>buildah-manifest(1)</td> <td>Create and manipulate manifest lists and image indexes.</td> </tr> <tr> <td>mkcw</td> <td>buildah-mkcw(1)</td> <td>Convert a conventional container image into a confidential workload image.</td> </tr> <tr> <td>mount</td> <td>buildah-mount(1)</td> <td>Mount the working container's root filesystem.</td> </tr> <tr> <td>prune</td> <td>buildah-prune(1)</td> <td>Cleanup intermediate images as well as build and mount cache.</td> </tr> <tr> <td>pull</td> <td>buildah-pull(1)</td> <td>Pull an image from the specified location.</td> </tr> <tr> <td>push</td> <td>buildah-push(1)</td> <td>Push an image from local storage to elsewhere.</td> </tr> <tr> <td>rename</td> <td>buildah-rename(1)</td> <td>Rename a local container.</td> </tr> <tr> <td>rm</td> <td>buildah-rm(1)</td> <td>Removes one or more working containers.</td> </tr> <tr> <td>rmi</td> <td>buildah-rmi(1)</td> <td>Removes one or more images.</td> </tr> <tr> <td>run</td> <td>buildah-run(1)</td> <td>Run a command inside of the container.</td> </tr> <tr> <td>source</td> <td>buildah-source(1)</td> <td>Create, push, pull and manage source images and associated source artifacts.</td> </tr> <tr> <td>tag</td> <td>buildah-tag(1)</td> <td>Add an additional name to a local image.</td> </tr> <tr> <td>umount</td> <td>buildah-umount(1)</td> <td>Unmount a working container's root file system.</td> </tr> <tr> <td>unshare</td> <td>buildah-unshare(1)</td> <td>Launch a command in a user namespace with modified ID mappings.</td> </tr> <tr> <td>version</td> <td>buildah-version(1)</td> <td>Display the Buildah Version Information</td> </tr>
</table>
 <h2>Files</h2>
<p><b>storage.conf</b> (<b>/etc/containers/storage.conf</b>)</p>

<p>storage.conf is the storage configuration file for all tools using containers/storage</p>

<p>The storage configuration file specifies all of the available container storage options for tools using shared container storage.</p>

<p><b>mounts.conf</b> (<b>/usr/share/containers/mounts.conf</b> and optionally <b>/etc/containers/mounts.conf</b>)</p>

<p>The mounts.conf files specify volume mount files or directories that are automatically mounted inside containers when executing the <b>buildah run</b> or <b>buildah build</b> commands. Container processes can then use this content. The volume mount content does not get committed to the final image.</p>

<p>Usually these directories are used for passing secrets or credentials required by the package software to access remote package repositories.</p>

<p>For example, a mounts.conf with the line &quot;<b>/usr/share/rhel/secrets:/run/secrets</b>&quot;, the content of <b>/usr/share/rhel/secrets</b> directory is mounted on <b>/run/secrets</b> inside the container. This mountpoint allows Red Hat Enterprise Linux subscriptions from the host to be used within the container. It is also possible to omit the destination if it's equal to the source path. For example, specifying <b>/var/lib/secrets</b> will mount the directory into the same container destination path <b>/var/lib/secrets</b>.</p>

<p>Note this is not a volume mount. The content of the volumes is copied into container storage, not bind mounted directly from the host.</p>

<p><b>registries.conf</b> (<b>/etc/containers/registries.conf</b>)</p>

<p>registries.conf is the configuration file which specifies which container registries should be consulted when completing image names which do not include a registry or domain portion.</p>

<p><b>registries.d</b> (<b>/etc/containers/registries.d</b>)</p>

<p>Directory which contains configuration snippets which specify registries which should be consulted when completing image names which do not include a registry or domain portion.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-containers-conf/">containers.conf</a>(5), <a href="/docs/linux/man/5-containers-mounts-conf/">containers-mounts.conf</a>(5), <a href="/docs/linux/man/1-newuidmap/">newuidmap</a>(1), <a href="/docs/linux/man/1-newgidmap/">newgidmap</a>(1), <a href="/docs/linux/man/5-containers-registries-conf/">containers-registries.conf</a>(5), containers-storage.conf(5)</p>
 <h2>HISTORY</h2>
<p>December 2017, Originally compiled by Tom Sweeney tsweeney@redhat.com ⟨mailto:tsweeney@redhat.com⟩</p>
