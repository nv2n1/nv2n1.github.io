---
title: "ctr(8)"
name: "ctr"
section: "8"
letter: "c"
url: "/docs/linux/man/8-ctr/"
description: "ctr"
---

<p>ctr</p>

 <h2>SYNOPSIS</h2>
<p>ctr</p><pre><code>[--address|-a]=[value]
[--connect-timeout]=[value]
[--debug]
[--namespace|-n]=[value]
[--timeout]=[value]</code></pre><h2>DESCRIPTION</h2>
<p>ctr is an unsupported debug and administrative client for interacting with the containerd daemon. Because it is unsupported, the commands, options, and operations are not guaranteed to be backward compatible or stable from release to release of the containerd project.</p>

<p><b>Usage</b>:</p>

<pre>ctr [GLOBAL OPTIONS] command [COMMAND OPTIONS] [ARGUMENTS...]
</pre>

 <h2>GLOBAL OPTIONS</h2>
<p><b>--address, -a</b>=&quot;&quot;: Address for containerd's GRPC server (default: &quot;/run/containerd/containerd.sock&quot;)</p>

<p><b>--connect-timeout</b>=&quot;&quot;: Timeout for connecting to containerd (default: 0s)</p>

<p><b>--debug</b>: Enable debug output in logs</p>

<p><b>--namespace, -n</b>=&quot;&quot;: Namespace to use with commands (default: &quot;default&quot;)</p>

<p><b>--timeout</b>=&quot;&quot;: Total timeout for ctr commands (default: 0s)</p>

  <h2>plugins, plugin</h2>
<p>Provides information about containerd plugins</p>
 <h3>list, ls</h3>
<p>Lists containerd plugins</p>

<p><b>--detailed, -d</b>: Print detailed information about each plugin</p>

<p><b>--quiet, -q</b>: Print only the plugin ids</p>
 <h3>inspect-runtime</h3>
<p>Display runtime info</p>

<p><b>--runc-binary</b>=&quot;&quot;: Specify runc-compatible binary</p>

<p><b>--runc-root</b>=&quot;&quot;: Specify runc-compatible root</p>

<p><b>--runc-systemd-cgroup</b>: Start runc with systemd cgroup manager</p>

<p><b>--runtime</b>=&quot;&quot;: Runtime name or absolute path to runtime binary (default: &quot;io.containerd.runc.v2&quot;)</p>

<p><b>--runtime-config-path</b>=&quot;&quot;: Optional runtime config path</p>
 <h2>version</h2>
<p>Print the client and server versions</p>
 <h2>containers, c, container</h2>
<p>Manage containers</p>
 <h3>create</h3>
<p>Create container</p>

<p><b>--allow-new-privs</b>: Turn off OCI spec's NoNewPrivileges feature flag</p>

<p><b>--annotation</b>=&quot;&quot;: Specify additional OCI annotations (e.g. foo=bar)</p>

<p><b>--apparmor-default-profile</b>=&quot;&quot;: Enable AppArmor with the default profile with the specified name, e.g. &quot;cri-containerd.apparmor.d&quot;</p>

<p><b>--apparmor-profile</b>=&quot;&quot;: Enable AppArmor with an existing custom profile</p>

<p><b>--blockio-class</b>=&quot;&quot;: Name of the blockio class to associate the container with</p>

<p><b>--blockio-config-file</b>=&quot;&quot;: File path to blockio class definitions. By default class definitions are not loaded.</p>

<p><b>--cap-add</b>=&quot;&quot;: Add Linux capabilities (Set capabilities with 'CAP_' prefix)</p>

<p><b>--cap-drop</b>=&quot;&quot;: Drop Linux capabilities (Set capabilities with 'CAP_' prefix)</p>

<p><b>--config, -c</b>=&quot;&quot;: Path to the runtime-specific spec config file</p>

<p><b>--cpu-period</b>=&quot;&quot;: Limit CPU CFS period (default: 0)</p>

<p><b>--cpu-quota</b>=&quot;&quot;: Limit CPU CFS quota (default: -1)</p>

<p><b>--cwd</b>=&quot;&quot;: Specify the working directory of the process</p>

<p><b>--device</b>=&quot;&quot;: File path to a device to add to the container; or a path to a directory tree of devices to add to the container</p>

<p><b>--env</b>=&quot;&quot;: Specify additional container environment variables (e.g. FOO=bar)</p>

<p><b>--env-file</b>=&quot;&quot;: Specify additional container environment variables in a file(e.g. FOO=bar, one per line)</p>

<p><b>--gpus</b>=&quot;&quot;: Add gpus to the container</p>

<p><b>--hostname</b>=&quot;&quot;: Set the container's host name</p>

<p><b>--label</b>=&quot;&quot;: Specify additional labels (e.g. foo=bar)</p>

<p><b>--memory-limit</b>=&quot;&quot;: Memory limit (in bytes) for the container (default: 0)</p>

<p><b>--mount</b>=&quot;&quot;: Specify additional container mount (e.g. type=bind,src=/tmp,dst=/host,options=rbind:ro)</p>

<p><b>--net-host</b>: Enable host networking for the container</p>

<p><b>--no-pivot</b>: Disable use of pivot-root (linux only)</p>

<p><b>--pid-file</b>=&quot;&quot;: File path to write the task's pid</p>

<p><b>--privileged</b>: Run privileged container</p>

<p><b>--rdt-class</b>=&quot;&quot;: Name of the RDT class to associate the container with. Specifies a Class of Service (CLOS) for cache and memory bandwidth management.</p>

