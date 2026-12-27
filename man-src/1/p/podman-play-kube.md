---
title: "podman-play-kube(1)"
name: "podman-play-kube"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-play-kube/"
description: "podman-kube-play – Create containers, pods and volumes based on Kubernetes YAML"
---

<p>podman-kube-play – Create containers, pods and volumes based on Kubernetes YAML</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman kube play [options] file.yml|-|https://website.io/file.yml</code></pre><h2>DESCRIPTION</h2>
<p><b>podman kube play</b> reads in a structured file of Kubernetes YAML. It recreates the containers, pods, or volumes described in the YAML. Containers within a pod are then started, and the ID of the new Pod or the name of the new Volume is output. If the YAML file is specified as &quot;-&quot;, then <b>podman kube play</b> reads the YAML file from stdin. The input can also be a URL that points to a YAML file such as https://podman.io/demo.yml. <b>podman kube play</b> reads the YAML from the URL and create pods and containers from it.</p>

<p>Using the <b>--down</b> command line option, it is also capable of tearing down the pods created by a previous run of <b>podman kube play</b>.</p>

<p>Using the <b>--replace</b> command line option, it tears down the pods(if any) created by a previous run of <b>podman kube play</b> and recreate the pods with the Kubernetes YAML file.</p>

<p>Ideally the input file is created by the Podman command (see podman-kube-generate(1)). This guarantees a smooth import and expected results.</p>

<p>Currently, the supported Kubernetes kinds are:</p>
<ul> <li>Pod</li> <li>Deployment</li> <li>PersistentVolumeClaim</li> <li>ConfigMap</li> <li>Secret</li> <li>DaemonSet</li> <li>Job  </li>
</ul>
<p><b>Kubernetes Pods or Deployments</b></p>

<p>Only five volume types are supported by kube play, the <i>hostPath</i>, <i>emptyDir</i>, <i>configMap</i>, <i>persistentVolumeClaim</i>, and <i>image</i> volume types.</p>
<ul> <li>When using the <i>hostPath</i> volume type, only the <i>default (empty)</i>, <i>DirectoryOrCreate</i>, <i>Directory</i>, <i>FileOrCreate</i>, <i>File</i>, <i>Socket</i>, <i>CharDevice</i> and <i>BlockDevice</i> subtypes are supported. Podman interprets the value of <i>hostPath</i> <i>path</i> as a file path when it contains at least one forward slash, otherwise Podman treats the value as the name of a named volume.</li> <li>When using a <i>persistentVolumeClaim</i>, the value for <i>claimName</i> is the name for the Podman named volume.</li> <li>When using an <i>emptyDir</i> volume, Podman creates an anonymous volume that is attached the containers running inside the pod and is deleted once the pod is removed.</li> <li>When using an <i>configMap</i> volume, Podman creates an anonymous volume that is attached the containers running inside the pod and is deleted once the pod is removed.</li> <li>When using an <i>image</i> volume, Podman creates a read-only image volume with an empty subpath (the whole image is mounted). The image must already exist locally. It is supported in rootful mode only.  </li>
</ul>
<p>Note: The default restart policy for containers is <b>always</b>. You can change the default by setting the <b>restartPolicy</b> field in the spec.</p>

<p>Note: When playing a kube YAML with init containers, the init container is created with init type value <b>once</b>. To change the default type, use the <b>io.podman.annotations.init.container.type</b> annotation to set the type to <b>always</b>.</p>

<p>Note: <i>hostPath</i> volume types created by kube play is given an SELinux shared label (z), bind mounts are not relabeled (use <b>chcon -t container_file_t -R &lt;directory&gt;</b>).</p>

<p>Note: To set userns of a pod, use the <b>io.podman.annotations.userns</b> annotation in the pod/deployment definition. For example, <b>io.podman.annotations.userns=keep-id</b> annotation tells Podman to create a user namespace where the current rootless user's UID:GID are mapped to the same values in the container. This can be overridden with the <b>--userns</b> flag.</p>

<p>Note: Use the <b>io.podman.annotations.volumes-from</b> annotation to bind mount volumes of one container to another. You can mount volumes from multiple source containers to a target container. The source containers that belong to the same pod must be defined before the source container in the kube YAML. The annotation format is <b>io.podman.annotations.volumes-from/targetContainer: &quot;sourceContainer1:mountOpts1;sourceContainer2:mountOpts2&quot;</b>.</p>

<p>Note: If the <b>:latest</b> tag is used, Podman attempts to pull the image from a registry. If the image was built locally with Podman or Buildah, it has <b>localhost</b> as the domain, in that case, Podman uses the image from the local store even if it has the <b>:latest</b> tag.</p>

<p>Note: The command <b>podman play kube</b> is an alias of <b>podman kube play</b>, and performs the same function.</p>

<p>Note: The command <b>podman kube down</b> can be used to stop and remove pods or containers based on the same Kubernetes YAML used by <b>podman kube play</b> to create them.</p>

<p>Note: To customize the name of the infra container created during <b>podman kube play</b>, use the <b>io.podman.annotations.infra.name</b> annotation in the pod definition. This annotation is automatically set when generating a kube yaml from a pod that was created with the <b>--infra-name</b> flag set.</p>

<p>Note: Use the <b>io.podman.annotations.pids-limit/$ctrname</b> annotation to configure the pod's pids limit.</p>

<p>Note: Use the <b>io.podman.annotations.cpuset/$ctrname</b> annotation to restrict a container's execution to a specific set of CPU cores. This is equivalent to the <b>--cpuset-cpus=number</b> option in podman-run(1).</p>

<p>Note: Use the <b>io.podman.annotations.memory-nodes/$ctrname</b> annotation to restrict a container's memory allocations to a specific set of memory nodes on NUMA systems. This is equivalent to the <b>--cpuset-mems=nodes</b> option in podman-run(1).</p>

<p><b>Kubernetes PersistentVolumeClaims</b></p>

