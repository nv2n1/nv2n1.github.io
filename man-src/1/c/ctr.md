---

title: "ctr(1)"
name: "ctr"
section: "1"
letter: "c"
url: "/docs/linux/man/1-ctr/"
description: "ctr"
---

<p>ctr is an unsupported debug and administrative client for interacting with the containerd daemon. Because it is unsupported, the commands, options, and operations are not guaranteed to be backward compatible or stable from release to release of the containerd project. </p>

<p> ctr </p>
<h2>SYNOPSIS</h2>
<p> ctr </p>
<dl>
<dd>
<pre><code>
[--address | -a] = [value]
    [--connect - timeout] = [value]
        [--debug]
        [--namespace | -n] = [value]
            [--timeout] = [value]
</code></pre>
</dd></dl>
<p> <code>Usage</code>: </p>
<dl>
<dd>
<pre><code>
ctr[GLOBAL OPTIONS] command[COMMAND OPTIONS][ARGUMENTS...]
</code></pre>
</dd></dl>
<h2>GLOBAL OPTIONS</h2>
<p> <code>--address, -a</code>=&quot;&quot;: address for containerd&#8217;s GRPC server (default: /run/containerd/containerd.sock) </p>
<p> <code>--connect-timeout</code>=&quot;&quot;: timeout for connecting to containerd (default: 0s) </p>
<p> <code>--debug</code>: enable debug output in logs </p>
<p> <code>--namespace, -n</code>=&quot;&quot;: namespace to use with commands (default: default) </p>
<p> <code>--timeout</code>=&quot;&quot;: total timeout for ctr commands (default: 0s) </p>
<h2>COMMANDS</h2>
<h2>plugins, plugin</h2>
<p> provides information about containerd plugins </p>
<h3>list, ls</h3>
<p> lists containerd plugins </p>
<p> <code>--detailed, -d</code>: print detailed information about each plugin </p>
<p> <code>--quiet, -q</code>: print only the plugin ids </p>
<h2>version</h2>
<p> print the client and server versions </p>
<h2>containers, c, container</h2>
<p> manage containers </p>
<h3>create</h3>
<p> create container </p>
<p> <code>--allow-new-privs</code>: turn off OCI spec&#8217;s NoNewPrivileges feature flag </p>
<p> <code>--config, -c</code>=&quot;&quot;: path to the runtime-specific spec config file </p>
<p> <code>--cwd</code>=&quot;&quot;: specify the working directory of the process </p>
<p> <code>--device</code>=&quot;&quot;: add a device to a container </p>
<p> <code>--env</code>=&quot;&quot;: specify additional container environment variables (i.e. FOO=bar) </p>
<p> <code>--env-file</code>=&quot;&quot;: specify additional container environment variables in a file(i.e. FOO=bar, one per line) </p>
<p> <code>--gpus</code>=&quot;&quot;: add gpus to the container (default: 0) </p>
<p> <code>--label</code>=&quot;&quot;: specify additional labels (i.e. foo=bar) </p>
<p> <code>--memory-limit</code>=&quot;&quot;: memory limit (in bytes) for the container (default: 0) </p>
<p> <code>--mount</code>=&quot;&quot;: specify additional container mount (ex: type=bind,src=/tmp,dst=/host,options=rbind:ro) </p>
<p> <code>--net-host</code>: enable host networking for the container </p>
<p> <code>--no-pivot</code>: disable use of pivot-root (linux only) </p>
<p> <code>--pid-file</code>=&quot;&quot;: file path to write the task&#8217;s pid </p>
<p> <code>--privileged</code>: run privileged container </p>
<p> <code>--read-only</code>: set the containers filesystem as readonly </p>
<p> <code>--rootfs</code>: use custom rootfs that is not managed by containerd snapshotter </p>
<p> <code>--runtime</code>=&quot;&quot;: runtime name (default: io.containerd.runc.v2) </p>
<p> <code>--seccomp</code>: enable the default seccomp profile </p>
<p> <code>--snapshotter</code>=&quot;&quot;: snapshotter name. Empty value stands for the default value. </p>
<p> <code>--tty, -t</code>: allocate a TTY for the container </p>
<p> <code>--with-ns</code>=&quot;&quot;: specify existing Linux namespaces to join at container runtime (format &#8216;&lt;nstype&gt;:&lt;path&gt;&#8217;) </p>
<h3>delete, del, rm</h3>
<p> delete one or more existing containers </p>
<p> <code>--keep-snapshot</code>: do not clean up snapshot with container </p>
<h3>info</h3>
<p> get info about a container </p>
<h3>list, ls</h3>
<p> list containers </p>
<p> <code>--quiet, -q</code>: print only the container id </p>
<h3>label</h3>
<p> set and clear labels for a container </p>
<h3>checkpoint</h3>
<p> checkpoint a container </p>
<p> <code>--image</code>: include the image in the checkpoint </p>
<p> <code>--rw</code>: include the rw layer in the checkpoint </p>
<p> <code>--task</code>: checkpoint container task </p>
<h3>restore</h3>
<p> restore a container from checkpoint </p>
<p> <code>--live</code>: restore the runtime and memory data from the checkpoint </p>
<p> <code>--rw</code>: restore the rw layer from the checkpoint </p>
<h2>content</h2>
<p> manage content </p>
<h3>active</h3>
<p> display active transfers </p>
<p> <code>--root</code>=&quot;&quot;: path to content store root (default: /tmp/content) </p>
<p> <code>--timeout, -t</code>=&quot;&quot;: total timeout for fetch (default: 0s) </p>
<h3>delete, del, remove, rm</h3>
<p> permanently delete one or more blobs </p>
<h3>edit</h3>
<p> edit a blob and return a new digest </p>
<p> <code>--editor</code>=&quot;&quot;: select editor (vim, emacs, etc.) </p>
<p> <code>--validate</code>=&quot;&quot;: validate the result against a format (json, mediatype, etc.) </p>
<h3>fetch</h3>
<p> fetch all content for an image into containerd </p>
<p> <code>--all-metadata</code>: Pull metadata for all platforms </p>
<p> <code>--all-platforms</code>: pull content from all platforms </p>
<p> <code>--label</code>=&quot;&quot;: labels to attach to the image </p>
<p> <code>--metadata-only</code>: Pull all metadata including manifests and configs </p>
<p> <code>--plain-http</code>: allow connections using plain HTTP </p>
<p> <code>--platform</code>=&quot;&quot;: Pull content from a specific platform </p>
<p> <code>--refresh</code>=&quot;&quot;: refresh token for authorization server </p>
<p> <code>--skip-verify, -k</code>: skip SSL certificate validation </p>
<p> <code>--user, -u</code>=&quot;&quot;: user[:password] Registry user and password </p>
<h3>fetch-object</h3>
<p> retrieve objects from a remote </p>
<p> <code>--plain-http</code>: allow connections using plain HTTP </p>
<p> <code>--refresh</code>=&quot;&quot;: refresh token for authorization server </p>
<p> <code>--skip-verify, -k</code>: skip SSL certificate validation </p>
<p> <code>--user, -u</code>=&quot;&quot;: user[:password] Registry user and password </p>
<h3>get</h3>
<p> get the data for an object </p>
<h3>ingest</h3>
<p> accept content into the store </p>
<p> <code>--expected-digest</code>=&quot;&quot;: verify content against expected digest </p>
<p> <code>--expected-size</code>=&quot;&quot;: validate against provided size (default: 0) </p>
<h3>list, ls</h3>
<p> list all blobs in the store </p>
<p> <code>--quiet, -q</code>: print only the blob digest </p>
<h3>push-object</h3>
<p> push an object to a remote </p>
<p> <code>--plain-http</code>: allow connections using plain HTTP </p>
<p> <code>--refresh</code>=&quot;&quot;: refresh token for authorization server </p>
<p> <code>--skip-verify, -k</code>: skip SSL certificate validation </p>
<p> <code>--user, -u</code>=&quot;&quot;: user[:password] Registry user and password </p>
<h3>label</h3>
<p> add labels to content </p>
<h2>events, event</h2>
<p> display containerd events </p>
<h2>images, image, i</h2>
<p> manage images </p>
<h3>check</h3>
<p> check that an image has all content available locally </p>
<p> <code>--snapshotter</code>=&quot;&quot;: snapshotter name. Empty value stands for the default value. </p>
<h3>export</h3>
<p> export images </p>
<p> <code>--all-platforms</code>: exports content from all platforms </p>
<p> <code>--platform</code>=&quot;&quot;: Pull content from a specific platform (default: []) </p>
<p> <code>--skip-manifest-json</code>: do not add Docker compatible manifest.json to archive </p>
<h3>import</h3>
<p> import images </p>
<p> <code>--all-platforms</code>: imports content for all platforms, false by default </p>
<p> <code>--base-name</code>=&quot;&quot;: base image name for added images, when provided only images with this name prefix are imported </p>
<p> <code>--compress-blobs</code>: compress uncompressed blobs when creating manifest (Docker format only) </p>
<p> <code>--digests</code>: whether to create digest images (default: false) </p>
<p> <code>--index-name</code>=&quot;&quot;: image name to keep index as, by default index is discarded </p>
<p> <code>--no-unpack</code>: skip unpacking the images, false by default </p>
<p> <code>--snapshotter</code>=&quot;&quot;: snapshotter name. Empty value stands for the default value. </p>
<h3>list, ls</h3>
<p> list images known to containerd </p>
<p> <code>--quiet, -q</code>: print only the image refs </p>
<h3>pull</h3>
<p> pull an image from a remote </p>
<p> <code>--all-metadata</code>: Pull metadata for all platforms </p>
<p> <code>--all-platforms</code>: pull content and metadata from all platforms </p>
<p> <code>--label</code>=&quot;&quot;: labels to attach to the image </p>
<p> <code>--plain-http</code>: allow connections using plain HTTP </p>
<p> <code>--platform</code>=&quot;&quot;: Pull content from a specific platform (default: []) </p>
<p> <code>--refresh</code>=&quot;&quot;: refresh token for authorization server </p>
<p> <code>--skip-verify, -k</code>: skip SSL certificate validation </p>
<p> <code>--snapshotter</code>=&quot;&quot;: snapshotter name. Empty value stands for the default value. </p>
<p> <code>--user, -u</code>=&quot;&quot;: user[:password] Registry user and password </p>
<h3>push</h3>
<p> push an image to a remote </p>
<p> <code>--manifest</code>=&quot;&quot;: digest of manifest </p>
<p> <code>--manifest-type</code>=&quot;&quot;: media type of manifest digest (default: application/vnd.oci.image.manifest.v1+json) </p>
<p> <code>--plain-http</code>: allow connections using plain HTTP </p>
<p> <code>--refresh</code>=&quot;&quot;: refresh token for authorization server </p>
<p> <code>--skip-verify, -k</code>: skip SSL certificate validation </p>
<p> <code>--user, -u</code>=&quot;&quot;: user[:password] Registry user and password </p>
<h3>remove, rm</h3>
<p> remove one or more images by reference </p>
<p> <code>--sync</code>: Synchronously remove image and all associated resources </p>
<h3>tag</h3>
<p> tag an image </p>
<p> <code>--force</code>: force target_ref to be created, regardless if it already exists </p>
<h3>label</h3>
<p> set and clear labels for an image </p>
<p> <code>--replace-all, -r</code>: replace all labels </p>
<h2>leases</h2>
<p> manage leases </p>
<h3>list, ls</h3>
<p> list all active leases </p>
<p> <code>--quiet, -q</code>: print only the blob digest </p>
<h3>create</h3>
<p> create lease </p>
<p> <code>--expires, -x</code>=&quot;&quot;: expiration of lease (0 value will not expire) (default: 24h0m0s) </p>
<p> <code>--id</code>=&quot;&quot;: set the id for the lease, will be generated by default </p>
<h3>delete, rm</h3>
<p> delete a lease </p>
<p> <code>--sync</code>: Synchronously remove leases and all unreferenced resources </p>
<h2>namespaces, namespace, ns</h2>
<p> manage namespaces </p>
<h3>create, c</h3>
<p> create a new namespace </p>
<h3>list, ls</h3>
<p> list namespaces </p>
<p> <code>--quiet, -q</code>: print only the namespace name </p>
<h3>remove, rm</h3>
<p> remove one or more namespaces </p>
<p> <code>--cgroup, -c</code>: delete the namespace&#8217;s cgroup </p>
<h3>label</h3>
<p> set and clear labels for a namespace </p>
<h2>pprof</h2>
<p> provide golang pprof outputs for containerd </p>
<p> <code>--debug-socket, -d</code>=&quot;&quot;: socket path for containerd&#8217;s debug server (default: /run/containerd/debug.sock) </p>
<h3>block</h3>
<p> goroutine blocking profile </p>
<h3>goroutines</h3>
<p> dump goroutine stack dump </p>
<h3>heap</h3>
<p> dump heap profile </p>
<h3>profile</h3>
<p> CPU profile </p>
<p> <code>--seconds, -s</code>=&quot;&quot;: duration for collection (seconds) (default: 30s) </p>
<h3>threadcreate</h3>
<p> goroutine thread creating profile </p>
<h3>trace</h3>
<p> collect execution trace </p>
<p> <code>--seconds, -s</code>=&quot;&quot;: trace time (seconds) (default: 5s) </p>
<h2>run</h2>
<p> run a container </p>
<p> <code>--allow-new-privs</code>: turn off OCI spec&#8217;s NoNewPrivileges feature flag </p>
<p> <code>--cgroup</code>=&quot;&quot;: cgroup path (To disable use of cgroup, set to &quot;&quot; explicitly) </p>
<p> <code>--config, -c</code>=&quot;&quot;: path to the runtime-specific spec config file </p>
<p> <code>--cwd</code>=&quot;&quot;: specify the working directory of the process </p>
<p> <code>--detach, -d</code>: detach from the task after it has started execution </p>
<p> <code>--device</code>=&quot;&quot;: add a device to a container </p>
<p> <code>--env</code>=&quot;&quot;: specify additional container environment variables (i.e. FOO=bar) </p>
<p> <code>--env-file</code>=&quot;&quot;: specify additional container environment variables in a file(i.e. FOO=bar, one per line) </p>
<p> <code>--fifo-dir</code>=&quot;&quot;: directory used for storing IO FIFOs </p>
<p> <code>--gpus</code>=&quot;&quot;: add gpus to the container (default: 0) </p>
<p> <code>--label</code>=&quot;&quot;: specify additional labels (i.e. foo=bar) </p>
<p> <code>--log-uri</code>=&quot;&quot;: log uri </p>
<p> <code>--memory-limit</code>=&quot;&quot;: memory limit (in bytes) for the container (default: 0) </p>
<p> <code>--mount</code>=&quot;&quot;: specify additional container mount (ex: type=bind,src=/tmp,dst=/host,options=rbind:ro) </p>
<p> <code>--net-host</code>: enable host networking for the container </p>
<p> <code>--no-pivot</code>: disable use of pivot-root (linux only) </p>
<p> <code>--null-io</code>: send all IO to /dev/null </p>
<p> <code>--pid-file</code>=&quot;&quot;: file path to write the task&#8217;s pid </p>
<p> <code>--platform</code>=&quot;&quot;: run image for specific platform </p>
<p> <code>--privileged</code>: run privileged container </p>
<p> <code>--read-only</code>: set the containers filesystem as readonly </p>
<p> <code>--rm</code>: remove the container after running </p>
<p> <code>--rootfs</code>: use custom rootfs that is not managed by containerd snapshotter </p>
<p> <code>--runtime</code>=&quot;&quot;: runtime name (default: io.containerd.runc.v2) </p>
<p> <code>--seccomp</code>: enable the default seccomp profile </p>
<p> <code>--snapshotter</code>=&quot;&quot;: snapshotter name. Empty value stands for the default value. </p>
<p> <code>--tty, -t</code>: allocate a TTY for the container </p>
<p> <code>--with-ns</code>=&quot;&quot;: specify existing Linux namespaces to join at container runtime (format &#8216;&lt;nstype&gt;:&lt;path&gt;&#8217;) </p>
<h2>snapshots, snapshot</h2>
<p> manage snapshots </p>
<p> <code>--snapshotter</code>=&quot;&quot;: snapshotter name. Empty value stands for the default value. </p>
<h3>commit</h3>
<p> commit an active snapshot into the provided name </p>
<h3>diff</h3>
<p> get the diff of two snapshots. the default second snapshot is the first snapshot&#8217;s parent. </p>
<p> <code>--keep</code>: keep diff content. up to creator to delete it. </p>
<p> <code>--label</code>=&quot;&quot;: labels to attach to the image </p>
<p> <code>--media-type</code>=&quot;&quot;: media type to use for creating diff (default: application/vnd.oci.image.layer.v1.tar+gzip) </p>
<p> <code>--ref</code>=&quot;&quot;: content upload reference to use </p>
<h3>info</h3>
<p> get info about a snapshot </p>
<h3>list, ls</h3>
<p> list snapshots </p>
<h3>mounts, m, mount</h3>
<p> mount gets mount commands for the snapshots </p>
<h3>prepare</h3>
<p> prepare a snapshot from a committed snapshot </p>
<p> <code>--target, -t</code>=&quot;&quot;: mount target path, will print mount, if provided </p>
<h3>remove, rm</h3>
<p> remove snapshots </p>
<h3>label</h3>
<p> add labels to content </p>
<h3>tree</h3>
<p> display tree view of snapshot branches </p>
<h3>unpack</h3>
<p> unpack applies layers from a manifest to a snapshot </p>
<p> <code>--snapshotter</code>=&quot;&quot;: snapshotter name. Empty value stands for the default value. </p>
<h3>usage</h3>
<p> usage snapshots </p>
<p> <code>-b</code>: display size in bytes </p>
<h3>view</h3>
<p> create a read-only snapshot from a committed snapshot </p>
<p> <code>--target, -t</code>=&quot;&quot;: mount target path, will print mount, if provided </p>
<h2>tasks, t, task</h2>
<p> manage tasks </p>
<h3>attach</h3>
<p> attach to the IO of a running container </p>
<h3>checkpoint</h3>
<p> checkpoint a container </p>
<p> <code>--exit</code>: stop the container after the checkpoint </p>
<p> <code>--image-path</code>=&quot;&quot;: path to criu image files </p>
<p> <code>--work-path</code>=&quot;&quot;: path to criu work files and logs </p>
<h3>delete, rm</h3>
<p> delete one or more tasks </p>
<p> <code>--exec-id</code>=&quot;&quot;: process ID to kill </p>
<p> <code>--force, -f</code>: force delete task process </p>
<h3>exec</h3>
<p> execute additional processes in an existing container </p>
<p> <code>--cwd</code>=&quot;&quot;: working directory of the new process </p>
<p> <code>--detach, -d</code>: detach from the task after it has started execution </p>
<p> <code>--exec-id</code>=&quot;&quot;: exec specific id for the process </p>
<p> <code>--fifo-dir</code>=&quot;&quot;: directory used for storing IO FIFOs </p>
<p> <code>--log-uri</code>=&quot;&quot;: log uri for custom shim logging </p>
<p> <code>--tty, -t</code>: allocate a TTY for the container </p>
<h3>list, ls</h3>
<p> list tasks </p>
<p> <code>--quiet, -q</code>: print only the task id </p>
<h3>kill</h3>
<p> signal a container (default: SIGTERM) </p>
<p> <code>--all, -a</code>: send signal to all processes inside the container </p>
<p> <code>--exec-id</code>=&quot;&quot;: process ID to kill </p>
<p> <code>--signal, -s</code>=&quot;&quot;: signal to send to the container </p>
<h3>pause</h3>
<p> pause an existing container </p>
<h3>ps</h3>
<p> list processes for container </p>
<h3>resume</h3>
<p> resume a paused container </p>
<h3>start</h3>
<p> start a container that have been created </p>
<p> <code>--detach, -d</code>: detach from the task after it has started execution </p>
<p> <code>--fifo-dir</code>=&quot;&quot;: directory used for storing IO FIFOs </p>
<p> <code>--log-uri</code>=&quot;&quot;: log uri </p>
<p> <code>--null-io</code>: send all IO to /dev/null </p>
<p> <code>--pid-file</code>=&quot;&quot;: file path to write the task&#8217;s pid </p>
<h3>metrics, metric</h3>
<p> get a single data point of metrics for a task with the built-in Linux runtime </p>
<p> <code>--format</code>=&quot;&quot;: &quot;table&quot; or &quot;json&quot; (default: table) </p>
<h2>install</h2>
<p> install a new package </p>
<p> <code>--libs, -l</code>: install libs from the image </p>
<p> <code>--path</code>=&quot;&quot;: set an optional install path other than the managed opt directory </p>
<p> <code>--replace, -r</code>: replace any binaries or libs in the opt directory </p>
<h2>shim</h2>
<p> interact with a shim directly </p>
<p> <code>--id</code>=&quot;&quot;: container id </p>
<h3>delete</h3>
<p> delete a container with a task </p>
<h3>exec</h3>
<p> exec a new process in the task&#8217;s container </p>
<p> <code>--attach, -a</code>: stay attached to the container and open the fifos </p>
<p> <code>--cwd</code>=&quot;&quot;: current working directory </p>
<p> <code>--env, -e</code>=&quot;&quot;: add environment vars (default: []) </p>
<p> <code>--spec</code>=&quot;&quot;: runtime spec </p>
<p> <code>--stderr</code>=&quot;&quot;: specify the path to the stderr fifo </p>
<p> <code>--stdin</code>=&quot;&quot;: specify the path to the stdin fifo </p>
<p> <code>--stdout</code>=&quot;&quot;: specify the path to the stdout fifo </p>
<p> <code>--tty, -t</code>: enable tty support </p>
<h3>start</h3>
<p> start a container with a task </p>
<h3>state</h3>
<p> get the state of all the processes of the task </p>