<p><b>--read-only</b>: Set the containers filesystem as readonly</p>

<p><b>--rootfs</b>: Use custom rootfs that is not managed by containerd snapshotter</p>

<p><b>--rootfs-propagation</b>=&quot;&quot;: Set the propagation of the container rootfs</p>

<p><b>--runc-binary</b>=&quot;&quot;: Specify runc-compatible binary</p>

<p><b>--runc-root</b>=&quot;&quot;: Specify runc-compatible root</p>

<p><b>--runc-systemd-cgroup</b>: Start runc with systemd cgroup manager</p>

<p><b>--runtime</b>=&quot;&quot;: Runtime name or absolute path to runtime binary (default: &quot;io.containerd.runc.v2&quot;)</p>

<p><b>--runtime-config-path</b>=&quot;&quot;: Optional runtime config path</p>

<p><b>--sandbox</b>=&quot;&quot;: Create the container in the given sandbox</p>

<p><b>--seccomp</b>: Enable the default seccomp profile</p>

<p><b>--seccomp-profile</b>=&quot;&quot;: File path to custom seccomp profile. seccomp must be set to true, before using seccomp-profile</p>

<p><b>--snapshotter</b>=&quot;&quot;: Snapshotter name. Empty value stands for the default value.</p>

<p><b>--snapshotter-label</b>=&quot;&quot;: Labels added to the new snapshot for this container.</p>

<p><b>--tty, -t</b>: Allocate a TTY for the container</p>

<p><b>--user, -u</b>=&quot;&quot;: Username or user id, group optional (format: [:])</p>

<p><b>--with-ns</b>=&quot;&quot;: Specify existing Linux namespaces to join at container runtime (format ':')</p>
 <h3>delete, del, remove, rm</h3>
<p>Delete one or more existing containers</p>

<p><b>--keep-snapshot</b>: Do not clean up snapshot with container</p>
 <h3>info</h3>
<p>Get info about a container</p>

<p><b>--spec</b>: Only display the spec</p>
 <h3>list, ls</h3>
<p>List containers</p>

<p><b>--quiet, -q</b>: Print only the container id</p>
 <h3>label</h3>
<p>Set and clear labels for a container</p>
 <h3>checkpoint</h3>
<p>Checkpoint a container</p>

<p><b>--image</b>: Include the image in the checkpoint</p>

<p><b>--rw</b>: Include the rw layer in the checkpoint</p>

<p><b>--task</b>: Checkpoint container task</p>
 <h3>restore</h3>
<p>Restore a container from checkpoint</p>

<p><b>--live</b>: Restore the runtime and memory data from the checkpoint</p>

<p><b>--rw</b>: Restore the rw layer from the checkpoint</p>
 <h2>content</h2>
<p>Manage content</p>
 <h3>active</h3>
<p>Display active transfers</p>

<p><b>--root</b>=&quot;&quot;: Path to content store root (default: &quot;/tmp/content&quot;)</p>

<p><b>--timeout, -t</b>=&quot;&quot;: Total timeout for fetch (default: 0s)</p>
 <h3>delete, del, remove, rm</h3>
<p>Permanently delete one or more blobs</p>
 <h3>edit</h3>
<p>Edit a blob and return a new digest</p>

<p><b>--editor</b>=&quot;&quot;: Select editor (vim, emacs, etc.)</p>

<p><b>--validate</b>=&quot;&quot;: Validate the result against a format (json, mediatype, etc.)</p>
 <h3>fetch</h3>
<p>Fetch all content for an image into containerd</p>

<p><b>--all-platforms</b>: Pull content from all platforms</p>

<p><b>--hosts-dir</b>=&quot;&quot;: Custom hosts configuration directory</p>

<p><b>--http-dump</b>: Dump all HTTP request/responses when interacting with container registry</p>

<p><b>--http-trace</b>: Enable HTTP tracing for registry interactions</p>

<p><b>--label</b>=&quot;&quot;: Labels to attach to the image</p>

<p><b>--metadata-only</b>: Pull all metadata including manifests and configs</p>

<p><b>--plain-http</b>: Allow connections using plain HTTP</p>

<p><b>--platform</b>=&quot;&quot;: Pull content from a specific platform</p>

<p><b>--refresh</b>=&quot;&quot;: Refresh token for authorization server</p>

<p><b>--skip-metadata</b>: Skips metadata for unused platforms (Image may be unable to be pushed without metadata)</p>

<p><b>--skip-verify, -k</b>: Skip SSL certificate validation</p>

<p><b>--tlscacert</b>=&quot;&quot;: Path to TLS root CA</p>

<p><b>--tlscert</b>=&quot;&quot;: Path to TLS client certificate</p>

<p><b>--tlskey</b>=&quot;&quot;: Path to TLS client key</p>

<p><b>--user, -u</b>=&quot;&quot;: User[:password] Registry user and password</p>
 <h3>fetch-object</h3>
<p>Retrieve objects from a remote</p>

<p><b>--hosts-dir</b>=&quot;&quot;: Custom hosts configuration directory</p>

<p><b>--http-dump</b>: Dump all HTTP request/responses when interacting with container registry</p>

<p><b>--http-trace</b>: Enable HTTP tracing for registry interactions</p>

<p><b>--plain-http</b>: Allow connections using plain HTTP</p>

<p><b>--refresh</b>=&quot;&quot;: Refresh token for authorization server</p>

<p><b>--skip-verify, -k</b>: Skip SSL certificate validation</p>

<p><b>--tlscacert</b>=&quot;&quot;: Path to TLS root CA</p>

