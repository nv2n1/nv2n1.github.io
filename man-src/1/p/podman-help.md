---
title: "podman-help(1)"
name: "podman-help"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-help/"
description: "podman – Simple management tool for pods, containers and images"
---

<p>podman – Simple management tool for pods, containers and images</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman [options] command</code></pre><h2>DESCRIPTION</h2>
<p>Podman (Pod Manager) is a fully featured container engine that is a simple daemonless tool. Podman provides a Docker-CLI comparable command line that eases the transition from other container engines and allows the management of pods, containers and images. Simply put: <b>alias docker=podman</b>. Most Podman commands can be run as a regular user, without requiring additional privileges.</p>

<p>Podman uses Buildah(1) internally to create container images. Both tools share image (not container) storage, hence each can use or manipulate images (but not containers) created by the other.</p>

<p>Default settings for flags are defined in <b>containers.conf</b>. Most settings for Remote connections use the server's containers.conf, except when documented in man pages.</p>

<p>To manage containers, pods, volumes, networks, and images declaratively via systemd, use quadlet files. See <b>podman-quadlet</b>(1) and <b>podman-systemd.unit</b>(5).</p>

<p><b>podman [GLOBAL OPTIONS]</b></p>
 <h2>GLOBAL OPTIONS</h2> <h3><b>--cdi-spec-dir</b>=<i>path</i></h3>
<p>The CDI spec directory path (may be set multiple times). Default path is <b>/etc/cdi</b>.</p>
 <h3><b>--cgroup-manager</b>=<i>manager</i></h3>
<p>The CGroup manager to use for container cgroups. Supported values are <b>cgroupfs</b> or <b>systemd</b>. Default is <i>systemd</i> unless overridden in the containers.conf file.</p>

<p>Note: Setting this flag can cause certain commands to break when called on containers previously created by the other CGroup manager type. Note: CGroup manager is not supported in rootless mode when using CGroups Version V1.</p>
 <h3><b>--config</b></h3>
<p>Location of config file. Mainly for docker compatibility, only the authentication parts of the config are supported.</p>
 <h3><b>--conmon</b></h3>
<p>Path of the conmon binary (Default path is configured in <b>containers.conf</b>)</p>
 <h3><b>--connection</b>, <b>-c</b></h3>
<p>Connection to use for remote podman, including Mac and Windows (excluding WSL2) machines, (Default connection is configured in <b>containers.conf</b>) Setting this option switches the <b>--remote</b> option to true. Remote connections use local containers.conf for default.</p>
 <h3><b>--events-backend</b>=<i>type</i></h3>
<p>Backend to use for storing events. Allowed values are <b>file</b>, <b>journald</b>, and <b>none</b>. When <i>file</i> is specified, the events are stored under <b>&lt;tmpdir&gt;/events/events.log</b> (see <b>--tmpdir</b> below).</p>
 <h3><b>--help</b>, <b>-h</b></h3>
<p>Print usage statement</p>
 <h3><b>--hooks-dir</b>=<i>path</i></h3>
<p>Each <b>*.json</b> file in the path configures a hook for Podman containers. For more details on the syntax of the JSON files and the semantics of hook injection, see <b>oci-hooks(5)</b>. Podman and libpod currently support both the 1.0.0 and 0.1.0 hook schemas, although the 0.1.0 schema is deprecated.</p>

<p>This option may be set multiple times; paths from later options have higher precedence (<b>oci-hooks(5)</b> discusses directory precedence).</p>

<p>For the annotation conditions, libpod uses any annotations set in the generated OCI configuration.</p>

<p>For the bind-mount conditions, only mounts explicitly requested by the caller via <b>--volume</b> are considered. Bind mounts that libpod inserts by default (e.g. <b>/dev/shm</b>) are not considered.</p>

<p>If <b>--hooks-dir</b> is unset for root callers, Podman and libpod currently default to <b>/usr/share/containers/oci/hooks.d</b> and <b>/etc/containers/oci/hooks.d</b> in order of increasing precedence. Using these defaults is deprecated. Migrate to explicitly setting <b>--hooks-dir</b>.</p>