<p>A Kubernetes PersistentVolumeClaim represents a Podman named volume. Only the PersistentVolumeClaim name is required by Podman to create a volume. Kubernetes annotations can be used to make use of the available options for Podman volumes.</p>
<ul> <li>volume.podman.io/driver</li> <li>volume.podman.io/device</li> <li>volume.podman.io/type</li> <li>volume.podman.io/uid</li> <li>volume.podman.io/gid</li> <li>volume.podman.io/mount-options</li> <li>volume.podman.io/import-source</li> <li>volume.podman.io/image  </li>
</ul>
<p>Use <b>volume.podman.io/import-source</b> to import the contents of the tarball (.tar, .tar.gz, .tgz, .bzip, .tar.xz, .txz, .tar.zst) specified in the annotation's value into the created Podman volume</p>

<p>Kube play is capable of building images on the fly given the correct directory layout and Containerfiles. This option is not available for remote clients, including Mac and Windows (excluding WSL2) machines, yet. Consider the following excerpt from a YAML file:</p>

<pre>apiVersion: v1
kind: Pod
metadata:
...
spec:
  containers:
  - name: container
    image: foobar
...
</pre>

<p>If there is a directory named <b>foobar</b> in the current working directory with a file named <b>Containerfile</b> or <b>Dockerfile</b>, Podman kube play builds that image and name it <b>foobar</b>. An example directory structure for this example looks like:</p>

<pre>|- mykubefiles
    |- myplayfile.yaml
    |- foobar
         |- Containerfile
</pre>

<p>The build considers <b>foobar</b> to be the context directory for the build. If there is an image in local storage called <b>foobar</b>, the image is not built unless the <b>--build</b> flag is used. Use <b>--build=false</b> to completely disable builds.</p>

<p>Kube play supports CDI (Container Device Interface) device selectors to share host devices (e.g. GPUs) with containers. The configuration format follows Kubernetes extended resource management:</p>

<pre>apiVersion: v1
kind: Pod
spec:
  containers:
  - name: container
    resources:
      limits:
        nvidia.com/gpu=all: 1
</pre>

<p>To enable sharing host devices, analogous to using the <b>--device</b> flag Podman kube supports a custom CDI selector: <b>podman.io/device=&lt;host device path&gt;</b>.</p>

<p><b>Kubernetes ConfigMap</b></p>

<p>Kubernetes ConfigMap can be referred as a source of environment variables or volumes in Pods or Deployments. ConfigMaps aren't a standalone object in Podman; instead, when a container uses a ConfigMap, Podman creates environment variables or volumes as needed.</p>

<p>For example, the following YAML document defines a ConfigMap and then uses it in a Pod:</p>

<pre>apiVersion: v1
kind: ConfigMap
metadata:
  name: foo
data:
    FOO: bar
---
apiVersion: v1
kind: Pod
metadata:
  name: foobar
spec:
  containers:
  - name: container-1
    image: foobar
    envFrom:
    - configMapRef:
        name: foo
        optional: false
</pre>

<p>and as a result environment variable <b>FOO</b> is set to <b>bar</b> for container <b>container-1</b>.</p>

<p><b>Kubernetes Secret</b></p>

<p>Kubernetes Secret represents a Podman named secret. The Kubernetes Secret is saved as a whole and may be referred to as a source of environment variables or volumes in Pods or Deployments.</p>

<p>For example, the following YAML document defines a Secret and then uses it in a Pod:</p>

<pre>kind: Secret
apiVersion: v1
metadata:
  name: foo
data:
  foo: YmFy # base64 for bar
---
apiVersion: v1
kind: Pod
metadata:
  name: foobar
spec:
  containers:
  - name: container-1
    image: foobar
    env:
    - name: FOO
      valueFrom:
        secretKeyRef:
          name: foo
          key: foo
</pre>

<p>and as a result environment variable <b>FOO</b> is set to <b>bar</b> for container <b>container-1</b>.</p>

<p><b>Automounting Volumes (deprecated)</b></p>

<p>Note: The automounting annotation is deprecated. Kubernetes has native support for image volumes and that should be used rather than this podman-specific annotation.</p>

<p>An image can be automatically mounted into a container if the annotation <b>io.podman.annotations.kube.image.automount/$ctrname</b> is given. The following rules apply:</p>
<ul> <li>The image must already exist locally.</li> <li>The image must have at least 1 volume directive.</li> <li>The path given by the volume directive will be mounted from the image into the container. For example, an image with a volume at <b>/test/test_dir</b> will have <b>/test/test_dir</b> in the image mounted to <b>/test/test_dir</b> in the container.</li> <li>Multiple images can be specified. If multiple images have a volume at a specific path, the last image specified trumps.</li> <li>The images are always mounted read-only.</li> <li>Images to mount are defined in the annotation &quot;io.podman.annotations.kube.image.automount/$ctrname&quot; as a semicolon-separated list. They are mounted into a single container in the pod, not the whole pod. The annotation can be specified for additional containers if additional mounts are required.  </li>
</ul> <h2>OPTIONS</h2> <h3><b>--annotation</b>=<i>key=value</i></h3>
<p>Add an annotation to the container or pod. This option can be set multiple times.</p>

<p>Note: For <b>podman kube play</b>, the <b>--annotation</b> flag adds Podman-specific annotations to the containers and pods created by Podman, not to the Kubernetes YAML itself. These annotations can be used to configure Podman-specific features like user namespaces (<b>io.podman.annotations.userns</b>), volumes-from (<b>io.podman.annotations.volumes-from</b>), and other container behaviors.</p>
 <h3><b>--authfile</b>=<i>path</i></h3>
<p>Path of the authentication file. Default is <b>${XDG_RUNTIME_DIR}/containers/auth.json</b> on Linux, and <b>$HOME/.config/containers/auth.json</b> on Windows/macOS. The file is created by <b>podman login</b>. If the authorization state is not found there, <b>$HOME/.docker/config.json</b> is checked, which is set using <b>docker login</b>.</p>

<p>Note: There is also the option to override the default path of the authentication file by setting the <b>REGISTRY_AUTH_FILE</b> environment variable. This can be done with <b>export REGISTRY_AUTH_FILE=</b><i>path</i><b></b><i>.</i></p>
 <h3><b>--build</b></h3>