<p><b>--tlscert</b>=&quot;&quot;: Path to TLS client certificate</p>

<p><b>--tlskey</b>=&quot;&quot;: Path to TLS client key</p>

<p><b>--user, -u</b>=&quot;&quot;: User[:password] Registry user and password</p>
 <h3>fetch-blob</h3>
<p>Retrieve blobs from a remote</p>

<p><b>--hosts-dir</b>=&quot;&quot;: Custom hosts configuration directory</p>

<p><b>--http-dump</b>: Dump all HTTP request/responses when interacting with container registry</p>

<p><b>--http-trace</b>: Enable HTTP tracing for registry interactions</p>

<p><b>--media-type</b>=&quot;&quot;: Specify target mediatype for request header</p>

<p><b>--plain-http</b>: Allow connections using plain HTTP</p>

<p><b>--refresh</b>=&quot;&quot;: Refresh token for authorization server</p>

<p><b>--skip-verify, -k</b>: Skip SSL certificate validation</p>

<p><b>--tlscacert</b>=&quot;&quot;: Path to TLS root CA</p>

<p><b>--tlscert</b>=&quot;&quot;: Path to TLS client certificate</p>

<p><b>--tlskey</b>=&quot;&quot;: Path to TLS client key</p>

<p><b>--user, -u</b>=&quot;&quot;: User[:password] Registry user and password</p>
 <h3>get</h3>
<p>Get the data for an object</p>
 <h3>ingest</h3>
<p>Accept content into the store</p>

<p><b>--expected-digest</b>=&quot;&quot;: Verify content against expected digest</p>

<p><b>--expected-size</b>=&quot;&quot;: Validate against provided size (default: 0)</p>
 <h3>list, ls</h3>
<p>List all blobs in the store</p>

<p><b>--quiet, -q</b>: Print only the blob digest</p>
 <h3>push-object</h3>
<p>Push an object to a remote</p>

<p><b>--hosts-dir</b>=&quot;&quot;: Custom hosts configuration directory</p>

<p><b>--http-dump</b>: Dump all HTTP request/responses when interacting with container registry</p>

<p><b>--http-trace</b>: Enable HTTP tracing for registry interactions</p>

<p><b>--plain-http</b>: Allow connections using plain HTTP</p>

<p><b>--refresh</b>=&quot;&quot;: Refresh token for authorization server</p>

<p><b>--skip-verify, -k</b>: Skip SSL certificate validation</p>

<p><b>--tlscacert</b>=&quot;&quot;: Path to TLS root CA</p>

<p><b>--tlscert</b>=&quot;&quot;: Path to TLS client certificate</p>

<p><b>--tlskey</b>=&quot;&quot;: Path to TLS client key</p>

<p><b>--user, -u</b>=&quot;&quot;: User[:password] Registry user and password</p>
 <h3>label</h3>
<p>Add labels to content</p>
 <h3>prune</h3>
<p>Prunes content from the content store</p>
 <h3>references</h3>
<p>Prunes preference labels from the content store (layers only by default)</p>

<p><b>--async</b>: Allow garbage collection to cleanup asynchronously</p>

<p><b>--dry</b>: Just show updates without applying (enables debug logging)</p>
 <h2>events, event</h2>
<p>Display containerd events</p>
 <h2>images, image, i</h2>
<p>Manage images</p>
 <h3>check</h3>
<p>Check existing images to ensure all content is available locally</p>

<p><b>--quiet, -q</b>: Print only the ready image refs (fully downloaded and unpacked)</p>

<p><b>--snapshotter</b>=&quot;&quot;: Snapshotter name. Empty value stands for the default value.</p>
 <h3>export</h3>
<p>Export images</p>

<p><b>--all-platforms</b>: Exports content from all platforms</p>

<p><b>--local</b>: Run export locally rather than through transfer API</p>

<p><b>--platform</b>=&quot;&quot;: Pull content from a specific platform</p>

<p><b>--skip-manifest-json</b>: Do not add Docker compatible manifest.json to archive</p>

<p><b>--skip-non-distributable</b>: Do not add non-distributable blobs such as Windows layers to archive</p>
 <h3>import</h3>
<p>Import images</p>

<p><b>--all-platforms</b>: Imports content for all platforms, false by default</p>

<p><b>--base-name</b>=&quot;&quot;: Base image name for added images, when provided only images with this name prefix are imported</p>

<p><b>--compress-blobs</b>: Compress uncompressed blobs when creating manifest (Docker format only)</p>

<p><b>--digests</b>: Whether to create digest images (default: false)</p>

<p><b>--discard-unpacked-layers</b>: Allow the garbage collector to clean layers up from the content store after unpacking, cannot be used with --no-unpack, false by default</p>

<p><b>--index-name</b>=&quot;&quot;: Image name to keep index as, by default index is discarded</p>

<p><b>--label</b>=&quot;&quot;: Labels to attach to the image</p>

<p><b>--local</b>: Run import locally rather than through transfer API</p>

<p><b>--no-unpack</b>: Skip unpacking the images, cannot be used with --discard-unpacked-layers, false by default</p>

<p><b>--platform</b>=&quot;&quot;: Imports content for specific platform</p>

<p><b>--skip-digest-for-named</b>: Skip applying --digests option to images named in the importing tar (use it in conjunction with --digests)</p>

<p><b>--snapshotter</b>=&quot;&quot;: Snapshotter name. Empty value stands for the default value.</p>

<p><b>--sync-fs</b>: Synchronize the underlying filesystem containing files when unpack images, false by default</p>
 <h3>inspect, i</h3>
<p>inspect an image</p>

