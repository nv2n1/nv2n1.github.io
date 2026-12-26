---
title: "dockerd(8)"
name: "dockerd"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dockerd/"
description: "dockerd – Enable daemon mode"
---

<p>dockerd – Enable daemon mode</p>

 <h2>SYNOPSIS</h2>
<pre><code>dockerd [--add-runtime[=[]]] [--allow-nondistributable-artifacts[=[]]] [--api-cors-header=[=API-CORS-HEADER]] [--authorization-plugin[=[]]] [-b|--bridge[=BRIDGE]] [--bip[=BIP]] [--cgroup-parent[=[]]] [--config-file[=path]] [--containerd[=SOCKET-PATH]] [--data-root[=/var/lib/docker]] [-D|--debug] [--default-cgroupns-mode[=host]] [--default-gateway[=DEFAULT-GATEWAY]] [--default-gateway-v6[=DEFAULT-GATEWAY-V6]] [--default-address-pool[=DEFAULT-ADDRESS-POOL]] [--default-network-opt[=DRIVER=OPT=VALUE]] [--default-runtime[=runc]] [--default-ipc-mode=MODE] [--default-shm-size[=64MiB]] [--default-ulimit[=[]]] [--dns[=[]]] [--dns-opt[=[]]] [--dns-search[=[]]] [--exec-opt[=[]]] [--exec-root[=/var/run/docker]] [--experimental[=false]] [--feature[=NAME[=true|false]] [--fixed-cidr[=FIXED-CIDR]] [--fixed-cidr-v6[=FIXED-CIDR-V6]] [-G|--group[=docker]] [-H|--host[=[]]] [--help] [--http-proxy[""]] [--https-proxy[""]] [--icc[=true]] [--init[=false]] [--init-path[=""]] [--insecure-registry[=[]]] [--ip[=0.0.0.0]] [--ip-forward[=true]] [--ip-masq[=true]] [--iptables[=true]] [--ipv6] [--isolation[=default]] [-l|--log-level[=info]] [--label[=[]]] [--live-restore[=false]] [--log-driver[=json-file]] [--log-format="text|json"] [--log-opt[=map[]]] [--mtu[=0]] [--max-concurrent-downloads[=3]] [--max-concurrent-uploads[=5]] [--max-download-attempts[=5]] [--no-proxy[""]] [--node-generic-resources[=[]]] [-p|--pidfile[=/var/run/docker.pid]] [--raw-logs] [--registry-mirror[=[]]] [-s|--storage-driver[=STORAGE-DRIVER]] [--seccomp-profile[=SECCOMP-PROFILE-PATH]] [--selinux-enabled] [--shutdown-timeout[=15]] [--storage-opt[=[]]] [--swarm-default-advertise-addr[=IP|INTERFACE]] [--tls] [--tlscacert[=~/.docker/ca.pem]] [--tlscert[=~/.docker/cert.pem]] [--tlskey[=~/.docker/key.pem]] [--tlsverify] [--userland-proxy[=true]] [--userland-proxy-path[=""]] [--userns-remap[=default]] [--validate]</code></pre><h2>DESCRIPTION</h2>
<p><b>dockerd</b> is used for starting the Docker daemon (i.e., to command the daemon to manage images, containers etc). So <b>dockerd</b> is a server, as a daemon.</p>

<p>To run the Docker daemon you can specify <b>dockerd</b>. You can check the daemon options using <b>dockerd --help</b>. Daemon options should be specified after the <b>dockerd</b> keyword in the following format.</p>

<p><b>dockerd [OPTIONS]</b></p>

 <h2>OPTIONS</h2>
<p><b>--add-runtime</b>=[] <br/> Runtimes can be registered with the daemon either via the configuration file or using the <b>--add-runtime</b> command line argument.</p>

<p>The following is an example adding 2 runtimes via the configuration:</p>

<pre>{
	&quot;default-runtime&quot;: &quot;runc&quot;,
	&quot;runtimes&quot;: {
		&quot;runc&quot;: {
			&quot;path&quot;: &quot;runc&quot;
		},
		&quot;custom&quot;: {
			&quot;path&quot;: &quot;/usr/local/bin/my-runc-replacement&quot;,
			&quot;runtimeArgs&quot;: [
				&quot;--debug&quot;
			]
		}
	}
}
</pre>

<p>This is the same example via the command line:</p>

<pre>$ sudo dockerd --add-runtime runc=runc --add-runtime custom=/usr/local/bin/my-runc-replacement
</pre>

<p><b>Note</b>: defining runtime arguments via the command line is not supported.</p>

<p><b>--allow-nondistributable-artifacts</b>=[] <br/> Push nondistributable artifacts to the specified registries.</p>

<p>List can contain elements with CIDR notation to specify a whole subnet.</p>

<p>This option is useful when pushing images containing nondistributable <br/> artifacts to a registry on an air-gapped network so hosts on that network can <br/> pull the images without connecting to another server.</p>

<p><b>Warning</b>: Nondistributable artifacts typically have restrictions on how <br/> and where they can be distributed and shared. Only use this feature to push <br/> artifacts to private registries and ensure that you are in compliance with <br/> any terms that cover redistributing nondistributable artifacts.</p>

<p><b>--api-cors-header</b>=&quot;&quot; <br/> Set CORS headers in the Engine API. Default is cors disabled. Give urls like <br/> &quot;http://foo, http://bar, ...&quot;. Give &quot;*&quot; to allow all.</p>

<p><b>--authorization-plugin</b>=&quot;&quot; <br/> Set authorization plugins to load</p>

<p><b>-b</b>, <b>--bridge</b>=&quot;&quot; <br/> Attach containers to a pre-existing network bridge; use 'none' to disable <br/> container networking</p>

<p><b>--bip</b>=&quot;&quot; <br/> Use the provided CIDR notation address for the dynamically created bridge <br/> (docker0); Mutually exclusive of -b</p>

<p><b>--cgroup-parent</b>=&quot;&quot; <br/> Set parent cgroup for all containers. Default is &quot;/docker&quot; for fs cgroup <br/> driver and &quot;system.slice&quot; for systemd cgroup driver.</p>

<p><b>--config-file</b>=<i>&quot;/etc/docker/daemon.json&quot;</i> <br/> Specifies the JSON file path to load the configuration from. Default is <br/> <i>/etc/docker/daemon.json</i>.</p>

<p><b>--containerd</b>=&quot;&quot; <br/> Path to containerd socket.</p>

<p><b>--data-root</b>=&quot;&quot; <br/> Path to the directory used to store persisted Docker data such as <br/> configuration for resources, swarm cluster state, and filesystem data for <br/> images, containers, and local volumes. Default is <i>/var/lib/docker</i>.</p>

<p><b>-D</b>, <b>--debug</b>=<b>true</b>|<b>false</b> <br/> Enable debug mode. Default is <b>false</b>.</p>

<p><b>--default-cgroupns-mode</b>=&quot;<b>host</b>|<b>private</b>&quot; <br/> Set the default cgroup namespace mode for newly created containers. The argument <br/> can either be <b>host</b> or <b>private</b>. If unset, this defaults to <b>host</b> on cgroup v1, <br/> or <b>private</b> on cgroup v2.</p>

<p><b>--default-gateway</b>=&quot;&quot; <br/> IPv4 address of the container default gateway; this address must be part of <br/> the bridge subnet (which is defined by -b or --bip)</p>

<p><b>--default-gateway-v6</b>=&quot;&quot; <br/> IPv6 address of the container default gateway</p>

<p><b>--default-address-pool</b>=&quot;&quot; <br/> Default address pool from which IPAM driver selects a subnet for the networks. <br/> Example: base=172.30.0.0/16,size=24 will set the default <br/> address pools for the selected scope networks to {172.30.[0-255].0/24}</p>

<p><b>--default-network-opt</b>=<i>DRIVER=OPT=VALUE</i> <br/> Default network driver options</p>

<p><b>--default-runtime</b>=<i>&quot;runtime&quot;</i> <br/> Set default runtime if there're more than one specified by <b>--add-runtime</b>.</p>

<p><b>--default-ipc-mode</b>=&quot;<b>private</b>|<b>shareable</b>&quot; <br/> Set the default IPC mode for newly created containers. The argument <br/> can either be <b>private</b> or <b>shareable</b>.</p>

<p><b>--default-shm-size</b>=<i>size</i> <br/> Set the daemon-wide default shm <i>size</i> for containers. Default is <b>64MiB</b>.</p>

<p><b>--default-ulimit</b>=[] <br/> Default ulimits for containers.</p>

<p><b>--dns</b>=&quot;&quot; <br/> Force Docker to use specific DNS servers.</p>

<p><b>--dns-opt</b>=&quot;&quot; <br/> DNS options to use.</p>

<p><b>--dns-search</b>=[] <br/> DNS search domains to use.</p>

<p><b>--exec-opt</b>=[] <br/> Set runtime execution options. See RUNTIME EXECUTION OPTIONS.</p>

<p><b>--exec-root</b>=&quot;&quot; <br/> Path to use as the root of the Docker execution state files. Default is <br/> <b>/var/run/docker</b>.</p>

<p><b>--experimental</b>=&quot;&quot; <br/> Enable the daemon experimental features.</p>

<p><b>--feature</b>=<i>NAME</i>[=<b>true</b>|<b>false</b>] <br/> Enable or disable a feature in the daemon. This option corresponds <br/> with the &quot;features&quot; field in the daemon.json configuration file. Using <br/> both the command-line option and the &quot;features&quot; field in the configuration <br/> file produces an error. The feature option can be specified multiple times <br/> to configure multiple features. <br/> Usage example: <b>--feature containerd-snapshotter</b> or <b>--feature containerd-snapshotter=true</b>.</p>

<p><b>--fixed-cidr</b>=&quot;&quot; <br/> IPv4 subnet for fixed IPs (e.g., 10.20.0.0/16); this subnet must be nested in <br/> the bridge subnet (which is defined by -b or --bip).</p>

<p><b>--fixed-cidr-v6</b>=&quot;&quot; <br/> IPv6 subnet for global IPv6 addresses (e.g., 2a00:1450::/64)</p>

<p><b>-G</b>, <b>--group</b>=&quot;&quot; <br/> Group to assign the unix socket specified by -H when running in daemon mode. <br/> use '' (the empty string) to disable setting of a group. Default is <b>docker</b>.</p>

<p><b>-H</b>, <b>--host</b>=[<i>unix:///var/run/docker.sock</i>]: tcp://[host:port] to bind or unix://[/path/to/socket] to use. <br/> The socket(s) to bind to in daemon mode specified using one or more <br/> tcp://host:port, unix:///path/to/socket, fd://* or fd://socketfd.</p>

<p><b>--help</b> <br/> Print usage statement</p>

<p><b>--http-proxy</b><i>&quot;&quot;</i> <br/> Proxy URL for HTTP requests unless overridden by NoProxy.</p>

<p><b>--https-proxy</b><i>&quot;&quot;</i> <br/> Proxy URL for HTTPS requests unless overridden by NoProxy.</p>

<p><b>--icc</b>=<b>true</b>|<b>false</b> <br/> Allow unrestricted inter-container and Docker daemon host communication. If <br/> disabled, containers can still be linked together using the <b>--link</b> option <br/> (see <b><a href="/docs/linux/man/1-docker-run/">docker-run</a></b>(1)). Default is <b>true</b>.</p>

<p><b>--init</b> <br/> Run an init process inside containers for signal forwarding and process <br/> reaping.</p>

<p><b>--init-path</b> <br/> Path to the docker-init binary.</p>

<p><b>--insecure-registry</b>=[] <br/> Enable insecure registry communication, i.e., enable un-encrypted and/or <br/> untrusted communication.</p>

<p>List of insecure registries can contain an element with CIDR notation to <br/> specify a whole subnet. Insecure registries accept HTTP and/or accept HTTPS <br/> with certificates from unknown CAs.</p>

<p>Enabling <b>--insecure-registry</b> is useful when running a local registry. <br/> However, because its use creates security vulnerabilities it should ONLY be <br/> enabled for testing purposes. For increased security, users should add their <br/> CA to their system's list of trusted CAs instead of using <br/> <b>--insecure-registry</b>.</p>

<p><b>--ip</b>=&quot;&quot; <br/> Default IP address to use when binding container ports. Default is <b>0.0.0.0</b>.</p>

<p><b>--ip-forward</b>=<b>true</b>|<b>false</b> <br/> Enables IP forwarding on the Docker host. The default is <b>true</b>. This flag <br/> interacts with the IP forwarding setting on your host system's kernel. If <br/> your system has IP forwarding disabled, this setting enables it. If your <br/> system has IP forwarding enabled, setting this flag to <b>false</b> <br/> has no effect.</p>

<p>This setting will also enable IPv6 forwarding if you have both <br/> <b>--ip-forward=true</b> and <b>--fixed-cidr-v6</b> set. Note that this may reject <br/> Router Advertisements and interfere with the host's existing IPv6 <br/> configuration. For more information, consult the documentation about <br/> &quot;Advanced Networking - IPv6&quot;.</p>

<p><b>--ip-masq</b>=<b>true</b>|<b>false</b> <br/> Enable IP masquerading for bridge's IP range. Default is <b>true</b>.</p>

<p><b>--iptables</b>=<b>true</b>|<b>false</b> <br/> Enable Docker's addition of iptables rules. Default is <b>true</b>.</p>

<p><b>--ipv6</b>=<b>true</b>|<b>false</b> <br/> Enable IPv6 support. Default is <b>false</b>. Docker will create an IPv6-enabled <br/> bridge with address fe80::1 which will allow you to create IPv6-enabled <br/> containers. Use together with <b>--fixed-cidr-v6</b> to provide globally routable <br/> IPv6 addresses. IPv6 forwarding will be enabled if not used with <br/> <b>--ip-forward=false</b>. This may collide with your host's current IPv6 <br/> settings. For more information consult the documentation about <br/> &quot;Advanced Networking - IPv6&quot;.</p>

<p><b>--isolation</b>=&quot;<i>default</i>&quot; <br/> Isolation specifies the type of isolation technology used by containers. <br/> Note that the default on Windows server is <b>process</b>, and the default on <br/> Windows client is <b>hyperv</b>. Linux only supports <b>default</b>.</p>

<p><b>-l</b>, <b>--log-level</b>=&quot;<i>debug</i>|<i>info</i>|<i>warn</i>|<i>error</i>|<i>fatal</i>&quot; <br/> Set the logging level. Default is <b>info</b>.</p>

<p><b>--label</b>=&quot;[]&quot; <br/> Set key=value labels to the daemon (displayed in <b>docker info</b>)</p>

<p><b>--live-restore</b>=<b>false</b> <br/> Enable live restore of running containers when the daemon starts so that they <br/> are not restarted. This option is applicable only for docker daemon running <br/> on Linux host.</p>

<p><b>--log-driver</b>=&quot;<b>json-file</b>|<b>syslog</b>|<b>journald</b>|<b>gelf</b>|<b>fluentd</b>|<b>awslogs</b>|<b>splunk</b>|<b>etwlogs</b>|<b>gcplogs</b>|<b>none</b>&quot; <br/> Default driver for container logs. Default is <b>json-file</b>. <br/> <b>Warning</b>: <b>docker logs</b> command works only for <b>json-file</b> logging driver.</p>

<p><b>--log-format</b>=&quot;<i>text</i>|<i>json</i>&quot; <br/> Set the format for logs produced by the daemon. Default is &quot;text&quot;.</p>

<p><b>--log-opt</b>=[] <br/> Logging driver specific options.</p>

<p><b>--mtu</b>=<i>0</i> <br/> Set the containers network mtu. Default is <b>0</b>.</p>

<p><b>--max-concurrent-downloads</b>=<i>3</i> <br/> Set the max concurrent downloads. Default is <b>3</b>.</p>

<p><b>--max-concurrent-uploads</b>=<i>5</i> <br/> Set the max concurrent uploads. Default is <b>5</b>.</p>

<p><b>--max-download-attempts</b>=<i>5</i> <br/> Set the max download attempts for each pull. Default is <b>5</b>.</p>

<p><b>--no-proxy</b>=<i>&quot;&quot;</i>&quot; <br/> Comma-separated values specifying hosts that should be excluded from proxying.</p>

<p><b>--node-generic-resources</b>=<i>[]</i> <br/> Advertise user-defined resource. Default is <b>[]</b>. <br/> Use this if your swarm cluster has some nodes with custom <br/> resources (e.g: NVIDIA GPU, SSD, ...) and you need your services to land on <br/> nodes advertising these resources. <br/> Usage example: <b>--node-generic-resources &quot;NVIDIA-GPU=UUID1&quot;</b> <br/> <b> --node-generic-resources &quot;NVIDIA-GPU=UUID2&quot;</b></p>

<p><b>-p</b>, <b>--pidfile</b>=&quot;<i>path</i>&quot; <br/> Path to use for daemon PID file. Default is <i>/var/run/docker.pid</i>.</p>

<p><b>--raw-logs</b> <br/> Output daemon logs in full timestamp format without ANSI coloring. If this <br/> flag is not set, the daemon outputs condensed, colorized logs if a terminal <br/> is detected, or full (&quot;raw&quot;) output otherwise.</p>

<p><b>--registry-mirror</b>=<i>://</i> <br/> Prepend a registry mirror to be used for image pulls. May be specified <br/> multiple times.</p>

<p><b>-s</b>, <b>--storage-driver</b>=&quot;&quot; <br/> Force the Docker runtime to use a specific storage driver.</p>

<p><b>--seccomp-profile</b>=&quot;&quot; <br/> Path to seccomp profile.</p>

<p><b>--selinux-enabled</b>=<b>true</b>|<b>false</b> <br/> Enable selinux support. Default is <b>false</b>.</p>

<p><b>--shutdown-timeout</b>=<i>seconds</i> <br/> Set the shutdown timeout value in seconds. Default is <b>15</b>.</p>

<p><b>--storage-opt</b>=[] <br/> Set storage driver options. See STORAGE DRIVER OPTIONS.</p>

<p><b>--swarm-default-advertise-addr</b>=<i>IP</i>|<i>INTERFACE</i> <br/> Set default address or interface for swarm to advertise as its <br/> externally-reachable address to other cluster members. This can be a <br/> hostname, an IP address, or an interface such as <b>eth0</b>. A port cannot be <br/> specified with this option.</p>

<p><b>--tls</b>=<b>true</b>|<b>false</b> <br/> Use TLS; implied by <b>--tlsverify</b>. Default is <b>false</b>.</p>

<p><b>--tlscacert</b>=<i>~/.docker/ca.pem</i> <br/> Trust certs signed only by this CA.</p>

<p><b>--tlscert</b>=<i>~/.docker/cert.pem</i> <br/> Path to TLS certificate file.</p>

<p><b>--tlskey</b>=<i>~/.docker/key.pem</i> <br/> Path to TLS key file.</p>

<p><b>--tlsverify</b>=<b>true</b>|<b>false</b> <br/> Use TLS and verify the remote (daemon: verify client, client: verify daemon). <br/> Default is <b>false</b>.</p>

<p><b>--userland-proxy</b>=<b>true</b>|<b>false</b> <br/> Rely on a userland proxy implementation for inter-container and <br/> outside-to-container loopback communications. Default is <b>true</b>.</p>

<p><b>--userland-proxy-path</b>=&quot;&quot; <br/> Path to the userland proxy binary.</p>

<p><b>--userns-remap</b>=<i>default</i>|<i>uid:gid</i>|<i>user:group</i>|<i>user</i>|<i>uid</i> <br/> Enable user namespaces for containers on the daemon. Specifying &quot;default&quot; <br/> will cause a new user and group to be created to handle UID and GID range <br/> remapping for the user namespace mappings used for contained processes. <br/> Specifying a user (or uid) and optionally a group (or gid) will cause the <br/> daemon to lookup the user and group's subordinate ID ranges for use as the <br/> user namespace mappings for contained processes.</p>

<p><b>--validate</b> <br/> Validate daemon configuration and exit.</p>

 <h2>STORAGE DRIVER OPTIONS</h2>
<p>Docker uses storage backends (known as &quot;storage drivers&quot; in the Docker internals) to create writable containers from images. Many of these backends use operating system level technologies and can be configured.</p>

<p>Specify options to the storage backend with <b>--storage-opt</b> flags. The backends that currently take options are <b>zfs</b> and <b>btrfs</b>. Options for <b>zfs</b> start with <b>zfs.</b>, and options for <b>btrfs</b> start with <b>btrfs.</b>.</p>
 <h2>ZFS options</h2> <h3>zfs.fsname</h3>
<p>Set zfs filesystem under which docker will create its own datasets. By default docker will pick up the zfs filesystem where docker graph (<b>/var/lib/docker</b>) is located.</p>

<p>Example use: <b>dockerd -s zfs --storage-opt zfs.fsname=zroot/docker</b></p>
 <h2>Btrfs options</h2> <h3>btrfs.min_space</h3>
<p>Specifies the minimum size to use when creating the subvolume which is used for containers. If user uses disk quota for btrfs when creating or running a container with <b>--storage-opt size</b> option, docker should ensure the <b>size</b> cannot be smaller than <b>btrfs.min_space</b>.</p>

<p>Example use: <b>docker daemon -s btrfs --storage-opt btrfs.min_space=10G</b></p>

 <h2>Access authorization</h2>
<p>Docker's access authorization can be extended by authorization plugins that your organization can purchase or build themselves. You can install one or more authorization plugins when you start the Docker <b>daemon</b> using the <b>--authorization-plugin=PLUGIN_ID</b> option.</p>

<pre>dockerd --authorization-plugin=plugin1 --authorization-plugin=plugin2,...
</pre>

<p>The <b>PLUGIN_ID</b> value is either the plugin's name or a path to its specification file. The plugin's implementation determines whether you can specify a name or path. Consult with your Docker administrator to get information about the plugins available to you.</p>

<p>Once a plugin is installed, requests made to the <b>daemon</b> through the command line or Docker's Engine API are allowed or denied by the plugin. If you have multiple plugins installed, each plugin, in order, must allow the request for it to complete.</p>

<p>For information about how to create an authorization plugin, see access authorization plugin ⟨https://docs.docker.com/engine/extend/plugins_authorization/⟩ section in the Docker extend section of this documentation.</p>

 <h2>RUNTIME EXECUTION OPTIONS</h2>
<p>You can configure the runtime using options specified with the <b>--exec-opt</b> flag. All the flag's options have the <b>native</b> prefix. A single <b>native.cgroupdriver</b> option is available.</p>

<p>The <b>native.cgroupdriver</b> option specifies the management of the container's cgroups. You can only specify <b>cgroupfs</b> or <b>systemd</b>. If you specify <b>systemd</b> and it is not available, the system errors out. If you omit the <b>native.cgroupdriver</b> option,<b>cgroupfs</b> is used on cgroup v1 hosts, <b>systemd</b> is used on cgroup v2 hosts with systemd available.</p>

<p>This example sets the <b>cgroupdriver</b> to <b>systemd</b>:</p>

<pre>$ sudo dockerd --exec-opt native.cgroupdriver=systemd
</pre>

<p>Setting this option applies to all containers the daemon launches.</p>

 <h2>HISTORY</h2>
<p>Sept 2015, Originally compiled by Shishir Mahajan shishir.mahajan@redhat.com ⟨mailto:shishir.mahajan@redhat.com⟩ based on docker.com source material and internal work.</p>
