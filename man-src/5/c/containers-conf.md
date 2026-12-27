---
title: "containers.conf(5)"
name: "containers-conf"
section: "5"
letter: "c"
url: "/docs/linux/man/5-containers-conf/"
description: "containers.conf – The container engine configuration file specifies default configuration options and command-line flags for container engines."
---

<p>containers.conf – The container engine configuration file specifies default configuration options and command-line flags for container engines.</p>

 <h2>DESCRIPTION</h2>
<p>Container engines like Podman &amp; Buildah read<b>containers.conf</b> file, if it exists and modify the defaults for running containers on the host. The file <b>containers.conf</b> uses a TOML format that can be easily modified and versioned.</p>

<p>Container engines read the <b>/usr/share/containers/containers.conf</b>, <b>/etc/containers/containers.conf</b>, and <b>/etc/containers/containers.conf.d/*.conf</b> for global configuration that affects all users. For global configuration that only affects rootless users use <b>/etc/containers/containers.rootless.conf</b>, <b>/etc/containers/containers.rootless.d/*.conf</b> and <b>/etc/containers/containers.rootless.d/\$UID/*.conf</b>. The UID is the user's uid which podman runs under so it can be used to specify a certain config for only a single user without having to put the config into the user's home directory. For user specific configuration it reads <b>\$XDG_CONFIG_HOME/containers/containers.conf</b> and <b>\$XDG_CONFIG_HOME/containers/containers.conf.d/*.conf</b> files. When <b>$XDG_CONFIG_HOME</b> is not set it falls back to using <b>$HOME/.config</b> instead.</p>

<p>Fields specified in containers conf override the default options, as well as options in previously read containers.conf files.</p>

<p>Config files in the <b>.d</b> directories, are added in alpha numeric sorted order and must end in <b>.conf</b>.</p>

<p>Not all options are supported in all container engines.</p>

<p>Note, container engines also use other configuration files for configuring the environment.</p>
<ul> <li><b>storage.conf</b> for configuration of container and images storage.</li> <li><b>registries.conf</b> for definition of container registries to search while pulling container images.</li> <li><b>policy.conf</b> for controlling which images can be pulled to the system.  </li>
</ul>
<p>Note: If Podman is running in a virtual machine using <b>podman machine</b> (this includes Mac and Windows hosts), ensure that the configuration files are edited in the virtual machine by using <b>podman machine ssh</b>.</p>
 <h2>ENVIRONMENT VARIABLES</h2>
<p>If the <b>CONTAINERS_CONF</b> environment variable is set, all system and user config files are ignored and only the specified config file will be loaded.</p>

<p>If the <b>CONTAINERS_CONF_OVERRIDE</b> path environment variable is set, the config file will be loaded last even when <b>CONTAINERS_CONF</b> is set.</p>

<p>The values of both environment variables may be absolute or relative paths, for instance, <b>CONTAINERS_CONF=/tmp/my_containers.conf</b>.</p>
 <h2>MODULES</h2>
<p>A module is a containers.conf file located directly in or a sub-directory of the following three directories: <br/> - <b>\$XDG_CONFIG_HOME/containers/containers.conf.modules</b> or <b>\$HOME/.config/containers/containers.conf.modules</b> if <b>$XDG_CONFIG_HOME</b> is not set. <br/> - <b>/etc/containers/containers.conf.modules</b> <br/> - <b>/usr/share/containers/containers.conf.modules</b></p>

<p>Files in those locations are not loaded by default but only on-demand. They are loaded after all system and user configuration files but before <b>CONTAINERS_CONF_OVERRIDE</b> hence allowing for overriding system and user configs.</p>

<p>Modules are currently supported by podman(1). The <b>podman --module</b> flag allows for loading a module and can be specified multiple times. If the specified value is an absolute path, the config file will be loaded directly. Relative paths are resolved relative to the three module directories mentioned above and in the specified order such that modules in <b>$XDG_CONFIG_HOME/$HOME</b> allow for overriding those in <b>/etc</b> and <b>/usr/share</b>.</p>
 <h2>APPENDING TO STRING ARRAYS</h2>
<p>The default behavior during the loading sequence of multiple containers.conf files is to override previous data. To change the behavior from overriding to appending, you can set the <b>append</b> attribute as follows: <b>array=[&quot;item-1&quot;, &quot;item=2&quot;, ..., {append=true}]</b>. Setting the append attribute instructs to append to this specific string array for the current and also subsequent loading steps. To change back to overriding, set <b>{append=false}</b>.</p>

<p>Consider the following example:</p>

<pre>modules1.conf: env=[&quot;1=true&quot;]
modules2.conf: env=[&quot;2=true&quot;]
modules3.conf: env=[&quot;3=true&quot;, {append=true}]
modules4.conf: env=[&quot;4=true&quot;]
</pre>

<p>After loading the files in the given order, the final contents are <b>env=[&quot;2=true&quot;, &quot;3=true&quot;, &quot;4=true&quot;]</b>. If modules4.conf would set <b>{append=false}</b>, the final contents would be <b>env=[&quot;4=true&quot;]</b>.</p>

 <h2>FORMAT</h2>
<p>The TOML format ⟨https://github.com/toml-lang/toml⟩ is used as the encoding of the configuration file. Every option is nested under its table. No bare options are used. The format of TOML can be simplified to:</p>

<pre>[table1]
option = value
[table2]
option = value
[table3]
option = value
[table3.subtable1]
option = value
</pre>
 <h2>CONTAINERS TABLE</h2>
<p>The containers table contains settings to configure and manage the OCI runtime.</p>

<p><b>annotations</b> = []</p>

<p>List of annotations. Specified as &quot;key=value&quot; pairs to be added to all containers.</p>

<p>Example: &quot;run.oci.keep_original_groups=1&quot;</p>

<p><b>apparmor_profile</b>=&quot;container-default&quot;</p>

<p>Used to change the name of the default AppArmor profile of container engines. The default profile name is &quot;container-default&quot;.</p>

<p><b>base_hosts_file</b>=&quot;&quot;</p>

<p>Base file to create the <b>/etc/hosts</b> file inside the container. This must either be an absolute path to a file on the host system, or one of the following special flags: <br/> &quot;&quot; Use the host's <b>/etc/hosts</b> file (the default) <br/> <b>none</b> Do not use a base file (i.e. start with an empty file) <br/> <b>image</b> Use the container image's <b>/etc/hosts</b> file as base file</p>

<p><b>cgroup_conf</b>=[]</p>

<p>List of cgroup_conf entries specifying a list of cgroup files to write to and their values. For example <b>memory.high=1073741824</b> sets the memory.high limit to 1GB.</p>

<p><b>cgroups</b>=&quot;enabled&quot;</p>

<p>Determines whether the container will create CGroups. Options are: <br/> <b>enabled</b> Enable cgroup support within container <br/> <b>disabled</b> Disable cgroup support, will inherit cgroups from parent <br/> <b>no-conmon</b> Do not create a cgroup dedicated to conmon.</p>

<p><b>cgroupns</b>=&quot;private&quot;</p>

<p>Default way to create a cgroup namespace for the container. Options are: <b>private</b> Create private Cgroup Namespace for the container. <b>host</b> Share host Cgroup Namespace with the container.</p>

<p><b>container_name_as_hostname</b>=true|false</p>

<p>When no hostname is set for a container, use the container's name, with characters not valid for a hostname removed, as the hostname instead of the first 12 characters of the container's ID. Containers not running in a private UTS namespace will have their hostname set to the host's hostname regardless of this setting.</p>

<p>Default is false.</p>

<p><b>default_capabilities</b>=[]</p>

<p>List of default capabilities for containers.</p>

<p>The default list is:</p>

<pre>default_capabilities = [
      &quot;CHOWN&quot;,
      &quot;DAC_OVERRIDE&quot;,
      &quot;FOWNER&quot;,
      &quot;FSETID&quot;,
      &quot;KILL&quot;,
      &quot;NET_BIND_SERVICE&quot;,
      &quot;SETFCAP&quot;,
      &quot;SETGID&quot;,
      &quot;SETPCAP&quot;,
      &quot;SETUID&quot;,
      &quot;SYS_CHROOT&quot;,
]
</pre>

<p>Note, by default container engines using containers.conf, run with less capabilities than Docker. Docker runs additionally with &quot;AUDIT_WRITE&quot;, &quot;MKNOD&quot; and &quot;NET_RAW&quot;. If you need to add one of these capabilities for a particular container, you can use the --cap-add option or edit your system's containers.conf.</p>

<p><b>default_sysctls</b>=[]</p>

<p>A list of sysctls to be set in containers by default, specified as &quot;name=value&quot;.</p>

<p>Example:&quot;net.ipv4.ping_group_range=0 1000&quot;.</p>

<p><b>default_ulimits</b>=[]</p>

<p>A list of ulimits to be set in containers by default, specified as &quot;name=soft-limit:hard-limit&quot;.</p>

<p>Example: &quot;nofile=1024:2048&quot;.</p>

<p><b>devices</b>=[]</p>

<p>List of devices. Specified as 'device-on-host:device-on-container:permissions'.</p>

<p>Example: &quot;/dev/sdc:/dev/xvdc:rwm&quot;.</p>

<p><b>dns_options</b>=[]</p>

<p>List of default DNS options to be added to /etc/resolv.conf inside of the container.</p>

<p><b>dns_searches</b>=[]</p>

<p>List of default DNS search domains to be added to /etc/resolv.conf inside of the container.</p>

<p><b>dns_servers</b>=[]</p>

<p>A list of dns servers to override the DNS configuration passed to the container. The special value &quot;none&quot; can be specified to disable creation of /etc/resolv.conf in the container.</p>

<p><b>env</b>=[&quot;PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin&quot;]</p>

<p>Environment variable list for the container process, used for passing environment variables to the container. If a variable is listed without a value, the value is copied from the host environment.</p>

<p>Note that this is only used when a container is created, not with subsequent commands like <b>podman exec</b>. This prevents variables in the config file from overwriting values specified on the command line when the container was created.</p>

<p><b>env_host</b>=false</p>

<p>Pass all host environment variables into the container.</p>

<p><b>host_containers_internal_ip</b>=&quot;&quot;</p>

<p>Set the IP address the container should expect to connect to the host. The IP address is used by Podman to automatically add the <b>host.containers.internal</b> and <b>host.docker.internal</b> hostnames to the container's <b>/etc/hosts</b> file. It is also used for the <i>host-gateway</i> flag of Podman's <b>--add-host</b> CLI option. If no IP address is configured (the default), Podman will try to determine it automatically, but might fail to do so depending on the container's network setup. Adding these internal hostnames to <b>/etc/hosts</b> is silently skipped then. Set this config to <b>none</b> to never add the internal hostnames to <b>/etc/hosts</b>.</p>

<p>Note: If Podman is running in a virtual machine using <b>podman machine</b> (this includes Mac and Windows hosts), Podman resolves the <b>host.containers.internal</b> hostname via the podman machine (gvproxy) DNS resolver instead when it is empty. Also because the name will be resolved by the DNS name in gvproxy setting this to <b>none</b> has no effect. This option does not change the gvproxy behavior.</p>

<p>Note: This config doesn't affect the actual network setup, it just tells Podman the IP address it should expect. Configuring an IP address here doesn't ensure that the container can actually reach the host using this IP address.</p>

<p><b>http_proxy</b>=true</p>

<p>Default proxy environment variables will be passed into the container. The environment variables passed in include: <b>http_proxy</b>, <b>https_proxy</b>, <b>ftp_proxy</b>, <b>no_proxy</b>, and the upper case versions of these. The <b>no_proxy</b> option is needed when host system uses a proxy but container should not use proxy. Proxy environment variables specified for the container in any other way will override the values passed from the host.</p>

<p><b>init</b>=false</p>

<p>Run an init inside the container that forwards signals and reaps processes.</p>

<p><b>init_path</b>=&quot;/usr/libexec/podman/catatonit&quot;</p>

<p>If this option is not set catatonit is searched in the directories listed under the <b>helper_binaries_dir</b> option. It is recommended to just install catatonit there instead of configuring this option here.</p>

<p>Path to the container-init binary, which forwards signals and reaps processes within containers. Note that the container-init binary will only be used when the <b>--init</b> for podman-create and podman-run is set.</p>

<p><b>interface_name</b>=&quot;&quot;</p>

<p>Default way to set interface names inside containers. Defaults to legacy pattern of <b>ethX</b>, where <b>X</b> is an integer, when left undefined.</p>

<p>Options are: <br/> <b>device</b>: Uses the network_interface name from the network config as interface name. Falls back to the ethX pattern if the network_interface is not set.</p>

<p><b>ipcns</b>=&quot;shareable&quot;</p>

<p>Default way to create a IPC namespace for the container. Options are: <br/> <b>host</b> Share host IPC Namespace with the container. <br/> <b>none</b> Create shareable IPC Namespace for the container without a private <b>/dev/shm</b>. <br/> <b>private</b> Create private IPC Namespace for the container, other containers are not allowed to share it. <br/> <b>shareable</b> Create shareable IPC Namespace for the container.</p>

<p><b>keyring</b>=true</p>

<p>Indicates whether the container engines create a kernel keyring for use within the container.</p>

<p><b>label</b>=true</p>

<p>Indicates whether the container engine uses MAC(SELinux) container separation via labeling. This option is ignored on disabled systems.</p>

<p><b>label_users</b>=false</p>

<p>label_users indicates whether to enforce confined users in containers on SELinux systems. This option causes containers to maintain the current user and role field of the calling process. By default SELinux containers run with the user <b>system_u</b>, and the role <b>system_r</b>.</p>

<p><b>log_driver</b>=&quot;&quot;</p>

<p>Logging driver for the container. Currently available options are k8s-file, journald, none and passthrough, with json-file aliased to k8s-file for scripting compatibility. The journald driver is used by default if the systemd journal is readable and writable. Otherwise, the k8s-file driver is used.</p>

<p><b>log_path</b>=&quot;&quot;</p>

<p>Default path for container logs to be stored in. When empty, logs will be stored in the container's default storage and removed when the container is removed. A subdirectory named with the container ID will be created under the specified path, and the log file will have the default name <b>ctr.log</b> within that directory. This option can be overridden by the <b>--log-opt</b> flag.</p>

<p><b>log_size_max</b>=-1</p>

<p>Maximum size allowed for the container's log file. Negative numbers indicate that no size limit is imposed. If it is positive, it must be &gt;= 8192 to match/exceed conmon's read buffer. The file is truncated and re-opened so the limit is never exceeded.</p>

<p><b>log_tag</b>=&quot;&quot;</p>

<p>Default format tag for container log messages. This is useful for creating a specific tag for container log messages. Container log messages default to using the truncated container ID as a tag.</p>

<p><b>mounts</b>=[]</p>

<p>List of mounts. Specified as &quot;type=TYPE,source=,destination=,&quot;</p>

<p>Example: [ &quot;type=bind,source=/var/lib/foobar,destination=/var/lib/foobar,ro&quot;, ]</p>

<p><b>netns</b>=&quot;&quot;</p>

<p>Default way to create a NET namespace for the container. The option is mapped to the <b>--network</b> argument for the podman commands, it accepts the same values as that option. For example it can be set to <b>bridge</b>, <b>host</b>, <b>none</b>, <b>pasta</b> and more, see the podman-create(1) ⟨https://docs.podman.io/en/latest/markdown/podman-create.1.html#network-mode-net⟩ manual for all available options.</p>

<p><b>no_hosts</b>=false</p>

<p>Do not modify the <b>/etc/hosts</b> file in the container. Podman assumes control over the container's <b>/etc/hosts</b> file by default; refer to the <b>--add-host</b> CLI option for details. To disable this, either set this config to <b>true</b>, or use the functionally identical <b>--no-hosts</b> CLI option.</p>

<p><b>oom_score_adj</b>=0</p>

<p>Tune the host's OOM preferences for containers (accepts values from -1000 to 1000).</p>

<p><b>pidns</b>=&quot;private&quot;</p>

<p>Default way to create a PID namespace for the container. Options are: <br/> <b>private</b> Create private PID Namespace for the container. <br/> <b>host</b> Share host PID Namespace with the container.</p>

<p><b>pids_limit</b>=1024</p>

<p>Maximum number of processes allowed in a container. 0 indicates that no limit is imposed.</p>

<p><b>prepare_volume_on_create</b>=false</p>

<p>Copy the content from the underlying image into the newly created volume when the container is created instead of when it is started. If <b>false</b>, the container engine will not copy the content until the container is started. Setting it to <b>true</b> may have negative performance implications.</p>

<p><b>privileged</b>=false</p>

<p>Give extended privileges to all containers. A privileged container turns off the security features that isolate the container from the host. Dropped Capabilities, limited devices, read-only mount points, Apparmor/SELinux separation, and Seccomp filters are all disabled. Due to the disabled security features, the privileged field should almost never be set as containers can easily break out of confinment.</p>

<p>Containers running in a user namespace (e.g., rootless containers) cannot have more privileges than the user that launched them.</p>

<p><b>read_only</b>=true|false</p>

<p>Run all containers with root file system mounted read-only. Set to false by default.</p>

<p><b>seccomp_profile</b>=&quot;/usr/share/containers/seccomp.json&quot;</p>

<p>Path to the seccomp.json profile which is used as the default seccomp profile for the runtime.</p>

<p><b>shm_size</b>=&quot;65536k&quot;</p>

<p>Size of <b>/dev/shm</b>. The format is <b>&lt;number&gt;&lt;unit&gt;</b>. <b>number</b> must be greater than <b>0</b>. Unit is optional and can be: <b>b</b> (bytes), <b>k</b> (kilobytes), <b>m</b>(megabytes), or <b>g</b> (gigabytes). If you omit the unit, the system uses bytes. If you omit the size entirely, the system uses <b>65536k</b>.</p>

<p><b>tz=</b>&quot;&quot;</p>

<p>Set timezone in container. Takes IANA timezones as well as <b>local</b>, which sets the timezone in the container to match the host machine. If not set, then containers will run with the time zone specified in the image.</p>

<p>Examples: <br/> <b>tz=&quot;local&quot;</b> <br/> <b>tz=&quot;America/New_York&quot;</b></p>

<p><b>umask</b>=&quot;0022&quot;</p>

<p>Sets umask inside the container.</p>

<p><b>userns</b>=&quot;host&quot;</p>

<p>Default way to create a USER namespace for the container. Options are: <br/> <b>private</b> Create private USER Namespace for the container, without adding any UID mappings. <br/> <b>host</b> Share host USER Namespace with the container. Root in the container is mapped to the host user UID. <br/> <b>auto</b> Automatically create a USER namespace with a unique mapping. <br/> <b>keep-id</b> Like <b>private</b>, but container UIDs are mapped to the host user's subordinate UIDs listed in <b>/etc/subuid</b>, and the current user's <b>UID:GID</b> are mapped to the same values in the container. <br/> <b>no-map</b> Like <b>keep-id</b>, but the current user's <b>UID:GID</b> does not map to any <b>UID:GID</b> inside the container.</p>

<p><b>utsns</b>=&quot;private&quot;</p>

<p>Default way to create a UTS namespace for the container. Options are: <br/> <b>private</b> Create private UTS Namespace for the container. <br/> <b>host</b> Share host UTS Namespace with the container.</p>

<p><b>volumes</b>=[]</p>

<p>List of volumes. Specified as &quot;directory-on-host:directory-in-container:options&quot;.</p>

<p>Example: &quot;/db:/var/lib/db:ro&quot;.</p>
 <h2>NETWORK TABLE</h2>
<p>The <b>network</b> table contains settings pertaining to the management of CNI plugins.</p>

<p><b>network_backend</b>=&quot;&quot;</p>

<p>Network backend determines what network driver will be used to set up and tear down container networks. Valid values are &quot;cni&quot; and &quot;netavark&quot;. The default value is empty which means that it will automatically choose CNI or netavark. If there are already containers/images or CNI networks preset it will choose CNI.</p>

<p>Before changing this value all containers must be stopped otherwise it is likely that iptables rules and network interfaces might leak on the host. A reboot will fix this.</p>

<p><b>cni_plugin_dirs</b>=[]</p>

<p>List of paths to directories where CNI plugin binaries are located.</p>

<p>The default list is:</p>

<pre>cni_plugin_dirs = [
  &quot;/usr/local/libexec/cni&quot;,
  &quot;/usr/libexec/cni&quot;,
  &quot;/usr/local/lib/cni&quot;,
  &quot;/usr/lib/cni&quot;,
  &quot;/opt/cni/bin&quot;,
]
</pre>

<p><b>netavark_plugin_dirs</b>=[]</p>

<p>List of directories that will be searched for netavark plugins.</p>

<p>The default list is:</p>

<pre>netavark_plugin_dirs = [
  &quot;/usr/local/libexec/netavark&quot;,
  &quot;/usr/libexec/netavark&quot;,
  &quot;/usr/local/lib/netavark&quot;,
  &quot;/usr/lib/netavark&quot;,
]
</pre>

<p><b>default_network</b>=&quot;podman&quot;</p>

<p>The name of the default network as seen in <b>podman network ls</b>. This option only effects the network assignment when the bridge network mode is selected, i.e. <b>--network bridge</b>. It is the default for rootful containers but not as rootless. To change the default network mode use the <b>netns</b> option under the <b>[containers]</b> table.</p>

<p>Note: This should not be changed while you have any containers using this network.</p>

<p><b>default_subnet</b>=&quot;10.88.0.0/16&quot;</p>

<p>The subnet to use for the default network (named above in <b>default_network</b>).</p>

<p>Note: This should not be changed if any containers are currently running on the default network.</p>

<p><b>default_subnet_pools</b>=[]</p>

<p>DefaultSubnetPools is a list of subnets and size which are used to allocate subnets automatically for podman network create. It will iterate through the list and will pick the first free subnet with the given size. This is only used for ipv4 subnets, ipv6 subnets are always assigned randomly.</p>

<p>The default list is (10.89.0.0-10.255.255.0/24):</p>

<pre>default_subnet_pools = [
  {&quot;base&quot; = &quot;10.89.0.0/16&quot;, &quot;size&quot; = 24},
  {&quot;base&quot; = &quot;10.90.0.0/15&quot;, &quot;size&quot; = 24},
  {&quot;base&quot; = &quot;10.92.0.0/14&quot;, &quot;size&quot; = 24},
  {&quot;base&quot; = &quot;10.96.0.0/11&quot;, &quot;size&quot; = 24},
  {&quot;base&quot; = &quot;10.128.0.0/9&quot;, &quot;size&quot; = 24},
]
</pre>

<p><b>default_rootless_network_cmd</b>=&quot;pasta&quot;</p>

<p>Configure which rootless network program to use by default. Valid options are <b>slirp4netns</b> and <b>pasta</b> (default).</p>

<p><b>network_config_dir</b>=&quot;/etc/cni/net.d/&quot;</p>

<p>Path to the directory where network configuration files are located. For the CNI backend the default is <b>/etc/cni/net.d</b> as root and <b>$HOME/.config/cni/net.d</b> as rootless. For the netavark backend <b>/etc/containers/networks</b> is used as root and <b>$graphroot/networks</b> as rootless.</p>

<p><b>firewall_driver</b>=&quot;&quot;</p>

<p>The firewall driver to be used by netavark. The default is empty which means netavark will pick one accordingly. Current supported drivers are &quot;iptables&quot;, &quot;nftables&quot;, &quot;none&quot; (no firewall rules will be created) and &quot;firewalld&quot; (firewalld is experimental at the moment and not recommend outside of testing).</p>

<p><b>dns_bind_port</b>=53</p>

<p>Port to use for dns forwarding daemon with netavark in rootful bridge mode and dns enabled. Using an alternate port might be useful if other dns services should run on the machine.</p>

<p><b>pasta_options</b> = []</p>

<p>A list of default pasta options that should be used running pasta. It accepts the pasta cli options, see pasta(1) for the full list of options.</p>
 <h2>ENGINE TABLE</h2>
<p>The <b>engine</b> table contains configuration options used to set up container engines such as Podman and Buildah.</p>

<p><b>active_service</b>=&quot;&quot;</p>

<p>Name of destination for accessing the Podman service. See SERVICE DESTINATION TABLE below.</p>

<p><b>add_compression</b>=[]</p>

<p>List of compression algorithms. If set makes sure that requested compression variant for each platform is added to the manifest list keeping original instance intact in the same manifest list on every <b>manifest push</b>. Supported values are (<b>gzip</b>, <b>zstd</b> and <b>zstd:chunked</b>). <b>zstd:chunked</b> is incompatible with encrypting images, and will be treated as <b>zstd</b> with a warning in that case.</p>

<p>Note: This is different from <b>compression_format</b> which allows users to select a default compression format for <b>push</b> and <b>manifest push</b>, while <b>add_compression</b> is limited to <b>manifest push</b> and allows users to append new instances to manifest list with specified compression algorithms in <b>add_compression</b> for each platform.</p>

<p><b>cgroup_manager</b>=&quot;systemd&quot;</p>

<p>The cgroup management implementation used for the runtime. Supports <b>cgroupfs</b> and <b>systemd</b>.</p>

<p><b>compat_api_enforce_docker_hub</b>=true</p>

<p>Enforce using docker.io for completing short names in Podman's compatibility REST API. Note that this will ignore unqualified-search-registries and short-name aliases defined in containers-registries.conf(5).</p>

<p><b>compose_providers</b>=[]</p>

<p>Specify one or more external providers for the compose command. The first found provider is used for execution. Can be an absolute and relative path or a (file) name.</p>

<p><b>compose_warning_logs</b>=true</p>

<p>Emit logs on each invocation of the compose command indicating that an external compose provider is being executed.</p>

<p><b>conmon_env_vars</b>=[]</p>

<p>Environment variables to pass into Conmon.</p>

<p><b>conmon_path</b>=[]</p>

<p>Paths to search for the conmon container manager binary. If the paths are empty or no valid path was found, then the <b>$PATH</b> environment variable will be used as the fallback.</p>

<p>The default list is:</p>

<pre>conmon_path=[
    &quot;/usr/libexec/podman/conmon&quot;,
    &quot;/usr/local/libexec/podman/conmon&quot;,
    &quot;/usr/local/lib/podman/conmon&quot;,
    &quot;/usr/bin/conmon&quot;,
    &quot;/usr/sbin/conmon&quot;,
    &quot;/usr/local/bin/conmon&quot;,
    &quot;/usr/local/sbin/conmon&quot;,
    &quot;/run/current-system/sw/bin/conmon&quot;,
]
</pre>

<p><b>database_backend</b>=&quot;&quot;</p>

<p>The database backend of Podman. Supported values are &quot;&quot; (default), &quot;boltdb&quot; and &quot;sqlite&quot;. An empty value means it will check whenever a boltdb already exists and use it when it does, otherwise it will use sqlite as default (e.g. new installs). This allows for backwards compatibility with older versions. Please run <b>podman-system-reset</b> prior to changing the database backend of an existing deployment, to make sure Podman can operate correctly.</p>

<p><b>detach_keys</b>=&quot;ctrl-p,ctrl-q&quot;</p>

<p>Keys sequence used for detaching a container. Specify the keys sequence used to detach a container. Format is a single character <b>[a-Z]</b> or a comma separated sequence of <b>ctrl-&lt;value&gt;</b>, where <b>&lt;value&gt;</b> is one of: <b>a-z</b>, <b>@</b>, <b>^</b>, <b>[</b>, <b>\</b>, <b>]</b>, <b>^</b> or <b>_</b> Specifying &quot;&quot; disables this feature.</p>

<p><b>enable_port_reservation</b>=true</p>

<p>Determines whether the engine will reserve ports on the host when they are forwarded to containers. When enabled, when ports are forwarded to containers, they are held open by conmon as long as the container is running, ensuring that they cannot be reused by other programs on the host. However, this can cause significant memory usage if a container has many ports forwarded to it. Disabling this can save memory.</p>

<p><b>env</b>=[]</p>

<p>Environment variables to be used when running the container engine (e.g., Podman, Buildah). For example &quot;MYVAR=value&quot;. These environment variables will not be used within the container. Set the env section under the [containers] table, if you want to set environment variables for the container.</p>

<p>Note when using this to set http proxy variables then they might get leaked into the container depending on if <b>http_proxy</b> (under the [containers] table) is set to to true (default) or false.</p>

<p><b>events_logfile_path</b>=&quot;&quot;</p>

<p>Define where event logs will be stored, when events_logger is &quot;file&quot;.</p>

<p><b>events_logfile_max_size</b>=&quot;1m&quot;</p>

<p>Sets the maximum size for events_logfile_path. The unit can be b (bytes), k (kilobytes), m (megabytes) or g (gigabytes). The format for the size is <b>&lt;number&gt;&lt;unit&gt;</b>, e.g., <b>1b</b> or <b>3g</b>. If no unit is included then the size will be in bytes. When the limit is exceeded, the logfile will be rotated and the old one will be deleted. If the maximum size is set to 0, then no limit will be applied, and the logfile will not be rotated.</p>

<p><b>events_logger</b>=&quot;journald&quot;</p>

<p>The default method to use when logging events.</p>

<p>The default method is different based on the platform that Podman is being run upon. To determine the current value, use this command:</p>

<p><b>podman info --format {{.Host.EventLogger}}</b></p>

<p>Valid values are: <b>file</b>, <b>journald</b>, and <b>none</b>.</p>

<p><b>events_container_create_inspect_data</b>=true|false</p>

<p>Creates a more verbose container-create event which includes a JSON payload with detailed information about the container. Set to false by default.</p>

<p><b>healthcheck_events</b>=true|false</p>

<p>Whenever Podman should log healthcheck events. With many running healthcheck on short interval Podman will spam the event log a lot as it generates a event for each single healthcheck run. Because this event is optional and only useful to external consumers that may want to know when a healthcheck is run or failed allow users to turn it off by setting it to false.</p>

<p>Default is true.</p>

<p><b>helper_binaries_dir</b>=[&quot;/usr/libexec/podman&quot;, ...]</p>

<p>A is a list of directories which are used to search for helper binaries. The following binaries are searched in these directories: <br/> - aardvark-dns <br/> - catatonit <br/> - netavark <br/> - pasta <br/> - slirp4netns</p>

<p>Podman machine uses it for these binaries: <br/> - gvproxy <br/> - qemu <br/> - vfkit</p>

<p>The default paths on Linux are:</p>
<ul> <li><b>/usr/local/libexec/podman</b></li> <li><b>/usr/local/lib/podman</b></li> <li><b>/usr/libexec/podman</b></li> <li><b>/usr/lib/podman</b>  </li>
</ul>
<p>The default paths on macOS are:</p>
<ul> <li><b>/usr/local/opt/podman/libexec</b></li> <li><b>/opt/homebrew/bin</b></li> <li><b>/opt/homebrew/opt/podman/libexec</b></li> <li><b>/usr/local/bin</b></li> <li><b>/usr/local/libexec/podman</b></li> <li><b>/usr/local/lib/podman</b></li> <li><b>/usr/libexec/podman</b></li> <li><b>/usr/lib/podman</b>  </li>
</ul>
<p>The default path on Windows is:</p>
<dl> 
<dt>•</dt> 
<dd><b>C:\Program Files\RedHat\Podman</b>  </dd>
</dl>
<p><b>hooks_dir</b>=[&quot;/etc/containers/oci/hooks.d&quot;, ...]</p>

<p>Path to the OCI hooks directories for automatically executed hooks.</p>

<p><b>cdi_spec_dirs</b>=[&quot;/etc/cdi&quot;, &quot;/var/run/cdi&quot;, ...]</p>

<p>Directories to scan for CDI Spec files.</p>

<p><b>image_default_format</b>=&quot;oci&quot;|&quot;v2s2&quot;|&quot;v2s1&quot;</p>

<p>Manifest Type (oci, v2s2, or v2s1) to use when pulling, pushing, building container images. By default images pulled and pushed match the format of the source image. Building/committing defaults to OCI. Note: <b>image_build_format</b> is deprecated.</p>

<p><b>image_default_transport</b>=&quot;docker://&quot;</p>

<p>Default transport method for pulling and pushing images.</p>

<p><b>image_parallel_copies</b>=0</p>

<p>Maximum number of image layers to be copied (pulled/pushed) simultaneously. Not setting this field will fall back to containers/image defaults. (6)</p>

<p><b>image_volume_mode</b>=&quot;bind&quot;</p>

<p>Tells container engines how to handle the built-in image volumes.</p>
<ul> <li>bind: An anonymous named volume will be created and mounted into the container.</li> <li>tmpfs: The volume is mounted onto the container as a tmpfs, which allows the users to create content that disappears when the container is stopped.</li> <li>ignore: All volumes are just ignored and no action is taken.  </li>
</ul>
<p><b>infra_command</b>=&quot;/pause&quot;</p>

<p>Infra (pause) container image command for pod infra containers. When running a pod, we start a <b>/pause</b> process in a container to hold open the namespaces associated with the pod. This container does nothing other than sleep, reserving the pod's resources for the lifetime of the pod.</p>

<p><b>infra_image</b>=&quot;&quot;</p>

<p>Infra (pause) container image for pod infra containers. When running a pod, we start a <b>pause</b> process in a container to hold open the namespaces associated with the pod. This container does nothing other than sleep, reserving the pod's resources for the lifetime of the pod. By default container engines run a built-in container using the pause executable. If you want override specify an image to pull.</p>

<p><b>kube_generate_type</b>=&quot;pod&quot;</p>

<p>Default Kubernetes kind/specification of the kubernetes yaml generated with the <b>podman kube generate</b> command. The possible options are <b>pod</b> and <b>deployment</b>.</p>

<p><b>lock_type</b>=&quot;shm&quot;</p>

<p>Specify the locking mechanism to use; valid values are &quot;shm&quot; and &quot;file&quot;. Change the default only if you are sure of what you are doing, in general &quot;file&quot; is useful only on platforms where cgo is not available for using the faster &quot;shm&quot; lock type. You may need to run &quot;podman system renumber&quot; after you change the lock type.</p>

<p><b>multi_image_archive</b>=false</p>

<p>Allows for creating archives (e.g., tarballs) with more than one image. Some container engines, such as Podman, interpret additional arguments as tags for one image and hence do not store more than one image. The default behavior can be altered with this option.</p>

<p><b>namespace</b>=&quot;&quot;</p>

<p>Default engine namespace. If the engine is joined to a namespace, it will see only containers and pods that were created in the same namespace, and will create new containers and pods in that namespace. The default namespace is &quot;&quot;, which corresponds to no namespace. When no namespace is set, all containers and pods are visible.</p>

<p><b>network_cmd_path</b>=&quot;&quot;</p>

<p>Path to the slirp4netns binary.</p>

<p><b>network_cmd_options</b>=[]</p>

<p>Default options to pass to the slirp4netns binary.</p>

<p>Valid options values are:</p>
<ul> <li><b>allow_host_loopback=true|false</b>: Allow the slirp4netns to reach the host loopback IP (<b>10.0.2.2</b>). Default is false.</li> <li><b>mtu=MTU</b>: Specify the MTU to use for this network. (Default is <b>65520</b>).</li> <li><b>cidr=CIDR</b>: Specify ip range to use for this network. (Default is <b>10.0.2.0/24</b>).</li> <li><b>enable_ipv6=true|false</b>: Enable IPv6. Default is true. (Required for <b>outbound_addr6</b>).</li> <li><b>outbound_addr=INTERFACE</b>: Specify the outbound interface slirp should bind to (ipv4 traffic only).</li> <li><b>outbound_addr=IPv4</b>: Specify the outbound ipv4 address slirp should bind to.</li> <li><b>outbound_addr6=INTERFACE</b>: Specify the outbound interface slirp should bind to (ipv6 traffic only).</li> <li><b>outbound_addr6=IPv6</b>: Specify the outbound ipv6 address slirp should bind to.</li> <li><b>port_handler=rootlesskit</b>: Use rootlesskit for port forwarding. Default. Note: Rootlesskit changes the source IP address of incoming packets to a IP address in the container network namespace, usually <b>10.0.2.100</b>. If your application requires the real source IP address, e.g. web server logs, use the slirp4netns port handler. The rootlesskit port handler is also used for rootless containers when connected to user-defined networks.</li> <li><b>port_handler=slirp4netns</b>: Use the slirp4netns port forwarding, it is slower than rootlesskit but preserves the correct source IP address. This port handler cannot be used for user-defined networks.  </li>
</ul>
<p><b>no_pivot_root</b>=false</p>

<p>Whether to use chroot instead of pivot_root in the runtime.</p>

<p><b>num_locks</b>=2048</p>

<p>Number of locks available for containers, pods, and volumes. Each created container, pod, or volume consumes one lock. Locks are recycled and can be reused after the associated container, pod, or volume is removed. The default number available is 2048. If this is changed, a lock renumbering must be performed, using the <b>podman system renumber</b> command.</p>

<p><b>pod_exit_policy</b>=&quot;continue&quot;</p>

<p>Set the exit policy of the pod when the last container exits. Supported policies are:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b>Exit Policy</b></td> <td><b>Description</b></td> </tr> <tr> <td><i>continue</i></td> <td>The pod continues running when the last container exits. Used by default.</td> </tr> <tr> <td><i>stop</i></td> <td>The pod is stopped when the last container exits. Used in <b>play kube</b>.</td> </tr>
</table>

<p><b>pull_policy</b>=&quot;always&quot;|&quot;missing&quot;|&quot;never&quot;</p>

<p>Pull image before running or creating a container. The default is <b>missing</b>.</p>
<ul> <li><b>missing</b>: attempt to pull the latest image from the registries listed in <b>registries.conf</b> if a local image does not exist. Raise an error if the image is not in any listed registry and is not present locally.</li> <li><b>always</b>: pull the image from the first registry it is found in as listed in <b>registries.conf</b>. Raise an error if not found in the registries, even if the image is present locally.</li> <li><b>never</b>: do not pull the image from the registry, use only the local version. Raise an error if the image is not present locally.  </li>
</ul>
<p><b>remote</b> = false</p>

<p>Indicates whether the application should be running in remote mode. This flag modifies the <b>--remote</b> option on container engines. Setting the flag to true will default <b>podman --remote=true</b> for access to the remote Podman service.</p>

<p><b>retry</b> = 3</p>

<p>Number of times to retry pulling/pushing images in case of failure.</p>

<p><b>retry_delay</b> = &quot;&quot;</p>

<p>Delay between retries in case pulling/pushing image fails. If set, container engines will retry at the set interval, otherwise they delay 2 seconds and then exponentially back off.</p>

<p><b>runtime</b>=&quot;&quot;</p>

<p>Default OCI specific runtime in runtimes that will be used by default. Must refer to a member of the runtimes table. Default runtime will be searched for on the system using the priority: &quot;crun&quot;, &quot;runc&quot;, &quot;runj&quot;, &quot;kata&quot;, &quot;runsc&quot;, &quot;ocijail&quot;</p>

<p><b>runtime_supports_json</b>=[&quot;crun&quot;, &quot;crun-vm&quot;, &quot;runc&quot;, &quot;kata&quot;, &quot;runsc&quot;, &quot;youki&quot;, &quot;krun&quot;]</p>

<p>The list of the OCI runtimes that support <b>--format=json</b>.</p>

<p><b>runtime_supports_kvm</b>=[&quot;kata&quot;, &quot;krun&quot;]</p>

<p>The list of OCI runtimes that support running containers with KVM separation.</p>

<p><b>runtime_supports_nocgroups</b>=[&quot;crun&quot;, &quot;crun-vm&quot;, &quot;krun&quot;]</p>

<p>The list of OCI runtimes that support running containers without CGroups.</p>

<p><b>image_copy_tmp_dir</b>=&quot;/var/tmp&quot;</p>

<p>Default location for storing temporary container image content. Can be overridden with the TMPDIR environment variable. If you specify &quot;storage&quot;, then the location of the container/storage tmp directory will be used. If set then it is the users responsibility to cleanup storage. Configure <a href="/docs/linux/man/5-tmpfiles-d/">tmpfiles.d</a>(5) to cleanup storage.</p>

<p><b>service_timeout</b>=<b>5</b></p>

<p>Number of seconds to wait without a connection before the <b>podman system service</b> times out and exits</p>

<p><b>static_dir</b>=&quot;/var/lib/containers/storage/libpod&quot;</p>

<p>Directory for persistent libpod files (database, etc). By default this will be configured relative to where containers/storage stores containers.</p>

<p><b>stop_timeout</b>=10</p>

<p>Number of seconds to wait for container to exit before sending kill signal.</p>

<p><b>exit_command_delay</b>=300</p>

<p>Number of seconds to wait for the API process for the exec call before sending exit command mimicking the Docker behavior of 5 minutes (in seconds).</p>

<p><b>tmp_dir</b>=&quot;/run/libpod&quot;</p>

<p>The path to a temporary directory to store per-boot container. Must be a tmpfs (wiped after reboot).</p>

<p><b>volume_path</b>=&quot;/var/lib/containers/storage/volumes&quot;</p>

<p>Directory where named volumes will be created in using the default volume driver. By default this will be configured relative to where containers/storage store containers. This convention is followed by the default volume driver, but may not be by other drivers.</p>

<p><b>chown_copied_files</b>=true</p>

<p>Determines whether file copied into a container will have changed ownership to the primary uid/gid of the container.</p>

<p><b>compression_format</b>=&quot;gzip&quot;</p>

<p>Specifies the compression format to use when pushing an image. Supported values are: <b>gzip</b>, <b>zstd</b> and <b>zstd:chunked</b>. This field is ignored when pushing images to the docker-daemon and docker-archive formats. It is also ignored when the manifest format is set to v2s2. <b>zstd:chunked</b> is incompatible with encrypting images, and will be treated as <b>zstd</b> with a warning in that case.</p>

<p><b>compression_level</b>=&quot;5&quot;</p>

<p>The compression level to use when pushing an image. Valid options depend on the compression format used. For gzip, valid options are 1-9, with a default of 5. For zstd, valid options are 1-20, with a default of 3.</p>
 <h2>SERVICE DESTINATION TABLE</h2>
<p>The <b>engine.service_destinations</b> table contains configuration options used to set up remote connections to the podman service for the podman API.</p>

<p><b>[engine.service_destinations.{name}]</b> URI to access the Podman service <b>uri=&quot;ssh://user@production.example.com/run/user/1001/podman/podman.sock&quot;</b></p>

<p>Example URIs:</p>
<ul> <li><b>rootless local</b> - unix:///run/user/1000/podman/podman.sock</li> <li><b>rootless remote</b> - ssh://user@engineering.lab.company.com/run/user/1000/podman/podman.sock</li> <li><b>rootful local</b> - unix:///run/podman/podman.sock</li> <li><b>rootful remote</b> - ssh://root@10.10.1.136:22/run/podman/podman.sock</li> <li><b>tcp/tls remote</b> - tcp://10.10.1.136:9443  </li>
</ul>
<p><b>identity=&quot;~/.ssh/id_rsa</b></p>

<p>Path to file containing ssh identity key</p>

<p><b>tls_cert=&quot;/path/to/certs/podman/tls.crt&quot;</b></p>

<p>Path to PEM file containing TLS client certificate</p>

<p><b>tls_key=&quot;/path/to/certs/podman/tls.key&quot;</b></p>

<p>Path to PEM file containing TLS client certificate private key</p>

<p><b>tls_ca=&quot;/path/to/certs/podman/ca.crt&quot;</b></p>

<p>Path to PEM file containing TLS certificate authority (CA) bundle</p>

<p><b>[engine.runtimes_flags]</b></p>

<p>Lists of default runtime flags for each valid OCI runtime (crun, runc, kata, runsc, krun, etc).</p>

<p>To list the supported flags, please consult the documentation of the selected container runtime.</p>

<p><b>[engine.volume_plugins]</b></p>

<p>A table of all the enabled volume plugins on the system. Volume plugins can be used as the backend for Podman named volumes. Individual plugins are specified below, as a map of the plugin name (what the plugin will be called) to its path (filepath of the plugin's unix socket).</p>

<p><b>[engine.platform_to_oci_runtime]</b></p>

<p>Allows end users to switch the OCI runtime on the bases of container image's platform string. Following config field contains a map of <b>platform/string = oci_runtime</b>.</p>
 <h2>SECRET TABLE</h2>
<p>The <b>secret</b> table contains settings for the configuration of the secret subsystem.</p>

<p><b>driver</b>=file</p>

<p>Name of the secret driver to be used. Currently valid values are: <br/> * file <br/> * pass</p>

<p><b>[secrets.opts]</b></p>

<p>The driver specific options object.</p>
 <h2>MACHINE TABLE</h2>
<p>The <b>machine</b> table contains configurations for podman machine VMs</p>

<p><b>cpus</b>=1 Number of CPU's a machine is created with.</p>

<p><b>disk_size</b>=10</p>

<p>The size of the disk in GB created when init-ing a podman-machine VM</p>

<p><b>image</b>=&quot;&quot;</p>

<p>Image used when creating a new VM using <b>podman machine init</b>. Can be specified as a registry with a bootable OCI artifact, download URL, or a local path. Registry target must be in the form of <b>docker://registry/repo/image:version</b>. Container engines translate URIs $OS and $ARCH to the native OS and ARCH. URI &quot;https://example.com/$OS/$ARCH/foobar.ami&quot; would become &quot;https://example.com/linux/amd64/foobar.ami&quot; on a Linux AMD machine. If unspecified, the default Podman machine image will be used.</p>

<p><b>memory</b>=2048</p>

<p>Memory in MB a machine is created with.</p>

<p><b>user</b>=&quot;&quot;</p>

<p>Username to use and create on the podman machine OS for rootless container access. The default value is <b>user</b>. On Linux/Mac the default is<b>core</b>.</p>

<p><b>volumes</b>=[&quot;$HOME:$HOME&quot;]</p>

<p>Host directories to be mounted as volumes into the VM by default. Environment variables like $HOME as well as complete paths are supported for the source and destination. An optional third field <b>:ro</b> can be used to tell the container engines to mount the volume readonly.</p>

<p>On Mac, the default volumes are:</p>

<p>[ &quot;/Users:/Users&quot;, &quot;/private:/private&quot;, &quot;/var/folders:/var/folders&quot; ]</p>

<p><b>provider</b>=&quot;&quot;</p>

<p>Virtualization provider to be used for running a podman-machine VM. Empty value is interpreted as the default provider for the current host OS.</p>

<table border="1" style="border-style: solid;"> <tr> <td><b>Platform</b></td> <td><b>Default Virtualization provider</b></td> <td><b>Optional</b></td> </tr> <tr> <td>Linux</td> <td>&quot;&quot; (qemu)</td> <td>None</td> </tr> <tr> <td>Windows</td> <td>&quot;&quot; (&quot;wsl&quot;: Windows Subsystem for Linux)</td> <td>&quot;hyperv&quot; (Windows Server Virtualization)</td> </tr> <tr> <td>Mac</td> <td>&quot;&quot; (&quot;applehv&quot;: Apple Hypervisor)</td> <td>&quot;libkrun&quot; (Launch machine via libkrun platform, optimized for sharing GPU with the machine)</td> </tr>
</table>

<p><b>rosetta</b>=&quot;true&quot;</p>

<p>Rosetta supports running x86_64 Linux binaries on a Podman machine on Apple silicon. The default value is <b>true</b>. Supported on AppleHV(arm64) machines only.</p>
 <h2>FARMS TABLE</h2>
<p>The <b>farms</b> table contains configuration options used to group up remote connections into farms that will be used when sending out builds to different machines in a farm via <b>podman buildfarm</b>.</p>

<p><b>default</b>=&quot;&quot;</p>

<p>The default farm to use when farming out builds.</p>

<p><b>[farms.list]</b></p>

<p>Map of farms created where the key is the farm name and the value is the list of system connections.</p>
 <h2>PODMANSH TABLE</h2>
<p>The <b>podmansh</b> table contains configuration options used by podmansh.</p>

<p><b>shell</b>=&quot;/bin/sh&quot;</p>

<p>The shell to spawn in the container. The default value is <b>/bin/sh</b>.</p>

<p><b>container</b>=&quot;podmansh&quot;</p>

<p>Name of the container that podmansh joins. The default value is <b>podmansh</b>.</p>

<p><b>timeout</b>=0</p>

<p>Number of seconds to wait for podmansh logins. This value if favoured over the deprecated field <b>engine.podmansh_timeout</b> if set. The default value is 30.</p>

 <h2>FILES</h2>
<p><b>containers.conf</b></p>

<p>Distributions often provide a <b>/usr/share/containers/containers.conf</b> file to provide a default configuration. Administrators can override fields in this file by creating <b>/etc/containers/containers.conf</b> to specify their own configuration. They may also drop <b>.conf</b> files in <b>/etc/containers/containers.conf.d</b> which will be loaded in alphanumeric order. For user specific configuration it reads <b>\$XDG_CONFIG_HOME/containers/containers.conf</b> and <b>\$XDG_CONFIG_HOME/containers/containers.conf.d/*.conf</b> files. When <b>$XDG_CONFIG_HOME</b> is not set it falls back to using <b>$HOME/.config</b> instead.</p>

<p>Fields specified in a containers.conf file override the default options, as well as options in previously loaded containers.conf files.</p>

<p><b>storage.conf</b></p>

<p>The <b>/etc/containers/storage.conf</b> file is the default storage configuration file. Rootless users can override fields in the storage config by creating <b>$HOME/.config/containers/storage.conf</b>.</p>

<p>If the <b>CONTAINERS_STORAGE_CONF</b> path environment variable is set, this path is used for the storage.conf file rather than the default. This is primarily used for testing.</p>

 <h2>SEE ALSO</h2>
<p>containers-storage.conf(5), containers-policy.json(5), containers-registries.conf(5), <a href="/docs/linux/man/5-tmpfiles-d/">tmpfiles.d</a>(5)</p>