<p><b>--content</b>: Show JSON content</p>
 <h3>list, ls</h3>
<p>List images known to containerd</p>

<p><b>--quiet, -q</b>: Print only the image refs</p>
 <h3>mount</h3>
<p>Mount an image to a target path</p>

<p><b>--expiration, -x</b>=&quot;&quot;: Set the expiration time for the mount and snapshots (default: 1h0m0s)</p>

<p><b>--hosts-dir</b>=&quot;&quot;: Custom hosts configuration directory</p>

<p><b>--http-dump</b>: Dump all HTTP request/responses when interacting with container registry</p>

<p><b>--http-trace</b>: Enable HTTP tracing for registry interactions</p>

<p><b>--label</b>=&quot;&quot;: Labels to attach to the image</p>

<p><b>--plain-http</b>: Allow connections using plain HTTP</p>

<p><b>--platform</b>=&quot;&quot;: Mount the image for the specified platform (default: &quot;linux/arm64/v8&quot;)</p>

<p><b>--refresh</b>=&quot;&quot;: Refresh token for authorization server</p>

<p><b>--rw</b>: Enable write support on the mount</p>

<p><b>--skip-verify, -k</b>: Skip SSL certificate validation</p>

<p><b>--snapshotter</b>=&quot;&quot;: Snapshotter name. Empty value stands for the default value.</p>

<p><b>--sync-fs</b>: Synchronize the underlying filesystem containing files when unpack images, false by default</p>

<p><b>--tlscacert</b>=&quot;&quot;: Path to TLS root CA</p>

<p><b>--tlscert</b>=&quot;&quot;: Path to TLS client certificate</p>

<p><b>--tlskey</b>=&quot;&quot;: Path to TLS client key</p>

<p><b>--user, -u</b>=&quot;&quot;: User[:password] Registry user and password</p>
 <h3>unmount</h3>
<p>Unmount the image from the target</p>

<p><b>--hosts-dir</b>=&quot;&quot;: Custom hosts configuration directory</p>

<p><b>--http-dump</b>: Dump all HTTP request/responses when interacting with container registry</p>

<p><b>--http-trace</b>: Enable HTTP tracing for registry interactions</p>

<p><b>--label</b>=&quot;&quot;: Labels to attach to the image</p>

<p><b>--plain-http</b>: Allow connections using plain HTTP</p>

<p><b>--refresh</b>=&quot;&quot;: Refresh token for authorization server</p>

<p><b>--rm</b>: Remove the snapshot after a successful unmount</p>

<p><b>--skip-verify, -k</b>: Skip SSL certificate validation</p>

<p><b>--snapshotter</b>=&quot;&quot;: Snapshotter name. Empty value stands for the default value.</p>

<p><b>--tlscacert</b>=&quot;&quot;: Path to TLS root CA</p>

<p><b>--tlscert</b>=&quot;&quot;: Path to TLS client certificate</p>

<p><b>--tlskey</b>=&quot;&quot;: Path to TLS client key</p>

<p><b>--user, -u</b>=&quot;&quot;: User[:password] Registry user and password</p>
 <h3>pull</h3>
<p>Pull an image from a remote</p>

<p><b>--all-platforms</b>: Pull content and metadata from all platforms</p>

<p><b>--hosts-dir</b>=&quot;&quot;: Custom hosts configuration directory</p>

<p><b>--http-dump</b>: Dump all HTTP request/responses when interacting with container registry</p>

<p><b>--http-trace</b>: Enable HTTP tracing for registry interactions</p>

<p><b>--label</b>=&quot;&quot;: Labels to attach to the image</p>

<p><b>--local</b>: Fetch content from local client rather than using transfer service</p>

<p><b>--max-concurrent-downloads</b>=&quot;&quot;: Set the max concurrent downloads for each pull (default: 0)</p>

<p><b>--plain-http</b>: Allow connections using plain HTTP</p>

<p><b>--platform</b>=&quot;&quot;: Pull content from a specific platform</p>

<p><b>--print-chainid</b>: Print the resulting image's chain ID</p>

<p><b>--refresh</b>=&quot;&quot;: Refresh token for authorization server</p>

<p><b>--skip-metadata</b>: Skips metadata for unused platforms (Image may be unable to be pushed without metadata)</p>

<p><b>--skip-verify, -k</b>: Skip SSL certificate validation</p>

<p><b>--snapshotter</b>=&quot;&quot;: Snapshotter name. Empty value stands for the default value.</p>

<p><b>--sync-fs</b>: Synchronize the underlying filesystem containing files when unpack images, false by default</p>

<p><b>--tlscacert</b>=&quot;&quot;: Path to TLS root CA</p>

<p><b>--tlscert</b>=&quot;&quot;: Path to TLS client certificate</p>

<p><b>--tlskey</b>=&quot;&quot;: Path to TLS client key</p>

<p><b>--user, -u</b>=&quot;&quot;: User[:password] Registry user and password</p>
 <h3>push</h3>
<p>Push an image to a remote</p>

<p><b>--allow-non-distributable-blobs</b>: Allow pushing blobs that are marked as non-distributable</p>

<p><b>--hosts-dir</b>=&quot;&quot;: Custom hosts configuration directory</p>

<p><b>--http-dump</b>: Dump all HTTP request/responses when interacting with container registry</p>

<p><b>--http-trace</b>: Enable HTTP tracing for registry interactions</p>

<p><b>--local</b>: Push content from local client rather than using transfer service</p>

<p><b>--manifest</b>=&quot;&quot;: Digest of manifest</p>