<p>Podman and libpod currently support an additional <b>precreate</b> state which is called before the runtime's <b>create</b> operation. Unlike the other stages, which receive the container state on their standard input, <b>precreate</b> hooks receive the proposed runtime configuration on their standard input. They may alter that configuration as they see fit, and write the altered form to their standard output.</p>

<p><b>WARNING</b>: the <b>precreate</b> hook allows powerful changes to occur, such as adding additional mounts to the runtime configuration. That power also makes it easy to break things. Before reporting libpod errors, try running a container with <b>precreate</b> hooks disabled to see if the problem is due to one of the hooks.</p>
 <h3><b>--identity</b>=<i>path</i></h3>
<p>Path to ssh identity file. If the identity file has been encrypted, podman prompts the user for the passphrase. If no identity file is provided and no user is given, podman defaults to the user running the podman command. Podman prompts for the login password on the remote server.</p>

<p>Identity value resolution precedence: <br/> - command line value <br/> - environment variable <b>CONTAINER_SSHKEY</b>, if <b>CONTAINER_HOST</b> is found <br/> - <b>containers.conf</b> Remote connections use local containers.conf for default.</p>
 <h3><b>--imagestore</b>=<i>path</i></h3>
<p>Path of the imagestore where images are stored. By default, the storage library stores all the images in the graphroot but if an imagestore is provided, then the storage library will store newly pulled images in the provided imagestore and keep using the graphroot for everything else. If the user is using the overlay driver, then the images which were already part of the graphroot will still be accessible.</p>

<p>This will override <i>imagestore</i> option in <b>containers-storage.conf(5)</b>, refer to <b>containers-storage.conf(5)</b> for more details.</p>
 <h3><b>--log-level</b>=<i>level</i></h3>
<p>Log messages at and above specified level: <b>debug</b>, <b>info</b>, <b>warn</b>, <b>error</b>, <b>fatal</b> or <b>panic</b> (default: <i>warn</i>)</p>
 <h3><b>--module</b>=<i>path</i></h3>
<p>Load the specified <b>containers.conf(5)</b> module. Can be an absolute or relative path. Please refer to <b>containers.conf(5)</b> for details.</p>

<p>This flag is not supported on the remote client, including Mac and Windows (excluding WSL2) machines. Further note that the flag is a root-level flag and must be specified before any Podman sub-command.</p>
 <h3><b>--network-cmd-path</b>=<i>path</i></h3>
<p>Path to the <b>slirp4netns(1)</b> command binary to use for setting up a slirp4netns network. If &quot;&quot; is used, then the binary will first be searched using the <b>helper_binaries_dir</b> option in <b>containers.conf</b>, and second using the <b>$PATH</b> environment variable. <b>Note:</b> This option is deprecated and will be removed with Podman 6.0. Use the <b>helper_binaries_dir</b> option in <b>containers.conf</b> instead.</p>
 <h3><b>--network-config-dir</b>=<i>directory</i></h3>
<p>Path to the directory where network configuration files are located. For the netavark backend &quot;/etc/containers/networks&quot; is used as root and &quot;$graphroot/networks&quot; as rootless. For the CNI backend the default is &quot;/etc/cni/net.d&quot; as root and &quot;$HOME/.config/cni/net.d&quot; as rootless. CNI is deprecated and will be removed in the next major Podman version 5.0 in preference of Netavark.</p>
 <h3><b>--out</b>=<i>path</i></h3>
<p>Redirect the output of podman to the specified path without affecting the container output or its logs. This parameter can be used to capture the output from any of podman's commands directly into a file and enable suppression of podman's output by specifying /dev/null as the path. To explicitly disable the container logging, the <b>--log-driver</b> option should be used.</p>
 <h3><b>--remote</b>, <b>-r</b></h3>
<p>When true, access to the Podman service is remote. Defaults to false. Settings can be modified in the containers.conf file. If the CONTAINER_HOST environment variable is set, the <b>--remote</b> option defaults to true.</p>
 <h3><b>--root</b>=<i>value</i></h3>
<p>Storage root dir in which data, including images, is stored (default: &quot;/var/lib/containers/storage&quot; for UID 0, &quot;$HOME/.local/share/containers/storage&quot; for other users). Default root dir configured in <b>containers-storage.conf(5)</b>.</p>