<p>Build images even if they are found in the local storage. Use <b>--build=false</b> to completely disable builds. (This option is not available with the remote Podman client)</p>

<p>Note: You can also override the default isolation type by setting the BUILDAH_ISOLATION environment variable. export BUILDAH_ISOLATION=oci. See podman-build.1.md for more information.</p>
 <h3><b>--cert-dir</b>=<i>path</i></h3>
<p>Use certificates at <i>path</i> (*.crt, *.cert, *.key) to connect to the registry. (Default: /etc/containers/certs.d) For details, see <b>containers-certs.d(5)</b>. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>
 <h3><b>--configmap</b>=<i>path</i></h3>
<p>Use Kubernetes configmap YAML at path to provide a source for environment variable values within the containers of the pod. (This option is not available with the remote Podman client)</p>

<p>Note: The <i>--configmap</i> option can be used multiple times or a comma-separated list of paths can be used to pass multiple Kubernetes configmap YAMLs. The YAML file may be in a multi-doc YAML format. But, it must container only configmaps</p>
 <h3><b>--context-dir</b>=<i>path</i></h3>
<p>Use <i>path</i> as the build context directory for each image. Requires --build option be true. (This option is not available with the remote Podman client)</p>
 <h3><b>--creds</b>=<i>[username[:password]]</i></h3>
<p>The [username[:password]] to use to authenticate with the registry, if required. If one or both values are not supplied, a command line prompt appears and the value can be entered. The password is entered without echo.</p>

<p>Note that the specified credentials are only used to authenticate against target registries. They are not used for mirrors or when the registry gets rewritten (see <b>containers-registries.conf(5)</b>); to authenticate against those consider using a <b>containers-auth.json(5)</b> file.</p>
 <h3><b>--force</b></h3>
<p>Tear down the volumes linked to the PersistentVolumeClaims as part of --down</p>
 <h3><b>--help</b>, <b>-h</b></h3>
<p>Print usage statement</p>
 <h3><b>--ip</b>=<i>IP</i> <i>address</i></h3>
<p>Assign a static ip address to the pod. This option can be specified several times when kube play creates more than one pod. Note: When joining multiple networks use the <b>--network name:ip=&lt;ip&gt;</b> syntax.</p>
 <h3><b>--log-driver</b>=<i>driver</i></h3>
<p>Set logging driver for all created containers.</p>
 <h3><b>--log-opt</b>=<i>name=value</i></h3>
<p>Logging driver specific options.</p>

<p>Set custom logging configuration. The following *name*s are supported:</p>

<p><b>path</b>: specify a path to the log file <br/> (e.g. <b>--log-opt path=/var/log/container/mycontainer.json</b>);</p>

<p><b>max-size</b>: specify a max size of the log file <br/> (e.g. <b>--log-opt max-size=10mb</b>);</p>