<p><b>--manifest-type</b>=&quot;&quot;: Media type of manifest digest (default: &quot;application/vnd.oci.image.manifest.v1+json&quot;)</p>

<p><b>--max-concurrent-uploaded-layers</b>=&quot;&quot;: Set the max concurrent uploaded layers for each push (default: 0)</p>

<p><b>--plain-http</b>: Allow connections using plain HTTP</p>

<p><b>--platform</b>=&quot;&quot;: Push content from a specific platform</p>

<p><b>--refresh</b>=&quot;&quot;: Refresh token for authorization server</p>

<p><b>--skip-verify, -k</b>: Skip SSL certificate validation</p>

<p><b>--tlscacert</b>=&quot;&quot;: Path to TLS root CA</p>

<p><b>--tlscert</b>=&quot;&quot;: Path to TLS client certificate</p>

<p><b>--tlskey</b>=&quot;&quot;: Path to TLS client key</p>

<p><b>--user, -u</b>=&quot;&quot;: User[:password] Registry user and password</p>
 <h3>prune</h3>
<p>Remove unused images</p>

<p><b>--all</b>: Remove all unused images, not just dangling ones (if all is not specified no images will be pruned)</p>
 <h3>delete, del, remove, rm</h3>
<p>Remove one or more images by reference</p>

<p><b>--sync</b>: Synchronously remove image and all associated resources</p>
 <h3>tag</h3>
<p>Tag an image</p>

<p><b>--force</b>: Force target_ref to be created, regardless if it already exists</p>

<p><b>--local</b>: Run tag locally rather than through transfer API</p>

<p><b>--skip-reference-check</b>: Skip the strict check for reference names</p>
 <h3>label</h3>
<p>Set and clear labels for an image</p>

<p><b>--replace-all, -r</b>: Replace all labels</p>
 <h3>convert</h3>
<p>Convert an image</p>

<p><b>--all-platforms</b>: Exports content from all platforms</p>

<p><b>--erofs</b>=&quot;&quot;: Convert layers to EROFS format, must specify 'raw' or 'zstd' (e.g. --erofs raw, --erofs zstd)</p>

<p><b>--erofs-compressors</b>=&quot;&quot;: Specify compression algorithm list when converting EROFS layers</p>

<p><b>--erofs-mkfs-options</b>=&quot;&quot;: Extra mkfs options applied when converting EROFS layers. (e.g. '-Efragments,dedupe')</p>

<p><b>--oci</b>: Convert Docker media types to OCI media types</p>

<p><b>--platform</b>=&quot;&quot;: Pull content from a specific platform</p>

<p><b>--uncompress</b>: Convert tar.gz layers to uncompressed tar layers</p>
 <h3>usage</h3>
<p>Display usage of snapshots for a given image ref</p>

<p><b>--snapshotter</b>=&quot;&quot;: Snapshotter name. Empty value stands for the default value.</p>
 <h2>leases</h2>
<p>Manage leases</p>
 <h3>list, ls</h3>
<p>List all active leases</p>

<p><b>--quiet, -q</b>: Print only the blob digest</p>
 <h3>create</h3>
<p>Create lease</p>

<p><b>--expires, -x</b>=&quot;&quot;: Expiration of lease (0 value will not expire) (default: 24h0m0s)</p>

<p><b>--id</b>=&quot;&quot;: Set the id for the lease, will be generated by default</p>
 <h3>delete, del, remove, rm</h3>
<p>Delete a lease</p>

<p><b>--sync</b>: Synchronously remove leases and all unreferenced resources</p>
 <h2>namespaces, namespace, ns</h2>
<p>Manage namespaces</p>
 <h3>create, c</h3>
<p>Create a new namespace</p>
 <h3>list, ls</h3>
<p>List namespaces</p>

<p><b>--quiet, -q</b>: Print only the namespace name</p>
 <h3>remove, rm</h3>
<p>Remove one or more namespaces</p>

<p><b>--cgroup, -c</b>: Delete the namespace's cgroup</p>
 <h3>label</h3>
<p>Set and clear labels for a namespace</p>
 <h2>pprof</h2>
<p>Provide golang pprof outputs for containerd</p>

<p><b>--debug-socket, -d</b>=&quot;&quot;: Socket path for containerd's debug server (default: &quot;/run/containerd/debug.sock&quot;)</p>
 <h3>block</h3>
<p>Goroutine blocking profile</p>

<p><b>--debug</b>=&quot;&quot;: Debug pprof args (default: 0)</p>
 <h3>goroutines</h3>
<p>Dump goroutine stack dump</p>

<p><b>--debug</b>=&quot;&quot;: Debug pprof args (default: 2)</p>
 <h3>heap</h3>
<p>Dump heap profile</p>

<p><b>--debug</b>=&quot;&quot;: Debug pprof args (default: 0)</p>
 <h3>profile</h3>
<p>CPU profile</p>

<p><b>--debug</b>=&quot;&quot;: Debug pprof args (default: 0)</p>

<p><b>--seconds, -s</b>=&quot;&quot;: Duration for collection (seconds) (default: 30s)</p>
 <h3>threadcreate</h3>
<p>Goroutine thread creating profile</p>

<p><b>--debug</b>=&quot;&quot;: Debug pprof args (default: 0)</p>
 <h3>trace</h3>
<p>Collect execution trace</p>

<p><b>--debug</b>=&quot;&quot;: Debug pprof args (default: 0)</p>

<p><b>--seconds, -s</b>=&quot;&quot;: Trace time (seconds) (default: 5s)</p>
 <h2>run</h2>
<p>Run a container</p>