<p>Overriding this option causes the <i>storage-opt</i> settings in <b>containers-storage.conf(5)</b> to be ignored. The user must specify additional options via the <b>--storage-opt</b> flag.</p>
 <h3><b>--runroot</b>=<i>value</i></h3>
<p>Storage state directory where all state information is stored (default: &quot;/run/containers/storage&quot; for UID 0, &quot;/run/user/$UID/run&quot; for other users). Default state dir configured in <b>containers-storage.conf(5)</b>.</p>
 <h3><b>--runtime</b>=<i>value</i></h3>
<p>Name of the OCI runtime as specified in containers.conf or absolute path to the OCI compatible binary used to run containers.</p>
 <h3><b>--runtime-flag</b>=<i>flag</i></h3>
<p>Adds global flags for the container runtime. To list the supported flags, please consult the manpages of the selected container runtime (<b>runc</b> is the default runtime, the manpage to consult is <b><a href="/docs/linux/man/8-runc/">runc</a>(8)</b>. When the machine is configured for cgroup V2, the default runtime is <b>crun</b>, the manpage to consult is <b>crun(8)</b>.).</p>

<p>Default runtime flags can be added in containers.conf.</p>

<p>Note: Do not pass the leading <b>--</b> to the flag. To pass the runc flag <b>--log-format json</b> to podman build, the option given can be <b>--runtime-flag log-format=json</b>.</p>
 <h3><b>--ssh</b>=<i>value</i></h3>
<p>This option allows the user to change the ssh mode, meaning that rather than using the default <b>golang</b> mode, one can instead use <b>--ssh=native</b> to use the installed ssh binary and config file declared in containers.conf.</p>
 <h3><b>--storage-driver</b>=<i>value</i></h3>
<p>Storage driver. The default storage driver is configured in <b>containers-storage.conf(5)</b>. The <b>STORAGE_DRIVER</b> environment variable overrides the default. The --storage-driver specified driver overrides all.</p>

<p>Overriding this option causes the <i>storage-opt</i> settings in <b>containers-storage.conf(5)</b> to be ignored. The user must specify additional options via the <b>--storage-opt</b> flag.</p>
 <h3><b>--storage-opt</b>=<i>value</i></h3>
<p>Specify a storage driver option. Default storage driver options are configured in <b>containers-storage.conf(5)</b>. The <b>STORAGE_OPTS</b> environment variable overrides the default. The --storage-opt specified options override all. Specify --storage-opt=&quot;&quot; so no storage options is used.</p>
 <h3><b>--syslog</b></h3>
<p>Output logging information to syslog as well as the console (default <i>false</i>).</p>

<p>On remote clients, including Mac and Windows (excluding WSL2) machines, logging is directed to the file $HOME/.config/containers/podman.log.</p>
 <h3><b>--tls-ca</b>=<i>path</i></h3>
<p>Path to a PEM file containing the certificate authority bundle to verify the server's certificate against.</p>
 <h3><b>--tls-cert</b>=<i>path</i></h3>
<p>Path to a PEM file containing the TLS client certificate to present to the server. <b>--tls-key</b> must also be provided.</p>
 <h3><b>--tls-key</b>=<i>path</i></h3>
<p>Path to a PEM file containing the private key matching <b>--tls-cert</b>. <b>--tls-cert</b> must also be provided.</p>
 <h3><b>--tmpdir</b>=<i>path</i></h3>
<p>Path to the tmp directory, for libpod runtime content. Defaults to <b>$XDG_RUNTIME_DIR/libpod/tmp</b> as rootless and <b>/run/libpod/tmp</b> as rootful.</p>

<p>NOTE --tmpdir is not used for the temporary storage of downloaded images. Use the environment variable <b>TMPDIR</b> to change the temporary storage location of downloaded container images. Podman defaults to use <b>/var/tmp</b>.</p>
 <h3><b>--transient-store</b></h3>
<p>Enables a global transient storage mode where all container metadata is stored on non-persistent media (i.e. in the location specified by <b>--runroot</b>). This mode allows starting containers faster, as well as guaranteeing a fresh state on boot in case of unclean shutdowns or other problems. However it is not compatible with a traditional model where containers persist across reboots.</p>

<p>Default value for this is configured in <b>containers-storage.conf(5)</b>.</p>
 <h3><b>--url</b>=<i>value</i></h3>