<p><b>tag</b>: specify a custom log tag for the container <br/> (e.g. <b>--log-opt tag=&quot;{{.ImageName}}&quot;</b>. It supports the same keys as <b>podman inspect --format</b>. This option is currently supported only by the <b>journald</b> log driver.</p>
 <h3><b>--mac-address</b>=<i>MAC</i> <i>address</i></h3>
<p>Assign a static mac address to the pod. This option can be specified several times when kube play creates more than one pod. Note: When joining multiple networks use the <b>--network name:mac=&lt;mac&gt;</b> syntax.</p>
 <h3><b>--network</b>=<i>mode</i>, <b>--net</b></h3>
<p>Set the network mode for the pod.</p>

<p>Valid <i>mode</i> values are:</p>
<dl> 
<dt>•</dt> 
<dd><b>bridge[:OPTIONS,...]</b>: Create a network stack on the default bridge. This is the default for rootful containers. It is possible to specify these additional options:</dd>
</dl> <ul> <li><b>alias=</b><i>name</i>: Add network-scoped alias for the container.</li> <li><b>ip=</b><i>IPv4</i>: Specify a static IPv4 address for this container.</li> <li><b>ip6=</b><i>IPv6</i>: Specify a static IPv6 address for this container.</li> <li><b>mac=</b><i>MAC</i>: Specify a static MAC address for this container.</li> <li><b>interface_name=</b><i>name</i>: Specify a name for the created network interface inside the container.</li> <li><b>host_interface_name=</b><i>name</i>: Specify a name for the created network interface outside the container.</li>
</ul> <dl> 
 
<dd>Any other options will be passed through to netavark without validation. This can be useful to pass arguments to netavark plugins. <p>For example, to set a static ipv4 address and a static mac address, use <b>--network bridge:ip=10.88.0.10,mac=44:33:22:11:00:99</b>.</p> </dd>
</dl>
<ul> <li><i>&lt;network name or ID&gt;</i><b>[:OPTIONS,...]</b>: Connect to a user-defined network; this is the network name or ID from a network created by <b>podman network create</b>. It is possible to specify the same options described under the bridge mode above. Use the <b>--network</b> option multiple times to specify additional networks. <br/> For backwards compatibility it is also possible to specify comma-separated networks on the first <b>--network</b> argument, however this prevents you from using the options described under the bridge section above.</li> <li><b>none</b>: Create a network namespace for the container but do not configure network interfaces for it, thus the container has no network connectivity.</li> <li><b>container:</b><i>id</i>: Reuse another container's network stack.</li> <li><b>host</b>: Use the host's network namespace for the container instead of creating an isolated namespace. Warning: This gives the container full access to abstract Unix domain sockets and to TCP/UDP sockets bound to localhost. Since these mechanisms are often used to prevent access to sensitive system services, isolating them from access by external entities, use of this option may be considered a security vulnerability.</li> <li><b>ns:</b><i>path</i>: Path to a network namespace to join.</li> <li><b>private</b>: Create a new namespace for the container. This uses the <b>bridge</b> mode for rootful containers and <b>slirp4netns</b> for rootless ones.</li> <li><b>slirp4netns[:OPTIONS,...]</b>: use <b>slirp4netns</b>(1) to create a user network stack. It is possible to specify these additional options, they can also be set with <b>network_cmd_options</b> in containers.conf:</li>
</ul> <ul> <li><b>allow_host_loopback=true|false</b>: Allow slirp4netns to reach the host loopback IP (default is 10.0.2.2 or the second IP from slirp4netns cidr subnet when changed, see the cidr option below). The default is false.</li> <li><b>mtu=</b><i>MTU</i>: Specify the MTU to use for this network. (Default is <b>65520</b>).</li> <li><b>cidr=</b><i>CIDR</i>: Specify ip range to use for this network. (Default is <b>10.0.2.0/24</b>).</li> <li><b>enable_ipv6=true|false</b>: Enable IPv6. Default is true. (Required for <b>outbound_addr6</b>).</li> <li><b>outbound_addr=</b><i>INTERFACE</i>: Specify the outbound interface slirp binds to (ipv4 traffic only).</li> <li><b>outbound_addr=</b><i>IPv4</i>: Specify the outbound ipv4 address slirp binds to.</li> <li><b>outbound_addr6=</b><i>INTERFACE</i>: Specify the outbound interface slirp binds to (ipv6 traffic only).</li> <li><b>outbound_addr6=</b><i>IPv6</i>: Specify the outbound ipv6 address slirp binds to.</li> <li><b>port_handler=rootlesskit</b>: Use rootlesskit for port forwarding. Default. <br/> Note: Rootlesskit changes the source IP address of incoming packets to an IP address in the container network namespace, usually <b>10.0.2.100</b>. If the application requires the real source IP address, e.g. web server logs, use the slirp4netns port handler. The rootlesskit port handler is also used for rootless containers when connected to user-defined networks.</li> <li><b>port_handler=slirp4netns</b>: Use the slirp4netns port forwarding, it is slower than rootlesskit but preserves the correct source IP address. This port handler cannot be used for user-defined networks.</li>
</ul> <dl> 
<dt>•</dt> 
<dd><b>pasta[:OPTIONS,...]</b>: use <b>pasta</b>(1) to create a user-mode networking stack. <br/> This is the default for rootless containers and only supported in rootless mode. <br/> By default, IPv4 and IPv6 addresses and routes, as well as the pod interface name, are copied from the host. Port forwarding preserves the original source IP address. Options described in pasta(1) can be specified as comma-separated arguments. <br/> In terms of pasta(1) options, <b>--config-net</b> is given by default, in order to configure networking when the container is started, and <b>--no-map-gw</b> is also assumed by default, to avoid direct access from container to host using the gateway address. The latter can be overridden by passing <b>--map-gw</b> in the pasta-specific options (despite not being an actual pasta(1) option). <br/> For better integration with DNS handling, <b>--dns-forward 169.254.1.1</b> is passed, and this address is added to <a href="/docs/linux/man/5-resolv-conf/">resolv.conf</a>(5) as first resolver. It is possible to pass <b>--dns-forward</b> explicitly in case a different IP address should be used. To make the <b>host.containers.internal</b> /etc/hosts entry work and allow connections to the host, <b>--map-guest-addr 169.254.1.2</b> is passed. Again, it can be set explicitly to choose a different IP address. <br/> Also, <b>-t none</b> and <b>-u none</b> are passed if, respectively, no TCP or UDP port forwarding from host to container is configured (via Podman's <b>--publish</b> or by passing the pasta <b>-t</b>/<b>-u</b> options directly), to disable automatic port forwarding based on bound ports. Similarly, <b>-T none</b> and <b>-U none</b> are given to disable the same functionality from container to host. <br/> All options can also be set in <b>containers.conf(5)</b>; see the <b>pasta_options</b> key under the network section in that file. <br/> Some examples:</dd>
</dl> <ul> <li><b>pasta:--map-gw</b>: Allow the container to directly reach the host using the gateway address.</li> <li><b>pasta:--mtu,1500</b>: Specify a 1500 bytes MTU for the <i>tap</i> interface in the container.</li> <li><b>pasta:--ipv4-only,-a,10.0.2.0,-n,24,-g,10.0.2.2,--dns-forward,10.0.2.3,-m,1500,--no-ndp,--no-dhcpv6,--no-dhcp</b>, equivalent to default slirp4netns(1) options: disable IPv6, assign <b>10.0.2.0/24</b> to the <b>tap0</b> interface in the container, with gateway <b>10.0.2.3</b>, enable DNS forwarder reachable at <b>10.0.2.3</b>, set MTU to 1500 bytes, disable NDP, DHCPv6 and DHCP support.</li> <li><b>pasta:-I,tap0,--ipv4-only,-a,10.0.2.0,-n,24,-g,10.0.2.2,--dns-forward,10.0.2.3,--no-ndp,--no-dhcpv6,--no-dhcp</b>, equivalent to default slirp4netns(1) options with Podman overrides: same as above, but leave the MTU to 65520 bytes</li> <li><b>pasta:-t,auto,-u,auto,-T,auto,-U,auto</b>: enable automatic port forwarding based on observed bound ports from both host and container sides</li> <li><b>pasta:-T,5201</b>: enable forwarding of TCP port 5201 from container to host, using the loopback interface instead of the tap interface for improved performance</li>
</ul> 
<p>When no network option is specified and <i>host</i> network mode is not configured in the YAML file, a new network stack is created and pods are attached to it making possible pod to pod communication.</p>
 <h3><b>--no-hostname</b></h3>
<p>Do not create the <i>/etc/hostname</i> file in the containers.</p>

<p>By default, Podman manages the <i>/etc/hostname</i> file, adding the container's own hostname. When the <b>--no-hostname</b> option is set, the image's <i>/etc/hostname</i> will be preserved unmodified if it exists.</p>
 <h3><b>--no-hosts</b></h3>
<p>Do not modify the <b>/etc/hosts</b> file in the pod.</p>

<p>Podman assumes control over the pod's <b>/etc/hosts</b> file by default and adds entries for the container's name (see <b>--name</b> option) and hostname (see <b>--hostname</b> option), the internal <b>host.containers.internal</b> and <b>host.docker.internal</b> hosts, as well as any hostname added using the <b>--add-host</b> option. Refer to the <b>--add-host</b> option for details. Passing <b>--no-hosts</b> disables this, so that the image's <b>/etc/hosts</b> file is kept unmodified. The same can be achieved globally by setting <i>no_hosts=true</i> in <b>containers.conf</b>.</p>

<p>This option conflicts with host added in the Kubernetes YAML.</p>
 <h3><b>--no-pod-prefix</b></h3>
<p>Do not prefix container name with pod name.</p>
 <h3><b>--publish</b>=<i>[[ip:][hostPort]:]containerPort[/protocol]</i></h3>
<p>Define or override a port definition in the YAML file.</p>

<p>The lists of ports in the YAML file and the command line are merged. Matching is done by using the <b>containerPort</b> field. If <b>containerPort</b> exists in both the YAML file and the option, the latter takes precedence.</p>
 <h3><b>--publish-all</b></h3>
<p>Setting this option to <b>true</b> will expose all ports to the host, even if only specified via <b>containerPort</b> in the K8 YAML. In terms of which port will be exposed, <b>--publish</b> has higher priority than <b>hostPort</b>, has higher priority than <b>containerPort</b>.</p>

<p>If set to <b>false</b> (which is the default), only ports defined via <b>hostPort</b> or <b>--publish</b> are published on the host.</p>
 <h3><b>--quiet</b>, <b>-q</b></h3>
<p>Suppress output information when pulling images</p>
 <h3><b>--replace</b></h3>
<p>Tears down the pods created by a previous run of <b>kube play</b> and recreates the pods. This option is used to keep the existing pods up to date based upon the Kubernetes YAML.</p>
 <h3><b>--seccomp-profile-root</b>=<i>path</i></h3>
<p>Directory path for seccomp profiles (default: &quot;/var/lib/kubelet/seccomp&quot;). (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>
 <h3><b>--start</b></h3>
<p>Start the pod after creating it, set to false to only create it.</p>
 <h3><b>--tls-verify</b></h3>
<p>Require HTTPS and verify certificates when contacting registries (default: <b>true</b>). If explicitly set to <b>true</b>, TLS verification is used. If set to <b>false</b>, TLS verification is not used. If not specified, TLS verification is used unless the target registry is listed as an insecure registry in <b>containers-registries.conf(5)</b></p>
 <h3><b>--userns</b>=<i>mode</i></h3>
<p>Set the user namespace mode for the container.</p>

<p>If <b>--userns</b> is not set, the default value is determined as follows. - If <b>--pod</b> is set, <b>--userns</b> is ignored and the user namespace of the pod is used. - If the environment variable <b>PODMAN_USERNS</b> is set its value is used. - If <b>userns</b> is specified in <b>containers.conf</b> this value is used. - Otherwise, <b>--userns=host</b> is assumed.</p>

<p><b>--userns=&quot;&quot;</b> (i.e., an empty string) is an alias for <b>--userns=host</b>.</p>

<p>This option is incompatible with <b>--gidmap</b>, <b>--uidmap</b>, <b>--subuidname</b> and <b>--subgidname</b>.</p>

<p>Rootless user --userns=Key mappings:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b>Key</b></td> <td><b>Host User</b></td> <td><b>Container User</b></td> </tr> <tr> <td>auto</td> <td>$UID</td> <td>nil (Host User UID is not mapped into container.)</td> </tr> <tr> <td>host</td> <td>$UID</td> <td>0 (Default User account mapped to root user in container.)</td> </tr> <tr> <td>keep-id</td> <td>$UID</td> <td>$UID (Map user account to same UID within container.)</td> </tr> <tr> <td>keep-id:uid=200,gid=210</td> <td>$UID</td> <td>200:210 (Map user account to specified UID, GID value within container.)</td> </tr> <tr> <td>nomap</td> <td>$UID</td> <td>nil (Host User UID is not mapped into container.)</td> </tr>
</table>

<p>Valid <i>mode</i> values are:</p>

<p><b>auto</b>[:<i>OPTIONS,...</i>]: automatically create a unique user namespace.</p>
<ul> <li><b>rootful mode</b>: The <b>--userns=auto</b> flag requires that the user name <b>containers</b> be specified in the /etc/subuid and /etc/subgid files, with an unused range of subordinate user IDs that Podman containers are allowed to allocate. Example: <b>containers:2147483647:2147483648</b>.</li> <li><b>rootless mode</b>: The users range from the /etc/subuid and /etc/subgid files will be used. Note running a single container without using --userns=auto will use the entire range of UIDs and not allow further subdividing. See <a href="/docs/linux/man/5-subuid/">subuid</a>(5).  </li>
</ul>
<p>Podman allocates unique ranges of UIDs and GIDs from the <b>containers</b> subordinate user IDs. The size of the ranges is based on the number of UIDs required in the image. The number of UIDs and GIDs can be overridden with the <b>size</b> option.</p>

<p>The option <b>--userns=keep-id</b> uses all the subuids and subgids of the user. The option <b>--userns=nomap</b> uses all the subuids and subgids of the user except the user's own ID. Using <b>--userns=auto</b> when starting new containers does not work as long as any containers exist that were started with <b>--userns=nomap</b> or <b>--userns=keep-id</b> without limiting the user namespace size.</p>

<p>Valid <b>auto</b> options:</p>
<ul> <li><i>gidmapping</i>=<i>CONTAINER_GID:HOST_GID:SIZE</i>: to force a GID mapping to be present in the user namespace.</li> <li><i>size</i>=<i>SIZE</i>: to specify an explicit size for the automatic user namespace. e.g. <b>--userns=auto:size=8192</b>. If <b>size</b> is not specified, <b>auto</b> estimates a size for the user namespace.</li> <li><i>uidmapping</i>=<i>CONTAINER_UID:HOST_UID:SIZE</i>: to force a UID mapping to be present in the user namespace.  </li>
</ul>
<p>The host UID and GID in <i>gidmapping</i> and <i>uidmapping</i> can optionally be prefixed with the <b>@</b> symbol. In this case, podman will look up the intermediate ID corresponding to host ID and it will map the found intermediate ID to the container id. For details see <b>--uidmap</b>.</p>

<p><b>container:</b><i>id</i>: join the user namespace of the specified container.</p>

<p><b>host</b> or <b>&quot;&quot;</b> (empty string): run in the user namespace of the caller. The processes running in the container have the same privileges on the host as any other process launched by the calling user.</p>

<p><b>keep-id</b>: creates a user namespace where the current user's UID:GID are mapped to the same values in the container. For containers created by root, the current mapping is created into a new user namespace.</p>

<p>In addition, the init process within the container will run under the current user's UID. This behavior overrides the image's <b>USER</b> instruction unless you explicitly set <b>--user</b>.</p>

<p>Valid <b>keep-id</b> options:</p>
<ul> <li><i>uid</i>=UID: override the UID inside the container that is used to map the current user to.</li> <li><i>gid</i>=GID: override the GID inside the container that is used to map the current user to.</li> <li><i>size</i>=SIZE: override the size of the configured user namespace. It is useful to not saturate all the available IDs. Not supported when running as root.  </li>
</ul>
<p><b>nomap</b>: creates a user namespace where the current rootless user's UID:GID are not mapped into the container. This option is not allowed for containers created by the root user.</p>

<p><b>ns:</b><i>namespace</i>: run the pod in the given existing user namespace.</p>
 <h3><b>--wait</b>, <b>-w</b></h3>
<p>Run pods and containers in the foreground. Default is false.</p>

<p>At any time you can run <b>podman pod ps</b> in another shell to view a list of the running pods and containers.</p>

<p>When attached in the tty mode, you can kill the pods and containers by pressing Ctrl-C or receiving any other interrupt signals.</p>

<p>All pods, containers, and volumes created with <b>podman kube play</b> is removed upon exit.</p>
 <h2>EXAMPLES</h2>
<p>Recreate the pod and containers described in the specified host YAML file.</p>

<pre>$ podman kube play demo.yml
52182811df2b1e73f36476003a66ec872101ea59034ac0d4d3a7b40903b955a6
</pre>

<p>Recreate the pod and containers specified in a YAML file sent to stdin.</p>

<pre>$ cat demo.yml | podman kube play -
52182811df2b1e73f36476003a66ec872101ea59034ac0d4d3a7b40903b955a6
</pre>

<p>Tear down the pod and containers as described in the specified YAML file.</p>

<pre>$  podman kube play --down demo.yml
Pods stopped:
52182811df2b1e73f36476003a66ec872101ea59034ac0d4d3a7b40903b955a6
Pods removed:
52182811df2b1e73f36476003a66ec872101ea59034ac0d4d3a7b40903b955a6
</pre>

<p>Provide multiple configmap files as sources for environment variables within the specified pods and containers.</p>

<pre>$ podman kube play demo.yml --configmap configmap-foo.yml,configmap-bar.yml
52182811df2b1e73f36476003a66ec872101ea59034ac0d4d3a7b40903b955a6
$ podman kube play demo.yml --configmap configmap-foo.yml --configmap configmap-bar.yml
52182811df2b1e73f36476003a66ec872101ea59034ac0d4d3a7b40903b955a6
</pre>

<p>Create a pod connected to two networks with a static ip on each.</p>

<pre>$ podman kube play demo.yml --network net1:ip=10.89.1.5 --network net2:ip=10.89.10.10
52182811df2b1e73f36476003a66ec872101ea59034ac0d4d3a7b40903b955a6
</pre>

<p>Please take into account that networks must be created first using podman-network-create(1).</p>

<p>Create and teardown from a URL pointing to a YAML file.</p>

<pre>$ podman kube play https://podman.io/demo.yml
52182811df2b1e73f36476003a66ec872101ea59034ac0d4d3a7b40903b955a6
$ podman kube play --down https://podman.io/demo.yml
Pods stopped:
52182811df2b1e73f36476003a66ec872101ea59034ac0d4d3a7b40903b955a6
Pods removed:
52182811df2b1e73f36476003a66ec872101ea59034ac0d4d3a7b40903b955a6
</pre>

<p><b>podman kube play --down</b> does not work with a URL if the YAML file the URL points to has been changed or altered.</p>

 <h2>Podman Kube Play Support</h2>
<p>This document outlines the kube yaml fields that are currently supported by the <b>podman kube play</b> command.</p>

<p>Note: <b>N/A</b> means that the option cannot be supported in a single-node Podman environment.</p>
 <h2>Pod Fields</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Field</b></td> <td><b>Support</b></td> </tr> <tr> <td>containers</td> <td>✅</td> </tr> <tr> <td>initContainers</td> <td>✅</td> </tr> <tr> <td>imagePullSecrets</td> <td>no</td> </tr> <tr> <td>enableServiceLinks</td> <td>no</td> </tr> <tr> <td>os.name</td> <td>no</td> </tr> <tr> <td>volumes</td> <td>✅</td> </tr> <tr> <td>nodeSelector</td> <td>N/A</td> </tr> <tr> <td>nodeName</td> <td>N/A</td> </tr> <tr> <td>affinity.nodeAffinity</td> <td>N/A</td> </tr> <tr> <td>affinity.podAffinity</td> <td>N/A</td> </tr> <tr> <td>affinity.podAntiAffinity</td> <td>N/A</td> </tr> <tr> <td>tolerations.key</td> <td>N/A</td> </tr> <tr> <td>tolerations.operator</td> <td>N/A</td> </tr> <tr> <td>tolerations.effect</td> <td>N/A</td> </tr> <tr> <td>tolerations.tolerationSeconds</td> <td>N/A</td> </tr> <tr> <td>schedulerName</td> <td>N/A</td> </tr> <tr> <td>runtimeClassName</td> <td>no</td> </tr> <tr> <td>priorityClassName</td> <td>no</td> </tr> <tr> <td>priority</td> <td>no</td> </tr> <tr> <td>topologySpreadConstraints.maxSkew</td> <td>N/A</td> </tr> <tr> <td>topologySpreadConstraints.topologyKey</td> <td>N/A</td> </tr> <tr> <td>topologySpreadConstraints.whenUnsatisfiable</td> <td>N/A</td> </tr> <tr> <td>topologySpreadConstraints.labelSelector</td> <td>N/A</td> </tr> <tr> <td>topologySpreadConstraints.minDomains</td> <td>N/A</td> </tr> <tr> <td>restartPolicy</td> <td>✅</td> </tr> <tr> <td>terminationGracePeriodSeconds</td> <td>✅</td> </tr> <tr> <td>activeDeadlineSeconds</td> <td>no</td> </tr> <tr> <td>readinessGates.conditionType</td> <td>no</td> </tr> <tr> <td>hostname</td> <td>✅</td> </tr> <tr> <td>setHostnameAsFQDN</td> <td>no</td> </tr> <tr> <td>subdomain</td> <td>no</td> </tr> <tr> <td>hostAliases.hostnames</td> <td>✅</td> </tr> <tr> <td>hostAliases.ip</td> <td>✅</td> </tr> <tr> <td>dnsConfig.nameservers</td> <td>✅</td> </tr> <tr> <td>dnsConfig.options.name</td> <td>✅</td> </tr> <tr> <td>dnsConfig.options.value</td> <td>✅</td> </tr> <tr> <td>dnsConfig.searches</td> <td>✅</td> </tr> <tr> <td>dnsPolicy</td> <td>no</td> </tr> <tr> <td>hostNetwork</td> <td>✅</td> </tr> <tr> <td>hostPID</td> <td>✅</td> </tr> <tr> <td>hostIPC</td> <td>✅</td> </tr> <tr> <td>shareProcessNamespace</td> <td>✅</td> </tr> <tr> <td>serviceAccountName</td> <td>no</td> </tr> <tr> <td>automountServiceAccountToken</td> <td>no</td> </tr> <tr> <td>securityContext.runAsUser</td> <td>✅</td> </tr> <tr> <td>securityContext.runAsNonRoot</td> <td>no</td> </tr> <tr> <td>securityContext.runAsGroup</td> <td>✅</td> </tr> <tr> <td>securityContext.supplementalGroups</td> <td>✅</td> </tr> <tr> <td>securityContext.fsGroup</td> <td>no</td> </tr> <tr> <td>securityContext.fsGroupChangePolicy</td> <td>no</td> </tr> <tr> <td>securityContext.seccompProfile.type</td> <td>no</td> </tr> <tr> <td>securityContext.seccompProfile.localhostProfile</td> <td>no</td> </tr> <tr> <td>securityContext.seLinuxOptions.level</td> <td>✅</td> </tr> <tr> <td>securityContext.seLinuxOptions.role</td> <td>✅</td> </tr> <tr> <td>securityContext.seLinuxOptions.type</td> <td>✅</td> </tr> <tr> <td>securityContext.seLinuxOptions.user</td> <td>✅</td> </tr> <tr> <td>securityContext.sysctls.name</td> <td>✅</td> </tr> <tr> <td>securityContext.sysctls.value</td> <td>✅</td> </tr> <tr> <td>securityContext.windowsOptions.gmsaCredentialSpec</td> <td>no</td> </tr> <tr> <td>securityContext.windowsOptions.hostProcess</td> <td>no</td> </tr> <tr> <td>securityContext.windowsOptions.runAsUserName</td> <td>no</td> </tr>
</table>
 <h2>Container Fields</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Field</b></td> <td><b>Support</b></td> </tr> <tr> <td>name</td> <td>✅</td> </tr> <tr> <td>image</td> <td>✅</td> </tr> <tr> <td>imagePullPolicy</td> <td>✅</td> </tr> <tr> <td>command</td> <td>✅</td> </tr> <tr> <td>args</td> <td>✅</td> </tr> <tr> <td>workingDir</td> <td>✅</td> </tr> <tr> <td>ports.containerPort</td> <td>✅</td> </tr> <tr> <td>ports.hostIP</td> <td>✅</td> </tr> <tr> <td>ports.hostPort</td> <td>✅</td> </tr> <tr> <td>ports.name</td> <td>✅</td> </tr> <tr> <td>ports.protocol</td> <td>✅</td> </tr> <tr> <td>env.name</td> <td>✅</td> </tr> <tr> <td>env.value</td> <td>✅</td> </tr> <tr> <td>env.valueFrom.configMapKeyRef.key</td> <td>✅</td> </tr> <tr> <td>env.valueFrom.configMapKeyRef.name</td> <td>✅</td> </tr> <tr> <td>env.valueFrom.configMapKeyRef.optional</td> <td>✅</td> </tr> <tr> <td>env.valueFrom.fieldRef</td> <td>✅</td> </tr> <tr> <td>env.valueFrom.resourceFieldRef</td> <td>✅</td> </tr> <tr> <td>env.valueFrom.secretKeyRef.key</td> <td>✅</td> </tr> <tr> <td>env.valueFrom.secretKeyRef.name</td> <td>✅</td> </tr> <tr> <td>env.valueFrom.secretKeyRef.optional</td> <td>✅</td> </tr> <tr> <td>envFrom.configMapRef.name</td> <td>✅</td> </tr> <tr> <td>envFrom.configMapRef.optional</td> <td>✅</td> </tr> <tr> <td>envFrom.prefix</td> <td>no</td> </tr> <tr> <td>envFrom.secretRef.name</td> <td>✅</td> </tr> <tr> <td>envFrom.secretRef.optional</td> <td>✅</td> </tr> <tr> <td>volumeMounts.mountPath</td> <td>✅</td> </tr> <tr> <td>volumeMounts.name</td> <td>✅</td> </tr> <tr> <td>volumeMounts.mountPropagation</td> <td>no</td> </tr> <tr> <td>volumeMounts.readOnly</td> <td>✅</td> </tr> <tr> <td>volumeMounts.subPath</td> <td>✅</td> </tr> <tr> <td>volumeMounts.subPathExpr</td> <td>no</td> </tr> <tr> <td>volumeDevices.devicePath</td> <td>no</td> </tr> <tr> <td>volumeDevices.name</td> <td>no</td> </tr> <tr> <td>resources.limits</td> <td>✅</td> </tr> <tr> <td>resources.requests</td> <td>✅</td> </tr> <tr> <td>lifecycle.postStart</td> <td>no</td> </tr> <tr> <td>lifecycle.preStop</td> <td>no</td> </tr> <tr> <td>lifecycle.stopSignal</td> <td>✅</td> </tr> <tr> <td>terminationMessagePath</td> <td>no</td> </tr> <tr> <td>terminationMessagePolicy</td> <td>no</td> </tr> <tr> <td>livenessProbe</td> <td>✅</td> </tr> <tr> <td>readinessProbe</td> <td>no</td> </tr> <tr> <td>startupProbe</td> <td>no</td> </tr> <tr> <td>securityContext.runAsUser</td> <td>✅</td> </tr> <tr> <td>securityContext.runAsNonRoot</td> <td>no</td> </tr> <tr> <td>securityContext.runAsGroup</td> <td>✅</td> </tr> <tr> <td>securityContext.readOnlyRootFilesystem</td> <td>✅</td> </tr> <tr> <td>securityContext.procMount</td> <td>✅</td> </tr> <tr> <td>securityContext.privileged</td> <td>✅</td> </tr> <tr> <td>securityContext.allowPrivilegeEscalation</td> <td>✅</td> </tr> <tr> <td>securityContext.capabilities.add</td> <td>✅</td> </tr> <tr> <td>securityContext.capabilities.drop</td> <td>✅</td> </tr> <tr> <td>securityContext.seccompProfile.type</td> <td>no</td> </tr> <tr> <td>securityContext.seccompProfile.localhostProfile</td> <td>no</td> </tr> <tr> <td>securityContext.seLinuxOptions.level</td> <td>✅</td> </tr> <tr> <td>securityContext.seLinuxOptions.role</td> <td>✅</td> </tr> <tr> <td>securityContext.seLinuxOptions.type</td> <td>✅</td> </tr> <tr> <td>securityContext.seLinuxOptions.user</td> <td>✅</td> </tr> <tr> <td>securityContext.windowsOptions.gmsaCredentialSpec</td> <td>no</td> </tr> <tr> <td>securityContext.windowsOptions.hostProcess</td> <td>no</td> </tr> <tr> <td>securityContext.windowsOptions.runAsUserName</td> <td>no</td> </tr> <tr> <td>stdin</td> <td>no</td> </tr> <tr> <td>stdinOnce</td> <td>no</td> </tr> <tr> <td>tty</td> <td>no</td> </tr>
</table>
 <h2>PersistentVolumeClaim Fields</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Field</b></td> <td><b>Support</b></td> </tr> <tr> <td>volumeName</td> <td>no</td> </tr> <tr> <td>storageClassName</td> <td>✅</td> </tr> <tr> <td>volumeMode</td> <td>no</td> </tr> <tr> <td>accessModes</td> <td>✅</td> </tr> <tr> <td>selector</td> <td>no</td> </tr> <tr> <td>resources.limits</td> <td>no</td> </tr> <tr> <td>resources.requests</td> <td>✅</td> </tr>
</table>
 <h2>ConfigMap Fields</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Field</b></td> <td><b>Support</b></td> </tr> <tr> <td>binaryData</td> <td>✅</td> </tr> <tr> <td>data</td> <td>✅</td> </tr> <tr> <td>immutable</td> <td>no</td> </tr>
</table>
 <h2>Deployment Fields</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Field</b></td> <td><b>Support</b></td> </tr> <tr> <td>replicas</td> <td>✅ (the actual replica count is ignored and set to 1)</td> </tr> <tr> <td>selector</td> <td>✅</td> </tr> <tr> <td>template</td> <td>✅</td> </tr> <tr> <td>minReadySeconds</td> <td>no</td> </tr> <tr> <td>strategy.type</td> <td>no</td> </tr> <tr> <td>strategy.rollingUpdate.maxSurge</td> <td>no</td> </tr> <tr> <td>strategy.rollingUpdate.maxUnavailable</td> <td>no</td> </tr> <tr> <td>revisionHistoryLimit</td> <td>no</td> </tr> <tr> <td>progressDeadlineSeconds</td> <td>no</td> </tr> <tr> <td>paused</td> <td>no</td> </tr>
</table>
 <h2>DaemonSet Fields</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Field</b></td> <td><b>Support</b></td> </tr> <tr> <td>selector</td> <td>✅</td> </tr> <tr> <td>template</td> <td>✅</td> </tr> <tr> <td>minReadySeconds</td> <td>no</td> </tr> <tr> <td>strategy.type</td> <td>no</td> </tr> <tr> <td>strategy.rollingUpdate.maxSurge</td> <td>no</td> </tr> <tr> <td>strategy.rollingUpdate.maxUnavailable</td> <td>no</td> </tr> <tr> <td>revisionHistoryLimit</td> <td>no</td> </tr>
</table>
 <h2>Job Fields</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Field</b></td> <td><b>Support</b></td> </tr> <tr> <td>activeDeadlineSeconds</td> <td>no</td> </tr> <tr> <td>selector</td> <td>no (automatically set by k8s)</td> </tr> <tr> <td>template</td> <td>✅</td> </tr> <tr> <td>backoffLimit</td> <td>no</td> </tr> <tr> <td>completionMode</td> <td>no</td> </tr> <tr> <td>completions</td> <td>no (set to 1 with kube generate)</td> </tr> <tr> <td>manualSelector</td> <td>no</td> </tr> <tr> <td>parallelism</td> <td>no (set to 1 with kube generate)</td> </tr> <tr> <td>podFailurePolicy</td> <td>no</td> </tr> <tr> <td>suspend</td> <td>no</td> </tr> <tr> <td>ttlSecondsAfterFinished</td> <td>no</td> </tr>
</table>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-kube(1)</b>, <b>podman-kube-down(1)</b>, <b>podman-network-create(1)</b>, <b>podman-kube-generate(1)</b>, <b>podman-build(1)</b>, <b>containers-certs.d(5)</b></p>