<p><b>--allow-new-privs</b>: Turn off OCI spec's NoNewPrivileges feature flag</p>

<p><b>--annotation</b>=&quot;&quot;: Specify additional OCI annotations (e.g. foo=bar)</p>

<p><b>--apparmor-default-profile</b>=&quot;&quot;: Enable AppArmor with the default profile with the specified name, e.g. &quot;cri-containerd.apparmor.d&quot;</p>

<p><b>--apparmor-profile</b>=&quot;&quot;: Enable AppArmor with an existing custom profile</p>

<p><b>--blockio-class</b>=&quot;&quot;: Name of the blockio class to associate the container with</p>

<p><b>--blockio-config-file</b>=&quot;&quot;: File path to blockio class definitions. By default class definitions are not loaded.</p>

<p><b>--cap-add</b>=&quot;&quot;: Add Linux capabilities (Set capabilities with 'CAP_' prefix)</p>

<p><b>--cap-drop</b>=&quot;&quot;: Drop Linux capabilities (Set capabilities with 'CAP_' prefix)</p>

<p><b>--cgroup</b>=&quot;&quot;: Cgroup path (To disable use of cgroup, set to &quot;&quot; explicitly)</p>

<p><b>--cni</b>: Enable cni networking for the container</p>

<p><b>--config, -c</b>=&quot;&quot;: Path to the runtime-specific spec config file</p>

<p><b>--cpu-period</b>=&quot;&quot;: Limit CPU CFS period (default: 0)</p>

<p><b>--cpu-quota</b>=&quot;&quot;: Limit CPU CFS quota (default: -1)</p>

<p><b>--cpu-shares</b>=&quot;&quot;: Set the cpu shares (default: 1024)</p>

<p><b>--cpus</b>=&quot;&quot;: Set the CFS cpu quota (default: 0)</p>

<p><b>--cpuset-cpus</b>=&quot;&quot;: Set the CPUs the container will run in (e.g., 1-2,4)</p>

<p><b>--cpuset-mems</b>=&quot;&quot;: Set the memory nodes the container will run in (e.g., 1-2,4)</p>

<p><b>--cwd</b>=&quot;&quot;: Specify the working directory of the process</p>

<p><b>--detach, -d</b>: Detach from the task after it has started execution, cannot be used with --rm</p>

<p><b>--device</b>=&quot;&quot;: File path to a device to add to the container; or a path to a directory tree of devices to add to the container</p>

<p><b>--dump-config</b>=&quot;&quot;: Dump the generated OCI config to a file</p>

<p><b>--env</b>=&quot;&quot;: Specify additional container environment variables (e.g. FOO=bar)</p>

<p><b>--env-file</b>=&quot;&quot;: Specify additional container environment variables in a file(e.g. FOO=bar, one per line)</p>

<p><b>--fifo-dir</b>=&quot;&quot;: Directory used for storing IO FIFOs</p>

<p><b>--gidmap</b>=&quot;&quot;: Run inside a user namespace with the specified GID mapping ranges; specified with the format <b>container-gid:host-gid:length</b></p>

<p><b>--gpus</b>=&quot;&quot;: Add gpus to the container</p>

<p><b>--hostname</b>=&quot;&quot;: Set the container's host name</p>

<p><b>--label</b>=&quot;&quot;: Specify additional labels (e.g. foo=bar)</p>

<p><b>--log-uri</b>=&quot;&quot;: Log uri</p>

<p><b>--memory-limit</b>=&quot;&quot;: Memory limit (in bytes) for the container (default: 0)</p>

<p><b>--mount</b>=&quot;&quot;: Specify additional container mount (e.g. type=bind,src=/tmp,dst=/host,options=rbind:ro)</p>

<p><b>--net-host</b>: Enable host networking for the container</p>

<p><b>--no-pivot</b>: Disable use of pivot-root (linux only)</p>

<p><b>--null-io</b>: Send all IO to /dev/null</p>

<p><b>--pid-file</b>=&quot;&quot;: File path to write the task's pid</p>

<p><b>--platform</b>=&quot;&quot;: Run image for specific platform</p>

<p><b>--privileged</b>: Run privileged container</p>

<p><b>--privileged-without-host-devices</b>: Don't pass all host devices to privileged container</p>

<p><b>--rdt-class</b>=&quot;&quot;: Name of the RDT class to associate the container with. Specifies a Class of Service (CLOS) for cache and memory bandwidth management.</p>

<p><b>--read-only</b>: Set the containers filesystem as readonly</p>

<p><b>--remap-labels</b>: Provide the user namespace ID remapping to the snapshotter via label options; requires snapshotter support</p>

<p><b>--rlimit-nofile</b>=&quot;&quot;: Set RLIMIT_NOFILE (soft:hard)</p>

<p><b>--rm</b>: Remove the container after running, cannot be used with --detach</p>

<p><b>--rootfs</b>: Use custom rootfs that is not managed by containerd snapshotter</p>

<p><b>--rootfs-propagation</b>=&quot;&quot;: Set the propagation of the container rootfs</p>

<p><b>--runc-binary</b>=&quot;&quot;: Specify runc-compatible binary</p>

<p><b>--runc-root</b>=&quot;&quot;: Specify runc-compatible root</p>

<p><b>--runc-systemd-cgroup</b>: Start runc with systemd cgroup manager</p>

<p><b>--runtime</b>=&quot;&quot;: Runtime name or absolute path to runtime binary (default: &quot;io.containerd.runc.v2&quot;)</p>

<p><b>--runtime-config-path</b>=&quot;&quot;: Optional runtime config path</p>