<p>URL to access Podman service (default from <b>containers.conf</b>, rootless <b>unix:///run/user/$UID/podman/podman.sock</b> or as root <b>unix:///run/podman/podman.sock</b>). Setting this option switches the <b>--remote</b> option to true.</p>
<dl> 
<dt>•</dt> 
<dd><b>CONTAINER_HOST</b> is of the format <b>&lt;schema&gt;://[&lt;user[:&lt;password&gt;]@]&lt;host&gt;[:&lt;port&gt;][&lt;path&gt;]</b>  </dd>
</dl>
<p>Details: <br/> - <b>schema</b> is one of: <br/> * <b>ssh</b> (default): a local <a href="/docs/linux/man/7-unix/">unix</a>(7) socket on the named <b>host</b> and <b>port</b>, reachable via SSH <br/> * <b>tcp</b>: an unencrypted, unauthenticated TCP connection to the named <b>host</b> and <b>port</b> <br/> * <b>unix</b>: a local <a href="/docs/linux/man/7-unix/">unix</a>(7) socket at the specified <b>path</b>, or the default for the user <br/> - <b>user</b> defaults to either <b>root</b> or the current running user (<b>ssh</b> only) <br/> - <b>password</b> has no default (<b>ssh</b> only) <br/> - <b>host</b> must be provided and is either the IP or name of the machine hosting the Podman service (<b>ssh</b> and <b>tcp</b>) <br/> - <b>port</b> defaults to 22 (<b>ssh</b> and <b>tcp</b>) <br/> - <b>path</b> defaults to either <b>/run/podman/podman.sock</b>, or <b>/run/user/$UID/podman/podman.sock</b> if running rootless (<b>unix</b>), or must be explicitly specified (<b>ssh</b>)</p>

<p>URL value resolution precedence: <br/> - command line value <br/> - environment variable <b>CONTAINER_HOST</b> <br/> - <b>engine.service_destinations</b> table in containers.conf, excluding the /usr/share/containers directory <br/> - <b>unix:///run/podman/podman.sock</b></p>

<p>Remote connections use local containers.conf for default.</p>

<p>Some example URL values in valid formats: <br/> - <b>unix:///run/podman/podman.sock</b> <br/> - <b>unix:///run/user/$UID/podman/podman.sock</b> <br/> - <b>ssh://notroot@localhost:22/run/user/$UID/podman/podman.sock</b> <br/> - <b>ssh://root@localhost:22/run/podman/podman.sock</b> <br/> - <b>tcp://localhost:34451</b> <br/> - <b>tcp://127.0.0.1:34451</b></p>
 <h3><b>--version</b>, <b>-v</b></h3>
<p>Print the version</p>
 <h3><b>--volumepath</b>=<i>value</i></h3>
<p>Volume directory where builtin volume information is stored (default: &quot;/var/lib/containers/storage/volumes&quot; for UID 0, &quot;$HOME/.local/share/containers/storage/volumes&quot; for other users). Default volume path can be overridden in <b>containers.conf</b>.</p>
 <h2>Environment Variables</h2>
<p>Podman can set up environment variables from env of [engine] table in containers.conf. These variables can be overridden by passing environment variables before the <b>podman</b> commands.</p>
 <h3><b>CONTAINERS_CONF</b></h3>
<p>Set default locations of containers.conf file</p>
 <h3><b>CONTAINERS_REGISTRIES_CONF</b></h3>
<p>Set default location of the registries.conf file.</p>
 <h3><b>CONTAINERS_STORAGE_CONF</b></h3>
<p>Set default location of the storage.conf file.</p>
 <h3><b>CONTAINER_CONNECTION</b></h3>
<p>Override default <b>--connection</b> value to access Podman service. Automatically enables the --remote option.</p>
 <h3><b>CONTAINER_HOST</b></h3>
<p>Set default <b>--url</b> value to access Podman service. Automatically enables --remote option.</p>
 <h3><b>CONTAINER_SSHKEY</b></h3>
<p>Set default <b>--identity</b> path to ssh key file value used to access Podman service.</p>
 <h3><b>PODMAN_CONNECTIONS_CONF</b></h3>
<p>The path to the file where the system connections and farms created with <b>podman system connection add</b> and <b>podman farm add</b> are stored, by default it uses <b>~/.config/containers/podman-connections.json</b>.</p>
 <h3><b>STORAGE_DRIVER</b></h3>
<p>Set default <b>--storage-driver</b> value.</p>
 <h3><b>STORAGE_OPTS</b></h3>
<p>Set default <b>--storage-opt</b> value.</p>
 <h3><b>TMPDIR</b></h3>
<p>Set the temporary storage location of downloaded container images. Podman defaults to use <b>/var/tmp</b>.</p>
 <h3><b>XDG_CONFIG_HOME</b></h3>
<p>In Rootless mode configuration files are read from <b>XDG_CONFIG_HOME</b> when specified, otherwise in the home directory of the user under <b>$HOME/.config/containers</b>.</p>
 <h3><b>XDG_DATA_HOME</b></h3>
<p>In Rootless mode images are pulled under <b>XDG_DATA_HOME</b> when specified, otherwise in the home directory of the user under <b>$HOME/.local/share/containers/storage</b>.</p>
 <h3><b>XDG_RUNTIME_DIR</b></h3>
<p>In Rootless mode temporary configuration data is stored in <b>${XDG_RUNTIME_DIR}/containers</b>.</p>
 <h2>Remote Access</h2>
<p>The Podman command can be used with remote services using the <b>--remote</b> flag. Connections can be made using local unix domain sockets, ssh or directly to tcp sockets. When specifying the podman --remote flag, only the global options <b>--url</b>, <b>--identity</b>, <b>--log-level</b>, <b>--connection</b> are used.</p>

<p>Connection information can also be managed using the containers.conf file.</p>
 <h2>Exit Codes</h2>
<p>The exit code from <b>podman</b> gives information about why the container failed to run or why it exited. When <b>podman</b> commands exit with a non-zero code, the exit codes follow the <b>chroot</b> standard, see below:</p>

<p><b>125</b> The error is with podman <b></b><i>itself</i><b></b><i></i></p>

<pre>$ podman run --foo busybox; echo $?
Error: unknown flag: --foo
125
</pre>

<p><b>126</b> Executing a <i>container command</i> and the <i>command</i> cannot be invoked</p>

<pre>$ podman run busybox /etc; echo $?
Error: container_linux.go:346: starting container process caused &quot;exec: \&quot;/etc\&quot;: permission denied&quot;: OCI runtime error
126
</pre>

<p><b>127</b> Executing a <i>container command</i> and the <i>command</i> cannot be found</p>

<pre>$ podman run busybox foo; echo $?
Error: container_linux.go:346: starting container process caused &quot;exec: \&quot;foo\&quot;: executable file not found in $PATH&quot;: OCI runtime error
127
</pre>

<p><b>Exit code</b> otherwise, <b>podman</b> returns the exit code of the <i>container command</i></p>

<pre>$ podman run busybox /bin/sh -c 'exit 3'; echo $?
3
</pre>
 <h2>COMMANDS</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Command</b></td> <td><b>Description</b></td> </tr> <tr> <td>podman-artifact(1)</td> <td>Manage OCI artifacts.</td> </tr> <tr> <td>podman-attach(1)</td> <td>Attach to a running container.</td> </tr> <tr> <td>podman-auto-update(1)</td> <td>Auto update containers according to their auto-update policy</td> </tr> <tr> <td>podman-build(1)</td> <td>Build a container image using a Containerfile.</td> </tr> <tr> <td>podman-farm(1)</td> <td>Farm out builds to machines running podman for different architectures</td> </tr> <tr> <td>podman-commit(1)</td> <td>Create new image based on the changed container.</td> </tr> <tr> <td>podman-completion(1)</td> <td>Generate shell completion scripts</td> </tr> <tr> <td>podman-compose(1)</td> <td>Run Compose workloads via an external compose provider.</td> </tr> <tr> <td>podman-container(1)</td> <td>Manage containers.</td> </tr> <tr> <td>podman-cp(1)</td> <td>Copy files/folders between a container and the local filesystem.</td> </tr> <tr> <td>podman-create(1)</td> <td>Create a new container.</td> </tr> <tr> <td>podman-diff(1)</td> <td>Inspect changes on a container or image's filesystem.</td> </tr> <tr> <td>podman-events(1)</td> <td>Monitor Podman events</td> </tr> <tr> <td>podman-exec(1)</td> <td>Execute a command in a running container.</td> </tr> <tr> <td>podman-export(1)</td> <td>Export a container's filesystem contents as a tar archive.</td> </tr> <tr> <td>podman-generate(1)</td> <td>Generate structured data based on containers, pods or volumes.</td> </tr> <tr> <td>podman-healthcheck(1)</td> <td>Manage healthchecks for containers</td> </tr> <tr> <td>podman-history(1)</td> <td>Show the history of an image.</td> </tr> <tr> <td>podman-image(1)</td> <td>Manage images.</td> </tr> <tr> <td>podman-images(1)</td> <td>List images in local storage.</td> </tr> <tr> <td>podman-import(1)</td> <td>Import a tarball and save it as a filesystem image.</td> </tr> <tr> <td>podman-info(1)</td> <td>Display Podman related system information.</td> </tr> <tr> <td>podman-init(1)</td> <td>Initialize one or more containers</td> </tr> <tr> <td>podman-inspect(1)</td> <td>Display artifact, container, image, volume, network, or pod's configuration.</td> </tr> <tr> <td>podman-kill(1)</td> <td>Kill the main process in one or more containers.</td> </tr> <tr> <td>podman-load(1)</td> <td>Load image(s) from a tar archive into container storage.</td> </tr> <tr> <td>podman-login(1)</td> <td>Log in to a container registry.</td> </tr> <tr> <td>podman-logout(1)</td> <td>Log out of a container registry.</td> </tr> <tr> <td>podman-logs(1)</td> <td>Display the logs of one or more containers.</td> </tr> <tr> <td>podman-machine(1)</td> <td>Manage Podman's virtual machine</td> </tr> <tr> <td>podman-manifest(1)</td> <td>Create and manipulate manifest lists and image indexes.</td> </tr> <tr> <td>podman-mount(1)</td> <td>Mount a working container's root filesystem.</td> </tr> <tr> <td>podman-network(1)</td> <td>Manage Podman networks.</td> </tr> <tr> <td>podman-pause(1)</td> <td>Pause one or more containers.</td> </tr> <tr> <td>podman-kube(1)</td> <td>Play containers, pods or volumes based on a structured input file.</td> </tr> <tr> <td>podman-pod(1)</td> <td>Management tool for groups of containers, called pods.</td> </tr> <tr> <td>podman-port(1)</td> <td>List port mappings for a container.</td> </tr> <tr> <td>podman-ps(1)</td> <td>Print out information about containers.</td> </tr> <tr> <td>podman-pull(1)</td> <td>Pull an image from a registry.</td> </tr> <tr> <td>podman-push(1)</td> <td>Push an image, manifest list or image index from local storage to elsewhere.</td> </tr> <tr> <td>podman-quadlet(1)</td> <td>Allows users to manage Quadlets.</td> </tr> <tr> <td>podman-rename(1)</td> <td>Rename an existing container.</td> </tr> <tr> <td>podman-restart(1)</td> <td>Restart one or more containers.</td> </tr> <tr> <td>podman-rm(1)</td> <td>Remove one or more containers.</td> </tr> <tr> <td>podman-rmi(1)</td> <td>Remove one or more locally stored images.</td> </tr> <tr> <td>podman-run(1)</td> <td>Run a command in a new container.</td> </tr> <tr> <td>podman-save(1)</td> <td>Save image(s) to an archive.</td> </tr> <tr> <td>podman-search(1)</td> <td>Search a registry for an image.</td> </tr> <tr> <td>podman-secret(1)</td> <td>Manage podman secrets.</td> </tr> <tr> <td>podman-start(1)</td> <td>Start one or more containers.</td> </tr> <tr> <td>podman-stats(1)</td> <td>Display a live stream of one or more container's resource usage statistics.</td> </tr> <tr> <td>podman-stop(1)</td> <td>Stop one or more running containers.</td> </tr> <tr> <td>podman-system(1)</td> <td>Manage podman.</td> </tr> <tr> <td>podman-tag(1)</td> <td>Add an additional name to a local image.</td> </tr> <tr> <td>podman-top(1)</td> <td>Display the running processes of a container.</td> </tr> <tr> <td>podman-unmount(1)</td> <td>Unmount a working container's root filesystem.</td> </tr> <tr> <td>podman-unpause(1)</td> <td>Unpause one or more containers.</td> </tr> <tr> <td>podman-unshare(1)</td> <td>Run a command inside of a modified user namespace.</td> </tr> <tr> <td>podman-untag(1)</td> <td>Remove one or more names from a locally-stored image.</td> </tr> <tr> <td>podman-update(1)</td> <td>Update the configuration of a given container.</td> </tr> <tr> <td>podman-version(1)</td> <td>Display the Podman version information.</td> </tr> <tr> <td>podman-volume(1)</td> <td>Simple management tool for volumes.</td> </tr> <tr> <td>podman-wait(1)</td> <td>Wait on one or more containers to stop and print their exit codes.</td> </tr>
</table>
 <h2>CONFIGURATION FILES</h2>
<p><b>containers.conf</b> (<b>/usr/share/containers/containers.conf</b>, <b>/etc/containers/containers.conf</b>, <b>$HOME/.config/containers/containers.conf</b>)</p>

<p>Podman has builtin defaults for command line options. These defaults can be overridden using the containers.conf configuration files.</p>

<p>Distributions ship the <b>/usr/share/containers/containers.conf</b> file with their default settings. Administrators can override fields in this file by creating the <b>/etc/containers/containers.conf</b> file. Users can further modify defaults by creating the <b>$HOME/.config/containers/containers.conf</b> file. Podman merges its builtin defaults with the specified fields from these files, if they exist. Fields specified in the users file override the administrator's file, which overrides the distribution's file, which override the built-in defaults.</p>

<p>Podman uses builtin defaults if no containers.conf file is found.</p>

<p>If the <b>CONTAINERS_CONF</b> environment variable is set, then its value is used for the containers.conf file rather than the default.</p>

<p><b>mounts.conf</b> (<b>/usr/share/containers/mounts.conf</b>)</p>

<p>The mounts.conf file specifies volume mount directories that are automatically mounted inside containers when executing the <b>podman run</b> or <b>podman start</b> commands. Administrators can override the defaults file by creating <b>/etc/containers/mounts.conf</b>.</p>

<p>When Podman runs in rootless mode, the file <b>$HOME/.config/containers/mounts.conf</b> overrides the default if it exists. For details, see containers-mounts.conf(5).</p>

<p><b>policy.json</b> (<b>/etc/containers/policy.json</b>, <b>$HOME/.config/containers/policy.json</b>)</p>

<p>Signature verification policy files are used to specify policy, e.g. trusted keys, applicable when deciding whether to accept an image, or individual signatures of that image, as valid. For details, see containers-policy.json(5).</p>

<p><b>registries.conf</b> (<b>/etc/containers/registries.conf</b>, <b>$HOME/.config/containers/registries.conf</b>)</p>

<p>registries.conf is the configuration file which specifies which container registries is consulted when completing image names which do not include a registry or domain portion.</p>

<p>Non root users of Podman can create the <b>$HOME/.config/containers/registries.conf</b> file to be used instead of the system defaults.</p>

<p>If the <b>CONTAINERS_REGISTRIES_CONF</b> environment variable is set, then its value is used for the registries.conf file rather than the default.</p>

<p><b>storage.conf</b> (<b>/etc/containers/storage.conf</b>, <b>$HOME/.config/containers/storage.conf</b>)</p>

<p>storage.conf is the storage configuration file for all tools using containers/storage</p>

<p>The storage configuration file specifies all of the available container storage options for tools using shared container storage.</p>

<p>When Podman runs in rootless mode, the file <b>$HOME/.config/containers/storage.conf</b> is used instead of the system defaults.</p>

<p>If the <b>CONTAINERS_STORAGE_CONF</b> environment variable is set, then its value is used for the storage.conf file rather than the default.</p>
 <h2>Rootless mode</h2>
<p>Podman can also be used as non-root user. When podman runs in rootless mode, a user namespace is automatically created for the user, defined in <b>/etc/subuid</b> and <b>/etc/subgid</b>.</p>

<p>Containers created by a non-root user are not visible to other users and are not seen or managed by Podman running as root.</p>

<p>It is required to have multiple UIDS/GIDS set for a user. Be sure the user is present in the files <b>/etc/subuid</b> and <b>/etc/subgid</b>.</p>

<p>Execute the following commands to add the ranges to the files</p>

<pre>$ sudo usermod --add-subuids 10000-75535 USERNAME
$ sudo usermod --add-subgids 10000-75535 USERNAME
</pre>

<p>Or just add the content manually.</p>

<pre>$ echo USERNAME:10000:65536 &gt;&gt; /etc/subuid
$ echo USERNAME:10000:65536 &gt;&gt; /etc/subgid
</pre>

<p>See the <b><a href="/docs/linux/man/5-subuid/">subuid</a>(5)</b> and <b><a href="/docs/linux/man/5-subgid/">subgid</a>(5)</b> man pages for more information.</p>

<p>Note: whitespace in any row of <b>/etc/subuid</b> or <b>/etc/subgid</b>, including trailing blanks, may result in no entry failures.</p>

<p>Images are pulled under <b>XDG_DATA_HOME</b> when specified, otherwise in the home directory of the user under <b>.local/share/containers/storage</b>.</p>

<p>Currently slirp4netns or pasta is required to be installed to create a network device, otherwise rootless containers need to run in the network namespace of the host.</p>

<p>In certain environments like HPC (High Performance Computing), users cannot take advantage of the additional UIDs and GIDs from the <b>/etc/subuid</b> and <b>/etc/subgid</b> systems. However, in this environment, rootless Podman can operate with a single UID. To make this work, set the <b>ignore_chown_errors</b> option in the <b>containers-storage.conf(5)</b> file. This option tells Podman when pulling an image to ignore chown errors when attempting to change a file in a container image to match the non-root UID in the image. This means all files get saved as the user's UID. Note this can cause issues when running the container.</p>
 <h3><b>NOTE:</b> Unsupported file systems in rootless mode</h3>
<p>The Overlay file system (OverlayFS) is not supported with kernels prior to 5.12.9 in rootless mode. The fuse-overlayfs package is a tool that provides the functionality of OverlayFS in user namespace that allows mounting file systems in rootless environments. It is recommended to install the fuse-overlayfs package. In rootless mode, Podman automatically uses the fuse-overlayfs program as the mount_program if installed, as long as the <b>$HOME/.config/containers/storage.conf</b> file was not previously created. If storage.conf exists in the homedir, add <b>mount_program = &quot;/usr/bin/fuse-overlayfs&quot;</b> under <b>[storage.options.overlay]</b> to enable this feature.</p>

<p>The Network File System (NFS) and other distributed file systems (for example: Lustre, Spectrum Scale, the General Parallel File System (GPFS)) are not supported when running in rootless mode as these file systems do not understand user namespace. However, rootless Podman can make use of an NFS Homedir by modifying the <b>$HOME/.config/containers/storage.conf</b> to have the <b>graphroot</b> option point to a directory stored on local (Non NFS) storage.</p>
 <h2>SEE ALSO</h2>
<p><b>containers-mounts.conf(5)</b>, <b>containers.conf(5)</b>, <b>containers-registries.conf(5)</b>, <b>containers-storage.conf(5)</b>, <b>buildah(1)</b>, <b>oci-hooks(5)</b>, <b>containers-policy.json(5)</b>, <b><a href="/docs/linux/man/1-crun/">crun</a>(1)</b>, <b><a href="/docs/linux/man/8-runc/">runc</a>(8)</b>, <b><a href="/docs/linux/man/5-subuid/">subuid</a>(5)</b>, <b><a href="/docs/linux/man/5-subgid/">subgid</a>(5)</b>, <b>slirp4netns(1)</b>, <b>pasta(1)</b>, <b>conmon(8)</b>, <b>podman-quadlet(1)</b>, <b>podman-systemd.unit(5)</b></p>
 <h3>Troubleshooting</h3>
<p>See podman-troubleshooting(7) for solutions to common issues.</p>

<p>See podman-rootless(7) for rootless issues.</p>
 <h2>HISTORY</h2>
<p>Dec 2016, Originally compiled by Dan Walsh dwalsh@redhat.com ⟨mailto:dwalsh@redhat.com⟩</p>