<p><b>--sandbox</b>=&quot;&quot;: Create the container in the given sandbox</p>

<p><b>--seccomp</b>: Enable the default seccomp profile</p>

<p><b>--seccomp-profile</b>=&quot;&quot;: File path to custom seccomp profile. seccomp must be set to true, before using seccomp-profile</p>

<p><b>--snapshotter</b>=&quot;&quot;: Snapshotter name. Empty value stands for the default value.</p>

<p><b>--snapshotter-label</b>=&quot;&quot;: Labels added to the new snapshot for this container.</p>

<p><b>--sync-fs</b>: Synchronize the underlying filesystem containing files when unpack images, false by default</p>

<p><b>--tty, -t</b>: Allocate a TTY for the container</p>

<p><b>--uidmap</b>=&quot;&quot;: Run inside a user namespace with the specified UID mapping ranges; specified with the format <b>container-uid:host-uid:length</b></p>

<p><b>--user, -u</b>=&quot;&quot;: Username or user id, group optional (format: [:])</p>

<p><b>--with-ns</b>=&quot;&quot;: Specify existing Linux namespaces to join at container runtime (format ':')</p>
 <h2>snapshots, snapshot</h2>
<p>Manage snapshots</p>

<p><b>--snapshotter</b>=&quot;&quot;: Snapshotter name. Empty value stands for the default value.</p>
 <h3>commit</h3>
<p>Commit an active snapshot into the provided name</p>
 <h3>diff</h3>
<p>Get the diff of two snapshots. the default second snapshot is the first snapshot's parent.</p>

<p><b>--keep</b>: Keep diff content. up to creator to delete it.</p>

<p><b>--label</b>=&quot;&quot;: Labels to attach to the image</p>

<p><b>--media-type</b>=&quot;&quot;: Media type to use for creating diff (default: &quot;application/vnd.oci.image.layer.v1.tar+gzip&quot;)</p>

<p><b>--ref</b>=&quot;&quot;: Content upload reference to use</p>
 <h3>info</h3>
<p>Get info about a snapshot</p>
 <h3>list, ls</h3>
<p>List snapshots</p>
 <h3>mounts, m, mount</h3>
<p>Mount gets mount commands for the snapshots</p>

<p><b>--temp</b>: Mounts the snapshot mounts as a temp mount and returns a bind mount</p>
 <h3>prepare</h3>
<p>Prepare a snapshot from a committed snapshot</p>

<p><b>--mounts</b>: Print out snapshot mounts as JSON</p>

<p><b>--target, -t</b>=&quot;&quot;: Mount target path, will print mount, if provided</p>
 <h3>delete, del, remove, rm</h3>
<p>Remove snapshots</p>
 <h3>label</h3>
<p>Add labels to content</p>
 <h3>tree</h3>
<p>Display tree view of snapshot branches</p>
 <h3>unpack</h3>
<p>Unpack applies layers from a manifest to a snapshot</p>

<p><b>--snapshotter</b>=&quot;&quot;: Snapshotter name. Empty value stands for the default value.</p>

<p><b>--sync-fs</b>: Synchronize the underlying filesystem containing files when unpack images, false by default</p>
 <h3>usage</h3>
<p>Usage snapshots</p>

<p><b>-b</b>: Display size in bytes</p>
 <h3>view</h3>
<p>Create a read-only snapshot from a committed snapshot</p>

<p><b>--mounts</b>: Print out snapshot mounts as JSON</p>

<p><b>--target, -t</b>=&quot;&quot;: Mount target path, will print mount, if provided</p>
 <h2>tasks, t, task</h2>
<p>Manage tasks</p>
 <h3>attach</h3>
<p>Attach to the IO of a running container</p>
 <h3>checkpoint</h3>
<p>Checkpoint a container</p>

<p><b>--exit</b>: Stop the container after the checkpoint</p>

<p><b>--image-path</b>=&quot;&quot;: Path to criu image files</p>

<p><b>--work-path</b>=&quot;&quot;: Path to criu work files and logs</p>
 <h3>delete, del, remove, rm</h3>
<p>Delete one or more tasks</p>

<p><b>--exec-id</b>=&quot;&quot;: Process ID to kill</p>

<p><b>--force, -f</b>: Force delete task process</p>
 <h3>exec</h3>
<p>Execute additional processes in an existing container</p>

<p><b>--cwd</b>=&quot;&quot;: Working directory of the new process</p>

<p><b>--detach, -d</b>: Detach from the task after it has started execution</p>

<p><b>--exec-id</b>=&quot;&quot;: Exec specific id for the process</p>

<p><b>--fifo-dir</b>=&quot;&quot;: Directory used for storing IO FIFOs</p>

<p><b>--log-uri</b>=&quot;&quot;: Log uri for custom shim logging</p>

<p><b>--tty, -t</b>: Allocate a TTY for the container</p>

<p><b>--user</b>=&quot;&quot;: User id or name</p>
 <h3>list, ls</h3>
<p>List tasks</p>

<p><b>--quiet, -q</b>: Print only the task id</p>
 <h3>kill</h3>
<p>Signal a container (default: SIGTERM)</p>

<p><b>--all, -a</b>: Send signal to all processes inside the container</p>

<p><b>--exec-id</b>=&quot;&quot;: Process ID to kill</p>

<p><b>--signal, -s</b>=&quot;&quot;: Signal to send to the container</p>
 <h3>metrics, metric</h3>
<p>Get a single data point of metrics for a task with the built-in Linux runtime</p>

<p><b>--format</b>=&quot;&quot;: &quot;table&quot; or &quot;json&quot; (default: &quot;table&quot;)</p>
 <h3>pause</h3>
<p>Pause an existing container</p>
 <h3>ps</h3>
<p>List processes for container</p>
 <h3>resume</h3>
<p>Resume a paused container</p>
 <h3>start</h3>
<p>Start a container that has been created</p>

<p><b>--detach, -d</b>: Detach from the task after it has started execution</p>

<p><b>--fifo-dir</b>=&quot;&quot;: Directory used for storing IO FIFOs</p>

<p><b>--log-uri</b>=&quot;&quot;: Log uri</p>

<p><b>--no-pivot</b>: Disable use of pivot-root (linux only)</p>

<p><b>--null-io</b>: Send all IO to /dev/null</p>

<p><b>--pid-file</b>=&quot;&quot;: File path to write the task's pid</p>
 <h2>install</h2>
<p>Install a new package</p>

<p><b>--libs, -l</b>: Install libs from the image</p>

<p><b>--path</b>=&quot;&quot;: Set an optional install path other than the managed opt directory</p>

<p><b>--replace, -r</b>: Replace any binaries or libs in the opt directory</p>
 <h2>oci</h2>
<p>OCI tools</p>
 <h3>spec</h3>
<p>See the output of the default OCI spec</p>

<p><b>--platform</b>=&quot;&quot;: Platform of the spec to print (Examples: 'linux/arm64', 'windows/amd64')</p>
 <h2>sandboxes, sandbox, sb, s</h2>
<p>Manage sandboxes</p>
 <h3>run, create, c, r</h3>
<p>Run a new sandbox</p>

<p><b>--runtime</b>=&quot;&quot;: Runtime name (default: &quot;io.containerd.runc.v2&quot;)</p>
 <h3>list, ls</h3>
<p>List sandboxes</p>

<p><b>--filters</b>=&quot;&quot;: The list of filters to apply when querying sandboxes from the store</p>
 <h3>remove, rm</h3>
<p>Remove sandboxes</p>

<p><b>--force, -f</b>: Ignore shutdown errors when removing sandbox</p>
 <h3>info, i</h3>
<p>Get info about a sandbox</p>
 <h2>info</h2>
<p>Print the server info</p>
 <h2>deprecations</h2> <h3>list</h3>
<p>Print warnings for deprecations</p>

<p><b>--format</b>=&quot;&quot;: output format to use (Examples: 'default', 'json')</p>
 <h2>shim</h2>
<p>Interact with a shim directly</p>

<p><b>--id</b>=&quot;&quot;: shim ID</p>

<p><b>--shim-address</b>=&quot;&quot;: shim address (default: computed from shim ID)</p>
 <h3>delete</h3>
<p>Delete a container with a task</p>
 <h3>exec</h3>
<p>Exec a new process in the task's container</p>

<p><b>--attach, -a</b>: Stay attached to the container and open the fifos</p>

<p><b>--cwd</b>=&quot;&quot;: Current working directory</p>

<p><b>--env, -e</b>=&quot;&quot;: Add environment vars</p>

<p><b>--spec</b>=&quot;&quot;: Runtime spec</p>

<p><b>--stderr</b>=&quot;&quot;: Specify the path to the stderr fifo</p>

<p><b>--stdin</b>=&quot;&quot;: Specify the path to the stdin fifo</p>

<p><b>--stdout</b>=&quot;&quot;: Specify the path to the stdout fifo</p>

<p><b>--tty, -t</b>: Enable tty support</p>
 <h3>start</h3>
<p>Start a container with a task</p>
 <h3>state</h3>
<p>Get the state of all main process of the task</p>

<p><b>--api-version</b>=&quot;&quot;: shim API version {2,3} (default: 3)</p>

<p><b>--task-id, -t</b>=&quot;&quot;: task ID</p>
 <h3>shutdown</h3>
<p>Shutdown shim if there is no active container</p>

<p><b>--api-version</b>=&quot;&quot;: shim API version {2,3} (default: 3)</p>
 <h3>pprof</h3>
<p>Provide golang pprof outputs for containerd-shim</p>
 <h3>block</h3>
<p>Goroutine blocking profile</p>

<p><b>--debug</b>=&quot;&quot;: Output format, value = 0: binary, value &gt; 0: plaintext (default: 0)</p>
 <h3>goroutines</h3>
<p>Print goroutine stack dump</p>

<p><b>--debug</b>=&quot;&quot;: Output format, value = 0: binary, value &gt; 0: plaintext (default: 2)</p>
 <h3>heap</h3>
<p>Dump heap profile</p>

<p><b>--debug</b>=&quot;&quot;: Output format, value = 0: binary, value &gt; 0: plaintext (default: 0)</p>
 <h3>profile</h3>
<p>CPU profile</p>

<p><b>--debug</b>=&quot;&quot;: Output format, value = 0: binary, value &gt; 0: plaintext (default: 0)</p>

<p><b>--seconds, -s</b>=&quot;&quot;: Duration for collection (seconds) (default: 30s)</p>
 <h3>threadcreate</h3>
<p>Goroutine thread creating profile</p>

<p><b>--debug</b>=&quot;&quot;: Output format, value = 0: binary, value &gt; 0: plaintext (default: 0)</p>
 <h3>trace</h3>
<p>Collect execution trace</p>

<p><b>--debug</b>=&quot;&quot;: Output format, value = 0: binary, value &gt; 0: plaintext (default: 0)</p>

<p><b>--seconds, -s</b>=&quot;&quot;: Trace time (seconds) (default: 5s)</p>
