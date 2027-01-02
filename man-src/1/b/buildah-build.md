---
title: "buildah-build(1)"
name: "buildah-build"
section: "1"
letter: "b"
url: "/docs/linux/man/1-buildah-build/"
description: "buildah-build – Build an image using instructions from Containerfiles"
---

<p>buildah-build – Build an image using instructions from Containerfiles</p>
 <h2>SYNOPSIS</h2>
<p>buildah build [options] [context]</p><p>buildah bud [options] [context]</p><h2>DESCRIPTION</h2>
<p>Builds an image using instructions from one or more Containerfiles or Dockerfiles and a specified build context directory. A Containerfile uses the same syntax as a Dockerfile internally. For this document, a file referred to as a Containerfile can be a file named either 'Containerfile' or 'Dockerfile'.</p>

<p>The build context directory can be specified as the http(s) URL of an archive, git repository or Containerfile.</p>

<p>If no context directory is specified, then Buildah will assume the current working directory as build context, which should contain a Containerfile.</p>

<p>Containerfiles ending with a &quot;.in&quot; suffix will be preprocessed via <a href="/docs/linux/man/1-cpp/">cpp</a>(1). This can be useful to decompose Containerfiles into several reusable parts that can be used via CPP's <b>#include</b> directive. Notice, a Containerfile.in file can still be used by other tools when manually preprocessing them via <b>cpp -E</b>. Any comments ( Lines beginning with <b>#</b> ) in included Containerfile(s) that are not preprocess commands, will be printed as warnings during builds.</p>

<p>When the URL is an archive, the contents of the URL is downloaded to a temporary location and extracted before execution.</p>

<p>When the URL is a Containerfile, the file is downloaded to a temporary location.</p>

<p>When a Git repository is set as the URL, the repository is cloned locally and then used as the build context. A non-default branch (or commit ID) and subdirectory of the cloned git repository can be used by including their names at the end of the URL in the form <b>myrepo.git#mybranch:subdir</b>, <b>myrepo.git#mycommit:subdir</b>, or <b>myrepo.git#:subdir</b> if the subdirectory should be used from the default branch.</p>
 <h2>OPTIONS</h2>
<p><b>--add-host</b>=[]</p>

<p>Add a custom host-to-IP mapping (host:ip)</p>

<p>Add a line to /etc/hosts. The format is hostname:ip. The <b>--add-host</b> option can be set multiple times. Conflicts with the --no-hosts option.</p>

<p>Instead of an IP address, the special flag host-gateway can be given. This resolves to an IP address the container can use to connect to the host. The IP address chosen depends on your network setup, thus there's no guarantee that Buildah can determine the host-gateway address automatically, which will then cause Buildah to fail with an error message. You can overwrite this IP address using the host_containers_internal_ip option in containers.conf.</p>

<p>The host-gateway address is also used by Buildah to automatically add the host.containers.internal and host.docker.internal hostnames to /etc/hosts. You can prevent that by either giving the --no-hosts option, or by setting host_containers_internal_ip=&quot;none&quot; in containers.conf. If no host-gateway address was configured manually and Buildah fails to determine the IP address automatically, Buildah will silently skip adding these internal hostnames to /etc/hosts. If Buildah is running in a virtual machine using podman machine (this includes Mac and Windows hosts), Buildah will silently skip adding the internal hostnames to /etc/hosts, unless an IP address was configured manually; the internal hostnames are resolved by the gvproxy DNS resolver instead.</p>

<p>Buildah will use the /etc/hosts file of the host as a basis by default, i.e. any hostname present in this file will also be present in the /etc/hosts file of the container. A different base file can be configured using the base_hosts_file config in containers.conf</p>

<p><b>--all-platforms</b></p>

<p>Instead of building for a set of platforms specified using the <b>--platform</b> option, inspect the build's base images, and build for all of the platforms for which they are all available. Stages that use <i>scratch</i> as a starting point can not be inspected, so at least one non-<i>scratch</i> stage must be present for detection to work usefully.</p>

<p><b>--annotation</b> <i>annotation[=value]</i></p>

<p>Add an image <i>annotation</i> (e.g. annotation=<i>value</i>) to the image metadata. Can be used multiple times. If <i>annotation</i> is named, but neither <b>=</b> nor a <b>value</b> is provided, then the <i>annotation</i> is set to an empty value.</p>

<p>Note: this information is not present in Docker image formats, so it is discarded when writing images in Docker formats.</p>

<p><b>--arch</b>=&quot;ARCH&quot;</p>

<p>Set the ARCH of the image to be built, and that of the base image to be pulled, if the build uses one, to the provided value instead of using the architecture of the host. (Examples: arm, arm64, 386, amd64, ppc64le, s390x)</p>

<p><b>--authfile</b> <i>path</i></p>

<p>Path of the authentication file. Default is ${XDG_RUNTIME_DIR}/containers/auth.json. See <a href="/docs/linux/man/5-containers-auth-json/">containers-auth.json</a>(5) for more information. This file is created using <b>buildah login</b>.</p>

<p>If the authorization state is not found there, $HOME/.docker/config.json is checked, which is set using <b>docker login</b>.</p>

<p>Note: You can also override the default path of the authentication file by setting the REGISTRY_AUTH_FILE environment variable. <b>export REGISTRY_AUTH_FILE=path</b></p>

<p><b>--build-arg</b> <i>arg=value</i></p>

<p>Specifies a build argument and its value, which will be interpolated in instructions read from the Containerfiles in the same way that environment variables are, but which will not be added to environment variable list in the resulting image's configuration.</p>

<p>Please refer to the BUILD TIME VARIABLES ⟨#build-time-variables⟩ section for the list of variables that can be overridden within the Containerfile at run time.</p>

<p><b>--build-arg-file</b> <i>path</i></p>

<p>Specifies a file containing lines of build arguments of the form arg=value. The suggested file name is argfile.conf.</p>

<p>Comment lines beginning with <b>#</b> are ignored, along with blank lines. All others should be of the <b>arg=value</b> format passed to <b>--build-arg</b>.</p>

<p>If several arguments are provided via the <b>--build-arg-file</b> and <b>--build-arg</b> options, the build arguments will be merged across all of the provided files and command line arguments.</p>

<p>Any file provided in a <b>--build-arg-file</b> option will be read before the arguments supplied via the <b>--build-arg</b> option.</p>

<p>When a given argument name is specified several times, the last instance is the one that is passed to the resulting builds. This means <b>--build-arg</b> values always override those in a <b>--build-arg-file</b>.</p>

<p><b>--build-context</b> <i>name=value</i></p>

<p>Specify an additional build context using its short name and its location. Additional build contexts can be referenced in the same manner as we access different stages in <b>COPY</b> instruction.</p>

<p>Valid values could be: * Local directory – e.g. --build-context project2=../path/to/project2/src * HTTP URL to a tarball – e.g. --build-context src=https://example.org/releases/src.tar * Container image – specified with a container-image:// prefix, e.g. --build-context alpine=container-image://alpine:3.15, (also accepts docker://, docker-image://)</p>

<p>On the Containerfile side, you can reference the build context on all commands that accept the “from” parameter. Here’s how that might look:</p>

<pre>FROM [name]
COPY --from=[name] ...
RUN --mount=from=[name] …
</pre>

<p>The value of <b>[name]</b> is matched with the following priority order:</p>
<ul> <li>Named build context defined with --build-context [name]=..</li> <li>Stage defined with AS [name] inside Containerfile</li> <li>Image [name], either local or in a remote registry  </li>
</ul>
<p><b>--cache-from</b></p>

<p>Repository to utilize as a potential list of cache sources. When specified, Buildah will try to look for cache images in the specified repositories and will attempt to pull cache images instead of actually executing the build steps locally. Buildah will only attempt to pull previously cached images if they are considered as valid cache hits.</p>

<p>Use the <b>--cache-to</b> option to populate a remote repository or repositories with cache content.</p>

<p>Example</p>

<pre># populate a cache and also consult it
buildah build -t test --layers --cache-to registry/myrepo/cache --cache-from registry/myrepo/cache .
</pre>

<p>Note: <b>--cache-from</b> option is ignored unless <b>--layers</b> is specified.</p>

<p>Note: Buildah's <b>--cache-from</b> option is designed differently than Docker and BuildKit's <b>--cache-from</b> option. Buildah's distributed cache mechanism pulls intermediate images from the remote registry itself, unlike Docker and BuildKit where the intermediate image is stored in the image itself. Buildah's approach is similar to kaniko, which does not inflate the size of the original image with intermediate images. Also, intermediate images can truly be kept distributed across one or more remote registries using Buildah's caching mechanism.</p>

<p><b>--cache-to</b></p>

<p>Set this flag to specify list of remote repositories that will be used to store cache images. Buildah will attempt to push newly built cache image to the remote repositories.</p>

<p>Note: Use the <b>--cache-from</b> option in order to use cache content in a remote repository.</p>

<p>Example</p>

<pre># populate a cache and also consult it
buildah build -t test --layers --cache-to registry/myrepo/cache --cache-from registry/myrepo/cache .
</pre>

<p>Note: <b>--cache-to</b> option is ignored unless <b>--layers</b> is specified.</p>

<p>Note: Buildah's <b>--cache-to</b> option is designed differently than Docker and BuildKit's <b>--cache-to</b> option. Buildah's distributed cache mechanism push intermediate images to the remote registry itself, unlike Docker and BuildKit where the intermediate image is stored in the image itself. Buildah's approach is similar to kaniko, which does not inflate the size of the original image with intermediate images. Also, intermediate images can truly be kept distributed across one or more remote registries using Buildah's caching mechanism.</p>

<p><b>--cache-ttl</b> <i>duration</i></p>

<p>Limit the use of cached images to only consider images with created timestamps less than <i>duration</i> ago. For example if <b>--cache-ttl=1h</b> is specified, Buildah will only consider intermediate cache images which are created under the duration of one hour, and intermediate cache images outside this duration will be ignored.</p>

<p>Note: Setting <b>--cache-ttl=0</b> manually is equivalent to using <b>--no-cache</b> in the implementation since this would effectively mean that user is not willing to use cache at all.</p>

<p><b>--cap-add</b>=<i>CAP_xxx</i></p>

<p>When executing RUN instructions, run the command specified in the instruction with the specified capability added to its capability set. Certain capabilities are granted by default; this option can be used to add more.</p>

<p><b>--cap-drop</b>=<i>CAP_xxx</i></p>

<p>When executing RUN instructions, run the command specified in the instruction with the specified capability removed from its capability set. The CAP_CHOWN, CAP_DAC_OVERRIDE, CAP_FOWNER, CAP_FSETID, CAP_KILL, CAP_NET_BIND_SERVICE, CAP_SETFCAP, CAP_SETGID, CAP_SETPCAP, and CAP_SETUID capabilities are granted by default; this option can be used to remove them. The list of default capabilities is managed in <a href="/docs/linux/man/5-containers-conf/">containers.conf</a>(5).</p>

<p>If a capability is specified to both the <b>--cap-add</b> and <b>--cap-drop</b> options, it will be dropped, regardless of the order in which the options were given.</p>

<p><b>--cert-dir</b> <i>path</i></p>

<p>Use certificates at <i>path</i> (*.crt, *.cert, *.key) to connect to the registry and retrieve contents from HTTPS locations for ADD instructions. The default certificates directory is <i>/etc/containers/certs.d</i>.</p>

<p><b>--cgroup-parent</b>=&quot;&quot;</p>

<p>Path to cgroups under which the cgroup for RUN instructions will be created. If the path is not absolute, the path is considered to be relative to the cgroups path of the init process. Cgroups will be created if they do not already exist.</p>

<p><b>--cgroupns</b> <i>how</i></p>

<p>Sets the configuration for cgroup namespaces when handling <b>RUN</b> instructions. The configured value can be &quot;&quot; (the empty string) or &quot;private&quot; to indicate that a new cgroup namespace should be created, or it can be &quot;host&quot; to indicate that the cgroup namespace in which <b>buildah</b> itself is being run should be reused.</p>

<p><b>--compat-volumes</b></p>

<p>Handle directories marked using the VOLUME instruction (both in this build, and those inherited from base images) such that their contents can only be modified by ADD and COPY instructions. Any changes made in those locations by RUN instructions will be reverted. Before the introduction of this option, this behavior was the default, but it is now disabled by default.</p>

<p><b>--compress</b></p>

<p>This option is added to be aligned with other containers CLIs. Buildah doesn't send a copy of the context directory to a daemon or a remote server. Thus, compressing the data before sending it is irrelevant to Buildah.</p>

<p><b>--cpp-flag</b>=&quot;&quot;</p>

<p>Set additional flags to pass to the C Preprocessor <a href="/docs/linux/man/1-cpp/">cpp</a>(1). Containerfiles ending with a &quot;.in&quot; suffix will be preprocessed via <a href="/docs/linux/man/1-cpp/">cpp</a>(1). This option can be used to pass additional flags to cpp. Note: You can also set default CPPFLAGS by setting the BUILDAH_CPPFLAGS environment variable (e.g., <b>export BUILDAH_CPPFLAGS=&quot;-DDEBUG&quot;</b>).</p>

<p><b>--cpu-period</b>=<i>0</i></p>

<p>Set the CPU period for the Completely Fair Scheduler (CFS), which is a duration in microseconds. Once the container's CPU quota is used up, it will not be scheduled to run until the current period ends. Defaults to 100000 microseconds.</p>

<p>On some systems, changing the CPU limits may not be allowed for non-root users. For more details, see https://github.com/containers/podman/blob/main/troubleshooting.md#26-running-containers-with-cpu-limits-fails-with-a-permissions-error</p>

<p><b>--cpu-quota</b>=<i>0</i></p>

<p>Limit the CPU CFS (Completely Fair Scheduler) quota</p>

<p>Limit the container's CPU usage. By default, containers run with the full CPU resource. This flag tells the kernel to restrict the container's CPU usage to the quota you specify.</p>

<p>On some systems, changing the CPU limits may not be allowed for non-root users. For more details, see https://github.com/containers/podman/blob/main/troubleshooting.md#26-running-containers-with-cpu-limits-fails-with-a-permissions-error</p>

<p><b>--cpu-shares</b>, <b>-c</b>=<i>0</i></p>

<p>CPU shares (relative weight)</p>

<p>By default, all containers get the same proportion of CPU cycles. This proportion can be modified by changing the container's CPU share weighting relative to the weighting of all other running containers.</p>

<p>To modify the proportion from the default of 1024, use the <b>--cpu-shares</b> flag to set the weighting to 2 or higher.</p>

<p>The proportion will only apply when CPU-intensive processes are running. When tasks in one container are idle, other containers can use the left-over CPU time. The actual amount of CPU time will vary depending on the number of containers running on the system.</p>

<p>For example, consider three containers, one has a cpu-share of 1024 and two others have a cpu-share setting of 512. When processes in all three containers attempt to use 100% of CPU, the first container would receive 50% of the total CPU time. If you add a fourth container with a cpu-share of 1024, the first container only gets 33% of the CPU. The remaining containers receive 16.5%, 16.5% and 33% of the CPU.</p>

<p>On a multi-core system, the shares of CPU time are distributed over all CPU cores. Even if a container is limited to less than 100% of CPU time, it can use 100% of each individual CPU core.</p>

<p>For example, consider a system with more than three cores. If you start one container <b>{C0}</b> with <b>-c=512</b> running one process, and another container <b>{C1}</b> with <b>-c=1024</b> running two processes, this can result in the following division of CPU shares:</p>

<pre>PID    container	CPU	CPU share
100    {C0}		0	100% of CPU0
101    {C1}		1	100% of CPU1
102    {C1}		2	100% of CPU2
</pre>

<p><b>--cpuset-cpus</b>=&quot;&quot;</p>

<p>CPUs in which to allow execution (0-3, 0,1)</p>

<p><b>--cpuset-mems</b>=&quot;&quot;</p>

<p>Memory nodes (MEMs) in which to allow execution (0-3, 0,1). Only effective on NUMA systems.</p>

<p>If you have four memory nodes on your system (0-3), use <b>--cpuset-mems=0,1</b> then processes in your container will only use memory from the first two memory nodes.</p>

<p><b>--created-annotation</b></p>

<p>Add an image <i>annotation</i> (see also <b>--annotation</b>) to the image metadata setting &quot;org.opencontainers.image.created&quot; to the current time, or to the datestamp specified to the <b>--source-date-epoch</b> or <b>--timestamp</b> flag, if either was used. If <i>false</i>, no such annotation will be present in the written image.</p>

<p>Note: this information is not present in Docker image formats, so it is discarded when writing images in Docker formats.</p>

<p><b>--creds</b> <i>creds</i></p>

<p>The [username[:password]] to use to authenticate with the registry if required. If one or both values are not supplied, a command line prompt will appear and the value can be entered. The password is entered without echo.</p>

<p><b>--cw</b> <i>options</i></p>

<p>Produce an image suitable for use as a confidential workload running in a trusted execution environment (TEE) using krun (i.e., <i>crun</i> built with the libkrun feature enabled and invoked as <i>krun</i>). Instead of the conventional contents, the root filesystem of the image will contain an encrypted disk image and configuration information for krun.</p>

<p>The value for <i>options</i> is a comma-separated list of key=value pairs, supplying configuration information which is needed for producing the additional data which will be included in the container image.</p>

<p>Recognized <i>keys</i> are:</p>

<p><i>attestation_url</i>: The location of a key broker / attestation server. If a value is specified, the new image's workload ID, along with the passphrase used to encrypt the disk image, will be registered with the server, and the server's location will be stored in the container image. At run-time, krun is expected to contact the server to retrieve the passphrase using the workload ID, which is also stored in the container image. If no value is specified, a <i>passphrase</i> value <i>must</i> be specified.</p>

<p><i>cpus</i>: The number of virtual CPUs which the image expects to be run with at run-time. If not specified, a default value will be supplied.</p>

<p><i>firmware_library</i>: The location of the libkrunfw-sev shared library. If not specified, <b>buildah</b> checks for its presence in a number of hard-coded locations.</p>

<p><i>memory</i>: The amount of memory which the image expects to be run with at run-time, as a number of megabytes. If not specified, a default value will be supplied.</p>

<p><i>passphrase</i>: The passphrase to use to encrypt the disk image which will be included in the container image. If no value is specified, but an <i>attestation_url</i> value is specified, a randomly-generated passphrase will be used. The authors recommend setting an <i>attestation_url</i> but not a <i>passphrase</i>.</p>

<p><i>slop</i>: Extra space to allocate for the disk image compared to the size of the container image's contents, expressed either as a percentage (..%) or a size value (bytes, or larger units if suffixes like KB or MB are present), or a sum of two or more such specifications. If not specified, <b>buildah</b> guesses that 25% more space than the contents will be enough, but this option is provided in case its guess is wrong.</p>

<p><i>type</i>: The type of trusted execution environment (TEE) which the image should be marked for use with. Accepted values are &quot;SEV&quot; (AMD Secure Encrypted Virtualization - Encrypted State) and &quot;SNP&quot; (AMD Secure Encrypted Virtualization - Secure Nested Paging). If not specified, defaults to &quot;SNP&quot;.</p>

<p><i>workload_id</i>: A workload identifier which will be recorded in the container image, to be used at run-time for retrieving the passphrase which was used to encrypt the disk image. If not specified, a semi-random value will be derived from the base image's image ID.</p>

<p><b>--decryption-key</b> <i>key[:passphrase]</i></p>

<p>The [key[:passphrase]] to be used for decryption of images. Key can point to keys and/or certificates. Decryption will be tried with all keys. If the key is protected by a passphrase, it is required to be passed in the argument and omitted otherwise.</p>

<p><b>--device</b>=<i>device</i></p>

<p>Add a host device, or devices under a directory, to the environment of any <b>RUN</b> instructions run during the build. The optional <i>permissions</i> parameter can be used to specify device permissions, using any one or more of <b>r</b> for read, <b>w</b> for write, and <b>m</b> for <b><a href="/docs/linux/man/2-mknod/">mknod</a></b>(2).</p>

<p>Example: <b>--device=/dev/sdc:/dev/xvdc:rwm</b>.</p>

<p>Note: if <i>host-device</i> is a symbolic link then it will be resolved first. The container will only store the major and minor numbers of the host device.</p>

<p>The device to share can also be specified using a Container Device Interface (CDI) specification (https://github.com/cncf-tags/container-device-interface).</p>

<p>Note: if the user only has access rights via a group, accessing the device from inside a rootless container will fail. The <b><a href="/docs/linux/man/1-crun/">crun</a></b>(1) runtime offers a workaround for this by adding the option <b>--annotation run.oci.keep_original_groups=1</b>.</p>

<p><b>--disable-compression</b>, <b>-D</b></p>

<p>Don't compress filesystem layers when building the image unless it is required by the location where the image is being written. This is the default setting, because image layers are compressed automatically when they are pushed to registries, and images being written to local storage would only need to be decompressed again to be stored. Compression can be forced in all cases by specifying <b>--disable-compression=false</b>.</p>

<p><b>--disable-content-trust</b></p>

<p>This is a Docker specific option to disable image verification to a Container registry and is not supported by Buildah. This flag is a NOOP and provided solely for scripting compatibility.</p>

<p><b>--dns</b>=[]</p>

<p>Set custom DNS servers. Invalid if using <b>--dns</b> with <b>--network=none</b>.</p>

<p>This option can be used to override the DNS configuration passed to the container. Typically this is necessary when the host DNS configuration is invalid for the container (e.g., 127.0.0.1). When this is the case the <b>--dns</b> flag is necessary for every run.</p>

<p>The special value <b>none</b> can be specified to disable creation of /etc/resolv.conf in the container by Buildah. The /etc/resolv.conf file in the image will be used without changes.</p>

<p><b>--dns-option</b>=[]</p>

<p>Set custom DNS options. Invalid if using <b>--dns-option</b> with <b>--network=none</b>.</p>

<p><b>--dns-search</b>=[]</p>

<p>Set custom DNS search domains. Invalid if using <b>--dns-search</b> with <b>--network=none</b>.</p>

<p><b>--env</b> <i>env[=value]</i></p>

<p>Add a value (e.g. env=<i>value</i>) to the built image. Can be used multiple times. If neither <b>=</b> nor a <b>*value*</b> are specified, but <i>env</i> is set in the current environment, the value from the current environment will be added to the image. The value of <i>env</i> can be overridden by ENV instructions in the Containerfile. To remove an environment variable from the built image, use the <b>--unsetenv</b> option.</p>

<p><b>--file</b>, <b>-f</b> <i>Containerfile</i></p>

<p>Specifies a Containerfile which contains instructions for building the image, either a local file or an <b>http</b> or <b>https</b> URL. If more than one Containerfile is specified, <i>FROM</i> instructions will only be accepted from the last specified file.</p>

<p>If a local file is specified as the Containerfile and it does not exist, the context directory will be prepended to the local file value.</p>

<p>If you specify <b>-f -</b>, the Containerfile contents will be read from stdin.</p>

<p><b>--force-rm</b> <i>bool-value</i></p>

<p>Always remove intermediate containers after a build, even if the build fails (default false).</p>

<p><b>--format</b></p>

<p>Control the format for the built image's manifest and configuration data. Recognized formats include <i>oci</i> (OCI image-spec v1.0, the default) and <i>docker</i> (version 2, using schema format 2 for the manifest).</p>

<p>Note: You can also override the default format by setting the BUILDAH_FORMAT environment variable. <b>export BUILDAH_FORMAT=docker</b></p>

<p><b>--from</b></p>

<p>Overrides the first <b>FROM</b> instruction within the Containerfile. If there are multiple FROM instructions in a Containerfile, only the first is changed.</p>

<p><b>--group-add</b>=<i>group</i> | <i>keep-groups</i></p>

<p>Assign additional groups to the primary user running within the container process.</p>
<dl> 
<dt>•</dt> 
<dd><b>keep-groups</b> is a special flag that tells Buildah to keep the supplementary group access.  </dd>
</dl>
<p>Allows container to use the user's supplementary group access. If file systems or devices are only accessible by the rootless user's group, this flag tells the OCI runtime to pass the group access into the container. Currently only available with the <b>crun</b> OCI runtime. Note: <b>keep-groups</b> is exclusive, other groups cannot be specified with this flag.</p>

<p><b>--help</b>, <b>-h</b></p>

<p>Print usage statement</p>

<p><b>--hooks-dir</b> <i>path</i></p>

<p>Each <b>*.json</b> file in the path configures a hook for buildah build containers. For more details on the syntax of the JSON files and the semantics of hook injection, see oci-hooks(5). Buildah currently support both the 1.0.0 and 0.1.0 hook schemas, although the 0.1.0 schema is deprecated.</p>

<p>This option may be set multiple times; paths from later options have higher precedence (oci-hooks(5) discusses directory precedence).</p>

<p>For the annotation conditions, buildah uses any annotations set in the generated OCI configuration.</p>

<p>For the bind-mount conditions, only mounts explicitly requested by the caller via --volume are considered. Bind mounts that buildah inserts by default (e.g. /dev/shm) are not considered.</p>

<p>If --hooks-dir is unset for root callers, Buildah will currently default to /usr/share/containers/oci/hooks.d and /etc/containers/oci/hooks.d in order of increasing precedence. Using these defaults is deprecated, and callers should migrate to explicitly setting --hooks-dir.</p>

<p><b>--http-proxy</b>=true</p>

<p>By default proxy environment variables are passed into the container if set for the buildah process. This can be disabled by setting the <b>--http-proxy</b> option to <b>false</b>. The environment variables passed in include <b>http_proxy</b>, <b>https_proxy</b>, <b>ftp_proxy</b>, <b>no_proxy</b>, and also the upper case versions of those.</p>

<p><b>--identity-label</b> <i>bool-value</i></p>

<p>Adds a label <b>io.buildah.version</b> with its value set to the version of buildah which built the image (default true unless <b>--timestamp</b> or <b>--source-date-epoch</b> is used).</p>

<p><b>--ignorefile</b> <i>file</i></p>

<p>Path to an alternative .containerignore (.dockerignore) file.</p>

<p><b>--iidfile</b> <i>ImageIDfile</i></p>

<p>Write the built image's ID to the file. When <b>--platform</b> is specified more than once, attempting to use this option will trigger an error.</p>

<p><b>--inherit-annotations</b> <i>bool-value</i></p>

<p>Inherit the annotations from the base image or base stages. (default true). Use cases which set this flag to <i>false</i> may need to do the same for the <b>--created-annotation</b> flag.</p>

<p><b>--inherit-labels</b> <i>bool-value</i></p>

<p>Inherit the labels from the base image or base stages. (default true).</p>

<p><b>--ipc</b> <i>how</i></p>

<p>Sets the configuration for IPC namespaces when handling <b>RUN</b> instructions. The configured value can be &quot;&quot; (the empty string) or &quot;container&quot; to indicate that a new IPC namespace should be created, or it can be &quot;host&quot; to indicate that the IPC namespace in which <b>buildah</b> itself is being run should be reused, or it can be the path to an IPC namespace which is already in use by another process.</p>

<p><b>--isolation</b> <i>type</i></p>

<p>Controls what type of isolation is used for running processes as part of <b>RUN</b> instructions. Recognized types include <i>oci</i> (OCI-compatible runtime, the default), <i>rootless</i> (OCI-compatible runtime invoked using a modified configuration, with <i>--no-new-keyring</i> added to its <i>create</i> invocation, reusing the host's network and UTS namespaces, and creating private IPC, PID, mount, and user namespaces; the default for unprivileged users), and <i>chroot</i> (an internal wrapper that leans more toward <a href="/docs/linux/man/1-chroot/">chroot</a>(1) than container technology, reusing the host's control group, network, IPC, and PID namespaces, and creating private mount and UTS namespaces, and creating user namespaces only when they're required for ID mapping).</p>

<p>Note: You can also override the default isolation type by setting the BUILDAH_ISOLATION environment variable. <b>export BUILDAH_ISOLATION=oci</b></p>

<p><b>--jobs</b> <i>N</i></p>

<p>Run up to N concurrent stages in parallel. If the number of jobs is greater than 1, stdin will be read from /dev/null. If 0 is specified, then there is no limit on the number of jobs that run in parallel.</p>

<p><b>--label</b> <i>label[=value]</i></p>

<p>Add an image <i>label</i> (e.g. label=<i>value</i>) to the image metadata. Can be used multiple times. If <i>label</i> is named, but neither <b>=</b> nor a <b>value</b> is provided, then the <i>label</i> is set to an empty value.</p>

<p>Users can set a special LABEL <b>io.containers.capabilities=CAP1,CAP2,CAP3</b> in a Containerfile that specifies the list of Linux capabilities required for the container to run properly. This label specified in a container image tells container engines, like Podman, which recognize this label to run the container with just these capabilities. The container engine launches the container with just the specified capabilities, as long as this list of capabilities is a subset of the default list.</p>

<p>If the specified capabilities are not in the default set, container engines should print an error message and will run the container with the default capabilities.</p>

<p><b>--layer-label</b> <i>label[=value]</i></p>

<p>Add an intermediate image <i>label</i> (e.g. label=<i>value</i>) to the metadata in intermediate images, i.e., any images built for non-final stages and for non-final instructions in stages when <b>--layers</b> is <b>true</b>. It can be used multiple times. If <i>label</i> is named, but neither <b>=</b> nor a <b>value</b> is provided, then the <i>label</i> is set to an empty value.</p>

<p><b>--layers</b> <i>bool-value</i></p>

<p>Cache intermediate images during the build process (Default is <b>false</b>).</p>

<p>Note: You can also override the default value of layers by setting the BUILDAH_LAYERS environment variable. <b>export BUILDAH_LAYERS=true</b></p>

<p><b>--logfile</b> <i>filename</i></p>

<p>Log output which would be sent to standard output and standard error to the specified file instead of to standard output and standard error.</p>

<p><b>--logsplit</b> <i>bool-value</i></p>

<p>If --logfile and --platform is specified following flag allows end-users to split log file for each platform into different files with naming convention as <b>${logfile}_${platform-os}_${platform-arch}</b>.</p>

<p><b>--manifest</b> <i>listName</i></p>

<p>Name of the manifest list to which the built image will be added. Creates the manifest list if it does not exist. This option is useful for building multi architecture images. If <i>listName</i> does not include a registry name component, the registry name <i>localhost</i> will be prepended to the list name.</p>

<p><b>--memory</b>, <b>-m</b>=&quot;&quot;</p>

<p>Memory limit (format: [], where unit = b, k, m or g)</p>

<p>Allows you to constrain the memory available to a container. If the host supports swap memory, then the <b>-m</b> memory setting can be larger than physical RAM. If a limit of 0 is specified (not using <b>-m</b>), the container's memory is not limited. The actual limit may be rounded up to a multiple of the operating system's page size (the value would be very large, that's millions of trillions).</p>

<p><b>--memory-swap</b>=&quot;LIMIT&quot;</p>

<p>A limit value equal to memory plus swap. Must be used with the <b>-m</b> (<b>--memory</b>) flag. The swap <b>LIMIT</b> should always be larger than <b>-m</b> (<b>--memory</b>) value. By default, the swap <b>LIMIT</b> will be set to double the value of --memory.</p>

<p>The format of <b>LIMIT</b> is <b>&lt;number&gt;[&lt;unit&gt;]</b>. Unit can be <b>b</b> (bytes), <b>k</b> (kilobytes), <b>m</b> (megabytes), or <b>g</b> (gigabytes). If you don't specify a unit, <b>b</b> is used. Set LIMIT to <b>-1</b> to enable unlimited swap.</p>

<p><b>--network</b>, <b>--net</b>=<i>mode</i></p>

<p>Sets the configuration for network namespaces when handling <b>RUN</b> instructions.</p>

<p>Valid <i>mode</i> values are:</p>
<ul> <li><b>none</b>: no networking. Invalid if using <b>--dns</b>, <b>--dns-opt</b>, or <b>--dns-search</b>;</li> <li><b>host</b>: use the host network stack. Note: the host mode gives the container full access to local system services such as D-bus and is therefore considered insecure;</li> <li><b>ns:</b><i>path</i>: path to a network namespace to join;</li> <li><b>private</b>: create a new namespace for the container (default)</li> <li><b>&lt;network name|ID&gt;</b>: Join the network with the given name or ID, e.g. use <b>--network mynet</b> to join the network with the name mynet. Only supported for rootful users.</li> <li><b>slirp4netns[:OPTIONS,...]</b>: use <b>slirp4netns</b>(1) to create a user network stack. This is the default for rootless containers. It is possible to specify these additional options, they can also be set with <b>network_cmd_options</b> in containers.conf:</li>
</ul> <ul> <li><b>allow_host_loopback=true|false</b>: Allow slirp4netns to reach the host loopback IP (default is 10.0.2.2 or the second IP from slirp4netns cidr subnet when changed, see the cidr option below). The default is false.</li> <li><b>mtu=MTU</b>: Specify the MTU to use for this network. (Default is <b>65520</b>).</li> <li><b>cidr=CIDR</b>: Specify ip range to use for this network. (Default is <b>10.0.2.0/24</b>).</li> <li><b>enable_ipv6=true|false</b>: Enable IPv6. Default is true. (Required for <b>outbound_addr6</b>).</li> <li><b>outbound_addr=INTERFACE</b>: Specify the outbound interface slirp binds to (ipv4 traffic only).</li> <li><b>outbound_addr=IPv4</b>: Specify the outbound ipv4 address slirp binds to.</li> <li><b>outbound_addr6=INTERFACE</b>: Specify the outbound interface slirp binds to (ipv6 traffic only).</li> <li><b>outbound_addr6=IPv6</b>: Specify the outbound ipv6 address slirp binds to.</li>
</ul> <dl> 
<dt>•</dt> 
<dd><b>pasta[:OPTIONS,...]</b>: use <b>pasta</b>(1) to create a user-mode networking stack. <br/> This is only supported in rootless mode. <br/> By default, IPv4 and IPv6 addresses and routes, as well as the pod interface name, are copied from the host. If port forwarding isn't configured, ports are forwarded dynamically as services are bound on either side (init namespace or container namespace). Port forwarding preserves the original source IP address. Options described in pasta(1) can be specified as comma-separated arguments. <br/> In terms of pasta(1) options, <b>--config-net</b> is given by default, in order to configure networking when the container is started, and <b>--no-map-gw</b> is also assumed by default, to avoid direct access from container to host using the gateway address. The latter can be overridden by passing <b>--map-gw</b> in the pasta-specific options (despite not being an actual pasta(1) option). <br/> Also, <b>-t none</b> and <b>-u none</b> are passed to disable automatic port forwarding based on bound ports. Similarly, <b>-T none</b> and <b>-U none</b> are given to disable the same functionality from container to host. <br/> Some examples:</dd>
</dl> <ul> <li><b>pasta:--map-gw</b>: Allow the container to directly reach the host using the gateway address.</li> <li><b>pasta:--mtu,1500</b>: Specify a 1500 bytes MTU for the <i>tap</i> interface in the container.</li> <li><b>pasta:--ipv4-only,-a,10.0.2.0,-n,24,-g,10.0.2.2,--dns-forward,10.0.2.3,-m,1500,--no-ndp,--no-dhcpv6,--no-dhcp</b>, equivalent to default slirp4netns(1) options: disable IPv6, assign <b>10.0.2.0/24</b> to the <b>tap0</b> interface in the container, with gateway <b>10.0.2.3</b>, enable DNS forwarder reachable at <b>10.0.2.3</b>, set MTU to 1500 bytes, disable NDP, DHCPv6 and DHCP support.</li> <li><b>pasta:-I,tap0,--ipv4-only,-a,10.0.2.0,-n,24,-g,10.0.2.2,--dns-forward,10.0.2.3,--no-ndp,--no-dhcpv6,--no-dhcp</b>, equivalent to default slirp4netns(1) options with Podman overrides: same as above, but leave the MTU to 65520 bytes</li> <li><b>pasta:-t,auto,-u,auto,-T,auto,-U,auto</b>: enable automatic port forwarding based on observed bound ports from both host and container sides</li> <li><b>pasta:-T,5201</b>: enable forwarding of TCP port 5201 from container to host, using the loopback interface instead of the tap interface for improved performance</li>
</ul> 
<p><b>--no-cache</b></p>

<p>Do not use existing cached images for the container build. Build from the start with a new set of cached layers.</p>

<p><b>--no-hostname</b></p>

<p>Do not create the <i>/etc/hostname</i> file in the container for RUN instructions.</p>

<p>By default, Buildah manages the <i>/etc/hostname</i> file, adding the container's own hostname. When the <b>--no-hostname</b> option is set, the image's <i>/etc/hostname</i> will be preserved unmodified if it exists.</p>

<p><b>--no-hosts</b></p>

<p>Do not create the <i>/etc/hosts</i> file in the container for RUN instructions.</p>

<p>By default, Buildah manages <i>/etc/hosts</i>, adding the container's own IP address. <b>--no-hosts</b> disables this, and the image's <i>/etc/hosts</i> will be preserved unmodified. Conflicts with the --add-host option.</p>

<p><b>--omit-history</b> <i>bool-value</i></p>

<p>Omit build history information in the built image. (default false).</p>

<p>This option is useful for the cases where end users explicitly want to set <b>--omit-history</b> to omit the optional <b>History</b> from built images or when working with images built using build tools that do not include <b>History</b> information in their images.</p>

<p><b>--os</b>=&quot;OS&quot;</p>

<p>Set the OS of the image to be built, and that of the base image to be pulled, if the build uses one, instead of using the current operating system of the host.</p>

<p><b>--os-feature</b> <i>feature</i></p>

<p>Set the name of a required operating system <i>feature</i> for the image which will be built. By default, if the image is not based on <i>scratch</i>, the base image's required OS feature list is kept, if the base image specified any. This option is typically only meaningful when the image's OS is Windows.</p>

<p>If <i>feature</i> has a trailing <b>-</b>, then the <i>feature</i> is removed from the set of required features which will be listed in the image.</p>

<p><b>--os-version</b> <i>version</i></p>

<p>Set the exact required operating system <i>version</i> for the image which will be built. By default, if the image is not based on <i>scratch</i>, the base image's required OS version is kept, if the base image specified one. This option is typically only meaningful when the image's OS is Windows, and is typically set in Windows base images, so using this option is usually unnecessary.</p>

<p><b>--output</b>, <b>-o</b>=&quot;&quot;</p>

<p>Additional output (format: type=local,dest=path)</p>

<p>The --output (or -o) option supplements the default behavior of building a container image by allowing users to export the image's contents as files on the local filesystem, which can be useful for generating local binaries, code generation, etc.</p>

<p>The value for --output is a comma-separated sequence of key=value pairs, defining the output type and options.</p>

<p>Supported <i>keys</i> are: <br/> <b>dest</b>: Destination for exported output. Can be set to <b>-</b> to indicate standard output, or to an absolute or relative path. <br/> <b>type</b>: Defines the type of output to be written. Must be one of the values listed below.</p>

<p>Valid <i>type</i> values are: <br/> <b>local</b>: write the resulting build files to a directory on the client-side. <br/> <b>tar</b>: write the resulting files as a single tarball (.tar).</p>

<p>Alternatively, instead of a comma-separated sequence, the value of <b>--output</b> can be just the destination (in the <b>**dest**</b> format) (e.g. <b>--output</b> <b>some-path</b>, <b>--output -</b>), and the <b>type</b> will be inferred to be <b>tar</b> if the output destination is <b>-</b>, and <b>local</b> otherwise.</p>

<p>Timestamps on the output contents will be set to exactly match the value specified using the <b>--timestamp</b> flag, or to exactly match the value specified for the <b>--source-date-epoch</b> flag, if either are specified.</p>

<p>Note that the <b>--tag</b> option can also be used to write the image to any location described by <b><a href="/docs/linux/man/5-containers-transports/">containers-transports</a>(5)</b>.</p>

<p><b>--pid</b> <i>how</i></p>

<p>Sets the configuration for PID namespaces when handling <b>RUN</b> instructions. The configured value can be &quot;&quot; (the empty string) or &quot;private&quot; to indicate that a new PID namespace should be created, or it can be &quot;host&quot; to indicate that the PID namespace in which <b>buildah</b> itself is being run should be reused, or it can be the path to a PID namespace which is already in use by another process.</p>

<p><b>--platform</b>=&quot;OS/ARCH[/VARIANT]&quot;</p>

<p>Set the OS/ARCH of the built image (and its base image, if your build uses one) to the provided value instead of using the current operating system and architecture of the host (for example <b>linux/arm</b>, <b>linux/arm64</b>, <b>linux/amd64</b>).</p>

<p>The <b>--platform</b> flag can be specified more than once, or given a comma-separated list of values as its argument. When more than one platform is specified, the <b>--manifest</b> option should be used instead of the <b>--tag</b> option.</p>

<p>OS/ARCH pairs are those used by the Go Programming Language. In several cases the ARCH value for a platform differs from one produced by other tools such as the <b>arch</b> command. Valid OS and architecture name combinations are listed as values for $GOOS and $GOARCH at https://golang.org/doc/install/source#environment, and can also be found by running <b>go tool dist list</b>.</p>

<p>The <b>buildah build</b> command allows building images for all Linux architectures, even non-native architectures. When building images for a different architecture, the <b>RUN</b> instructions require emulation software installed on the host provided by packages like <b>qemu-user-static</b>. Note: it is always preferred to build images on the native architecture if possible.</p>

<p><b>NOTE:</b> The <b>--platform</b> option may not be used in combination with the <b>--arch</b>, <b>--os</b>, or <b>--variant</b> options.</p>

<p><b>--pull</b></p>

<p>Pull image policy. If not specified, the default is <b>missing</b>. If an explicit <b>--pull</b> argument is provided without any value, use the <b>always</b> behavior.</p>
<ul> <li><b>always</b>: Pull base and SBOM scanner images from the registries listed in registries.conf. Raise an error if a base or SBOM scanner image is not found in the registries, even if an image with the same name is present locally.</li> <li><b>missing</b>: SBOM scanner images only if they could not be found in the local containers storage. Raise an error if no image could be found and the pull fails.</li> <li><b>never</b>: Do not pull base and SBOM scanner images from registries, use only the local versions. Raise an error if the image is not present locally.</li> <li><b>newer</b>: Pull base and SBOM scanner images from the registries listed in registries.conf if newer. Raise an error if a base or SBOM scanner image is not found in the registries when image with the same name is not present locally.  </li>
</ul>
<p><b>--quiet</b>, <b>-q</b></p>

<p>Suppress output messages which indicate which instruction is being processed, and of progress when pulling images from a registry, and when writing the output image.</p>

<p><b>--retry</b> <i>attempts</i></p>

<p>Number of times to retry in case of failure when performing push/pull of images to/from registry.</p>

<p>Defaults to <b>3</b>.</p>

<p><b>--retry-delay</b> <i>duration</i></p>

<p>Duration of delay between retry attempts in case of failure when performing push/pull of images to/from registry.</p>

<p>Defaults to <b>2s</b>.</p>

<p><b>--rewrite-timestamp</b></p>

<p>When generating new layers for the image, ensure that no newly added content bears a timestamp later than the value used by the <b>--source-date-epoch</b> flag, if one was provided, by replacing any timestamps which are later than that value, with that value.</p>

<p><b>--rm</b> <i>bool-value</i></p>

<p>Remove intermediate containers after a successful build (default true).</p>

<p><b>--runtime</b> <i>path</i></p>

<p>The <i>path</i> to an alternate OCI-compatible runtime, which will be used to run commands specified by the <b>RUN</b> instruction. Default is <b>runc</b>, or <b>crun</b> when machine is configured to use cgroups V2.</p>

<p>Note: You can also override the default runtime by setting the BUILDAH_RUNTIME environment variable. <b>export BUILDAH_RUNTIME=/usr/bin/crun</b></p>

<p><b>--runtime-flag</b> <i>flag</i></p>

<p>Adds global flags for the container runtime. To list the supported flags, please consult the manpages of the selected container runtime.</p>

<p>Note: Do not pass the leading <b>--</b> to the flag. To pass the runc flag <b>--log-format json</b> to buildah build, the option given would be <b>--runtime-flag log-format=json</b>.</p>

<p><b>--sbom</b> <i>preset</i></p>

<p>Generate SBOMs (Software Bills Of Materials) for the output image by scanning the working container and build contexts using the named combination of scanner image, scanner commands, and merge strategy. Must be specified with one or more of <b>--sbom-image-output</b>, <b>--sbom-image-purl-output</b>, <b>--sbom-output</b>, and <b>--sbom-purl-output</b>. Recognized presets, and the set of options which they equate to:</p>
<ul> <li>&quot;syft&quot;, &quot;syft-cyclonedx&quot;: <br/> --sbom-scanner-image=ghcr.io/anchore/syft <br/> --sbom-scanner-command=&quot;/syft scan -q dir:{ROOTFS} --output cyclonedx-json={OUTPUT}&quot; <br/> --sbom-scanner-command=&quot;/syft scan -q dir:{CONTEXT} --output cyclonedx-json={OUTPUT}&quot; <br/> --sbom-merge-strategy=merge-cyclonedx-by-component-name-and-version</li> <li>&quot;syft-spdx&quot;: <br/> --sbom-scanner-image=ghcr.io/anchore/syft <br/> --sbom-scanner-command=&quot;/syft scan -q dir:{ROOTFS} --output spdx-json={OUTPUT}&quot; <br/> --sbom-scanner-command=&quot;/syft scan -q dir:{CONTEXT} --output spdx-json={OUTPUT}&quot; <br/> --sbom-merge-strategy=merge-spdx-by-package-name-and-versioninfo</li> <li>&quot;trivy&quot;, &quot;trivy-cyclonedx&quot;: <br/> --sbom-scanner-image=ghcr.io/aquasecurity/trivy <br/> --sbom-scanner-command=&quot;trivy filesystem -q {ROOTFS} --format cyclonedx --output {OUTPUT}&quot; <br/> --sbom-scanner-command=&quot;trivy filesystem -q {CONTEXT} --format cyclonedx --output {OUTPUT}&quot; <br/> --sbom-merge-strategy=merge-cyclonedx-by-component-name-and-version</li> <li>&quot;trivy-spdx&quot;: <br/> --sbom-scanner-image=ghcr.io/aquasecurity/trivy <br/> --sbom-scanner-command=&quot;trivy filesystem -q {ROOTFS} --format spdx-json --output {OUTPUT}&quot; <br/> --sbom-scanner-command=&quot;trivy filesystem -q {CONTEXT} --format spdx-json --output {OUTPUT}&quot; <br/> --sbom-merge-strategy=merge-spdx-by-package-name-and-versioninfo  </li>
</ul>
<p><b>--sbom-image-output</b> <i>path</i></p>

<p>When generating SBOMs, store the generated SBOM in the specified path in the output image. There is no default.</p>

<p><b>--sbom-image-purl-output</b> <i>path</i></p>

<p>When generating SBOMs, scan them for PURL (package URL ⟨https://github.com/package-url/purl-spec/blob/master/PURL-SPECIFICATION.rst⟩) information, and save a list of found PURLs to the specified path in the output image. There is no default.</p>

<p><b>--sbom-merge-strategy</b> <i>method</i></p>

<p>If more than one <b>--sbom-scanner-command</b> value is being used, use the specified method to merge the output from later commands with output from earlier commands. Recognized values include:</p>
<ul> <li>cat <br/> Concatenate the files.</li> <li>merge-cyclonedx-by-component-name-and-version <br/> Merge the &quot;component&quot; fields of JSON documents, ignoring values from <br/> documents when the combination of their &quot;name&quot; and &quot;version&quot; values is <br/> already present. Documents are processed in the order in which they are <br/> generated, which is the order in which the commands that generate them <br/> were specified.</li> <li>merge-spdx-by-package-name-and-versioninfo <br/> Merge the &quot;package&quot; fields of JSON documents, ignoring values from <br/> documents when the combination of their &quot;name&quot; and &quot;versionInfo&quot; values is <br/> already present. Documents are processed in the order in which they are <br/> generated, which is the order in which the commands that generate them <br/> were specified.  </li>
</ul>
<p><b>--sbom-output</b> <i>file</i></p>

<p>When generating SBOMs, store the generated SBOM in the named file on the local filesystem. There is no default.</p>

<p><b>--sbom-purl-output</b> <i>file</i></p>

<p>When generating SBOMs, scan them for PURL (package URL ⟨https://github.com/package-url/purl-spec/blob/master/PURL-SPECIFICATION.rst⟩) information, and save a list of found PURLs to the named file in the local filesystem. There is no default.</p>

<p><b>--sbom-scanner-command</b> <i>image</i></p>

<p>Generate SBOMs by running the specified command from the scanner image. If multiple commands are specified, they are run in the order in which they are specified. These text substitutions are performed: <br/> - {ROOTFS} <br/> The root of the built image's filesystem, bind mounted. <br/> - {CONTEXT} <br/> The build context and additional build contexts, bind mounted. <br/> - {OUTPUT} <br/> The name of a temporary output file, to be read and merged with others or copied elsewhere.</p>

<p><b>--sbom-scanner-image</b> <i>image</i></p>

<p>Generate SBOMs using the specified scanner image.</p>

<p><b>--secret</b>=<b>id=id[,src=</b><i>envOrFile</i><b>][,env=ENV][,type=file|env]</b><i></i></p>

<p>Pass secret information to be used in the Containerfile for building images in a safe way that will not end up stored in the final image, or be seen in other stages. The value of the secret will be read from an environment variable or file named by the &quot;id&quot; option, or named by the &quot;src&quot; option if it is specified, or from an environment variable specified by the &quot;env&quot; option. The secret will be mounted in the container at <b>/run/secrets/&lt;id&gt;</b> by default.</p>

<p>To later use the secret, use the --mount flag in a <b>RUN</b> instruction within a <b>Containerfile</b>:</p>

<p><b>RUN --mount=type=secret,id=mysecret cat /run/secrets/mysecret</b></p>

<p>The location of the secret in the container can be overridden using the &quot;target&quot;, &quot;dst&quot;, or &quot;destination&quot; option of the <b>RUN --mount</b> flag.</p>

<p><b>RUN --mount=type=secret,id=mysecret,target=/run/secrets/myothersecret cat /run/secrets/myothersecret</b></p>

<p>Note: changing the contents of secret files will not trigger a rebuild of layers that use said secrets.</p>

<p><b>--security-opt</b>=[]</p>

<p>Security Options</p>

<p>&quot;apparmor=unconfined&quot; : Turn off apparmor confinement for the container <br/> &quot;apparmor=your-profile&quot; : Set the apparmor confinement profile for the container</p>

<p>&quot;label=user:USER&quot; : Set the label user for the container <br/> &quot;label=role:ROLE&quot; : Set the label role for the container <br/> &quot;label=type:TYPE&quot; : Set the label type for the container <br/> &quot;label=level:LEVEL&quot; : Set the label level for the container <br/> &quot;label=disable&quot; : Turn off label confinement for the container</p>

<p>&quot;mask=<i>/path/1:/path/2</i>&quot;: The paths to mask separated by a colon. A masked path cannot be accessed inside the container.</p>

<p>&quot;no-new-privileges&quot; : Disable container processes from gaining additional privileges</p>

<p>&quot;seccomp=unconfined&quot; : Turn off seccomp confinement for the container <br/> &quot;seccomp=profile.json : JSON configuration for a seccomp filter</p>

<p>&quot;unmask=<i>ALL</i> or <i>/path/1:/path/2</i>, or shell expanded paths (/proc/*): Paths to unmask separated by a colon. If set to <b>ALL</b>, it unmasks all the paths that are masked or made read-only by default. <br/> The default masked paths are <b>/proc/acpi, /proc/interrupts, /proc/kcore, /proc/keys, /proc/latency_stats, /proc/sched_debug, /proc/scsi, /proc/timer_list, /proc/timer_stats, /sys/devices/virtual/powercap, /sys/firmware</b>, and <b>/sys/fs/selinux</b>. The default paths that are read-only are <b>/proc/asound</b>, <b>/proc/bus</b>, <b>/proc/fs</b>, <b>/proc/irq</b>, <b>/proc/sys</b>, and <b>/proc/sysrq-trigger</b>.</p>

<p><b>--shm-size</b>=&quot;&quot;</p>

<p>Size of <b>/dev/shm</b>. The format is <b>&lt;number&gt;&lt;unit&gt;</b>. <b>number</b> must be greater than <b>0</b>. Unit is optional and can be <b>b</b> (bytes), <b>k</b> (kilobytes), <b>m</b>(megabytes), or <b>g</b> (gigabytes). If you omit the unit, the system uses bytes. If you omit the size entirely, the system uses <b>64m</b>.</p>

<p><b>--sign-by</b> <i>fingerprint</i></p>

<p>Sign the built image using the GPG key that matches the specified fingerprint.</p>

<p><b>--skip-unused-stages</b> <i>bool-value</i></p>

<p>Skip stages in multi-stage builds which don't affect the target stage. (Default is <b>true</b>).</p>

<p><b>--source-date-epoch</b> <i>seconds</i></p>

<p>Set the &quot;created&quot; timestamp for the built image to this number of seconds since the epoch (Unix time 0, i.e., 00:00:00 UTC on 1 January 1970) (default is to use the value set in the <b>SOURCE_DATE_EPOCH</b> environment variable, or the current time if it is not set).</p>

<p>The &quot;created&quot; timestamp is written into the image's configuration and manifest when the image is committed, so running the same build two different times will ordinarily produce images with different sha256 hashes, even if no other changes were made to the Containerfile and build context.</p>

<p>When this flag is set, a <b>SOURCE_DATE_EPOCH</b> build arg will provide its value for a stage in which it is declared.</p>

<p>When this flag is set, the image configuration's &quot;created&quot; timestamp is always set to the time specified, which should allow for identical images to be built at different times using the same set of inputs.</p>

<p>When this flag is set, output written as specified to the <b>--output</b> flag will bear exactly the specified timestamp.</p>

<p>Conflicts with the similar <b>--timestamp</b> flag, which also sets its specified time on the contents of new layers.</p>

<p><b>--squash</b></p>

<p>Squash all layers, including those from base image(s), into one single layer. (Default is false).</p>

<p>By default, Buildah preserves existing base-image layers and adds only one new layer on a build. The --layers option can be used to preserve intermediate build layers.</p>

<p><b>--ssh</b>=<b>default</b>|<i>id[=socket&gt;|[,]</i></p>

<p>SSH agent socket or keys to expose to the build. The socket path can be left empty to use the value of <b>default=$SSH_AUTH_SOCK</b></p>

<p>To later use the ssh agent, use the --mount flag in a <b>RUN</b> instruction within a <b>Containerfile</b>:</p>

<p><b>RUN --mount=type=secret,id=id mycmd</b></p>

<p><b>--stdin</b></p>

<p>Pass stdin into the RUN containers. Sometimes commands being RUN within a Containerfile want to request information from the user. For example apt asking for a confirmation for install. Use --stdin to be able to interact from the terminal during the build.</p>

<p><b>--tag</b>, <b>-t</b> <i>imageName</i></p>

<p>Specifies the name which will be assigned to the resulting image if the build process completes successfully. If <i>imageName</i> does not include a registry name component, the registry name <i>localhost</i> will be prepended to the image name.</p>

<p>The <b>--tag</b> option supports all transports from <b><a href="/docs/linux/man/5-containers-transports/">containers-transports</a>(5)</b>. If no transport is specified, the <b>containers-storage</b> (i.e., local storage) transport is used.</p>

<p><b>buildah build --tag=oci-archive:./foo.ociarchive .</b></p>

<p><b>buildah build -t quay.io/username/foo .</b></p>

<p><b>--target</b> <i>stageName</i></p>

<p>Set the target build stage to build. When building a Containerfile with multiple build stages, --target can be used to specify an intermediate build stage by name as the final stage for the resulting image. Commands after the target stage will be skipped.</p>

<p><b>--timestamp</b> <i>seconds</i></p>

<p>Set the &quot;created&quot; timestamp for the built image to this number of seconds since the epoch (Unix time 0, i.e., 00:00:00 UTC on 1 January 1970) (defaults to current time).</p>

<p>The &quot;created&quot; timestamp is written into the image's configuration and manifest when the image is committed, so running the same build two different times will ordinarily produce images with different sha256 hashes, even if no other changes were made to the Containerfile and build context.</p>

<p>When --timestamp is set, the &quot;created&quot; timestamp is always set to the time specified, which should allow for identical images to be built at different times using the same set of inputs.</p>

<p>When --timestamp is set, all content in layers created as part of the build, and output written as specified to the <b>--output</b> flag, will also bear this same timestamp.</p>

<p>Conflicts with the similar <b>--source-date-epoch</b> flag, which by default does not affect the timestamps of layer contents.</p>

<p><b>--tls-verify</b> <i>bool-value</i></p>

<p>Require HTTPS and verification of certificates when talking to container registries (defaults to true) and retrieving content from HTTPS locations for ADD instructions. TLS verification cannot be used when talking to an insecure registry.</p>

<p><b>--ulimit</b> <i>type</i>=<i>soft-limit</i>[:<i>hard-limit</i>]</p>

<p>Specifies resource limits to apply to processes launched when processing <b>RUN</b> instructions. This option can be specified multiple times. Recognized resource types include: <br/> &quot;core&quot;: maximum core dump size (ulimit -c) <br/> &quot;cpu&quot;: maximum CPU time (ulimit -t) <br/> &quot;data&quot;: maximum size of a process's data segment (ulimit -d) <br/> &quot;fsize&quot;: maximum size of new files (ulimit -f) <br/> &quot;locks&quot;: maximum number of file locks (ulimit -x) <br/> &quot;memlock&quot;: maximum amount of locked memory (ulimit -l) <br/> &quot;msgqueue&quot;: maximum amount of data in message queues (ulimit -q) <br/> &quot;nice&quot;: niceness adjustment (nice -n, ulimit -e) <br/> &quot;nofile&quot;: maximum number of open files (ulimit -n) <br/> &quot;nofile&quot;: maximum number of open files (1048576); when run by root <br/> &quot;nproc&quot;: maximum number of processes (ulimit -u) <br/> &quot;nproc&quot;: maximum number of processes (1048576); when run by root <br/> &quot;rss&quot;: maximum size of a process's (ulimit -m) <br/> &quot;rtprio&quot;: maximum real-time scheduling priority (ulimit -r) <br/> &quot;rttime&quot;: maximum amount of real-time execution between blocking syscalls <br/> &quot;sigpending&quot;: maximum number of pending signals (ulimit -i) <br/> &quot;stack&quot;: maximum stack size (ulimit -s)</p>

<p><b>--unsetannotation</b> <i>annotation</i></p>

<p>Unset the image annotation, causing the annotation not to be inherited from the base image.</p>

<p><b>--unsetenv</b> <i>env</i></p>

<p>Unset environment variables from the final image.</p>

<p><b>--unsetlabel</b> <i>label</i></p>

<p>Unset the image label, causing the label not to be inherited from the base image.</p>

<p><b>--userns</b> <i>how</i></p>

<p>Sets the configuration for user namespaces when handling <b>RUN</b> instructions. The configured value can be &quot;&quot; (the empty string) , &quot;private&quot; or &quot;auto&quot; to indicate that a new user namespace should be created, it can be &quot;host&quot; to indicate that the user namespace in which <b>buildah</b> itself is being run should be reused, or it can be the path to an user namespace which is already in use by another process.</p>

<p>auto: automatically create a unique user namespace.</p>

<p>The --userns=auto flag, requires that the user name containers and a range of subordinate user ids that the build container is allowed to use be specified in the /etc/subuid and /etc/subgid files.</p>

<p>Example: <b>containers:2147483647:2147483648</b>.</p>

<p>Buildah allocates unique ranges of UIDs and GIDs from the containers subordinate user ids. The size of the ranges is based on the number of UIDs required in the image. The number of UIDs and GIDs can be overridden with the size option.</p>

<p>Valid <b>auto</b> options:</p>
<ul> <li>gidmapping=CONTAINER_GID:HOST_GID:SIZE: to force a GID mapping to be present in the user namespace.</li> <li>size=SIZE: to specify an explicit size for the automatic user namespace. e.g. --userns=auto:size=8192. If size is not specified, auto will estimate a size for the user namespace.</li> <li>uidmapping=CONTAINER_UID:HOST_UID:SIZE: to force a UID mapping to be present in the user namespace.  </li>
</ul>
<p><b>--userns-gid-map</b> <i>mapping</i></p>

<p>Directly specifies a GID mapping which should be used to set ownership, at the filesystem level, on the working container's contents. Commands run when handling <b>RUN</b> instructions will default to being run in their own user namespaces, configured using the UID and GID maps.</p>

<p>Entries in this map take the form of one or more colon-separated triples of a starting in-container GID, a corresponding starting host-level GID, and the number of consecutive IDs which the map entry represents.</p>

<p>This option overrides the <i>remap-gids</i> setting in the <i>options</i> section of /etc/containers/storage.conf.</p>

<p>If this option is not specified, but a global --userns-gid-map setting is supplied, settings from the global option will be used.</p>

<p><b>--userns-gid-map-group</b> <i>group</i></p>

<p>Specifies that a GID mapping which should be used to set ownership, at the filesystem level, on the working container's contents, can be found in entries in the <b>/etc/subgid</b> file which correspond to the specified group. Commands run when handling <b>RUN</b> instructions will default to being run in their own user namespaces, configured using the UID and GID maps. If --userns-uid-map-user is specified, but --userns-gid-map-group is not specified, <b>buildah</b> will assume that the specified user name is also a suitable group name to use as the default setting for this option.</p>

<p>Users can specify the maps directly using <b>--userns-gid-map</b> described in the buildah(1) man page.</p>

<p><b>NOTE:</b> When this option is specified by a rootless user, the specified mappings are relative to the rootless usernamespace in the container, rather than being relative to the host as it would be when run rootful.</p>

<p><b>--userns-uid-map</b> <i>mapping</i></p>

<p>Directly specifies a UID mapping which should be used to set ownership, at the filesystem level, on the working container's contents. Commands run when handling <b>RUN</b> instructions will default to being run in their own user namespaces, configured using the UID and GID maps.</p>

<p>Entries in this map take the form of one or more colon-separated triples of a starting in-container UID, a corresponding starting host-level UID, and the number of consecutive IDs which the map entry represents.</p>

<p>This option overrides the <i>remap-uids</i> setting in the <i>options</i> section of /etc/containers/storage.conf.</p>

<p>If this option is not specified, but a global --userns-uid-map setting is supplied, settings from the global option will be used.</p>

<p><b>--userns-uid-map-user</b> <i>user</i></p>

<p>Specifies that a UID mapping which should be used to set ownership, at the filesystem level, on the working container's contents, can be found in entries in the <b>/etc/subuid</b> file which correspond to the specified user. Commands run when handling <b>RUN</b> instructions will default to being run in their own user namespaces, configured using the UID and GID maps. If --userns-gid-map-group is specified, but --userns-uid-map-user is not specified, <b>buildah</b> will assume that the specified group name is also a suitable user name to use as the default setting for this option.</p>

<p><b>NOTE:</b> When this option is specified by a rootless user, the specified mappings are relative to the rootless usernamespace in the container, rather than being relative to the host as it would be when run rootful.</p>

<p><b>--uts</b> <i>how</i></p>

<p>Sets the configuration for UTS namespaces when handling <b>RUN</b> instructions. The configured value can be &quot;&quot; (the empty string) or &quot;container&quot; to indicate that a new UTS namespace should be created, or it can be &quot;host&quot; to indicate that the UTS namespace in which <b>buildah</b> itself is being run should be reused, or it can be the path to a UTS namespace which is already in use by another process.</p>

<p><b>--variant</b>=&quot;&quot;</p>

<p>Set the architecture variant of the image to be pulled.</p>

<p><b>--volume</b>, <b>-v</b>[=<i>[HOST-DIR:CONTAINER-DIR[:OPTIONS]]</i>]</p>

<p>Mount a host directory into containers when executing <i>RUN</i> instructions during the build. The <b>OPTIONS</b> are a comma delimited list and can be:</p>
<ul> <li>[rw|ro]</li> <li>[U]</li> <li>[z|Z|O]</li> <li>[<b>[r]shared</b>|<b>[r]slave</b>|<b>[r]private</b>] [1] ⟨#Footnote1⟩  </li>
</ul>
<p>The <b>CONTAINER-DIR</b> must be an absolute path such as <b>/src/docs</b>. The <b>HOST-DIR</b> must be an absolute path as well. Buildah bind-mounts the <b>HOST-DIR</b> to the path you specify. For example, if you supply <b>/foo</b> as the host path, Buildah copies the contents of <b>/foo</b> to the container filesystem on the host and bind mounts that into the container.</p>

<p>You can specify multiple <b>-v</b> options to mount one or more mounts to a container.</p>

<p><b>Write Protected Volume Mounts</b></p>

<p>You can add the <b>:ro</b> or <b>:rw</b> suffix to a volume to mount it read-only or read-write mode, respectively. By default, the volumes are mounted read-write. See examples.</p>

<p><b>Chowning Volume Mounts</b></p>

<p>By default, Buildah does not change the owner and group of source volume directories mounted into containers. If a container is created in a new user namespace, the UID and GID in the container may correspond to another UID and GID on the host.</p>

<p>The <b>:U</b> suffix tells Buildah to use the correct host UID and GID based on the UID and GID within the container, to change the owner and group of the source volume.</p>

<p><b>Labeling Volume Mounts</b></p>

<p>Labeling systems like SELinux require that proper labels are placed on volume content mounted into a container. Without a label, the security system might prevent the processes running inside the container from using the content. By default, Buildah does not change the labels set by the OS.</p>

<p>To change a label in the container context, you can add either of two suffixes <b>:z</b> or <b>:Z</b> to the volume mount. These suffixes tell Buildah to relabel file objects on the shared volumes. The <b>z</b> option tells Buildah that two containers share the volume content. As a result, Buildah labels the content with a shared content label. Shared volume labels allow all containers to read/write content. The <b>Z</b> option tells Buildah to label the content with a private unshared label. Only the current container can use a private volume.</p>

<p><b>Overlay Volume Mounts</b></p>

<p>The <b>:O</b> flag tells Buildah to mount the directory from the host as a temporary storage using the Overlay file system. The <b>RUN</b> command containers are allowed to modify contents within the mountpoint and are stored in the container storage in a separate directory. In Overlay FS terms the source directory will be the lower, and the container storage directory will be the upper. Modifications to the mount point are destroyed when the <b>RUN</b> command finishes executing, similar to a tmpfs mount point.</p>

<p>Any subsequent execution of <b>RUN</b> commands sees the original source directory content, any changes from previous RUN commands no longer exist.</p>

<p>One use case of the <b>overlay</b> mount is sharing the package cache from the host into the container to allow speeding up builds.</p>

<p>Note:</p>
<ul> <li>The <b>O</b> flag is not allowed to be specified with the <b>Z</b> or <b>z</b> flags. Content mounted into the container is labeled with the private label. <br/> On SELinux systems, labels in the source directory must be readable by the container label. If not, SELinux container separation must be disabled for the container to work.</li> <li>Modification of the directory volume mounted into the container with an overlay mount can cause unexpected failures. It is recommended that you do not modify the directory until the container finishes running.  </li>
</ul>
<p>By default bind mounted volumes are <b>private</b>. That means any mounts done inside container will not be visible on the host and vice versa. This behavior can be changed by specifying a volume mount propagation property.</p>

<p>When the mount propagation policy is set to <b>shared</b>, any mounts completed inside the container on that volume will be visible to both the host and container. When the mount propagation policy is set to <b>slave</b>, one way mount propagation is enabled and any mounts completed on the host for that volume will be visible only inside of the container. To control the mount propagation property of the volume use the <b>:[r]shared</b>, <b>:[r]slave</b> or <b>:[r]private</b> propagation flag. The propagation property can be specified only for bind mounted volumes and not for internal volumes or named volumes. For mount propagation to work on the source mount point (the mount point where source dir is mounted on) it has to have the right propagation properties. For shared volumes, the source mount point has to be shared. And for slave volumes, the source mount has to be either shared or slave. [1] ⟨#Footnote1⟩</p>

<p>Use <b>df &lt;source-dir&gt;</b> to determine the source mount and then use <b>findmnt -o TARGET,PROPAGATION &lt;source-mount-dir&gt;</b> to determine propagation properties of source mount, if <b>findmnt</b> utility is not available, the source mount point can be determined by looking at the mount entry in <b>/proc/self/mountinfo</b>. Look at <b>optional fields</b> and see if any propagation properties are specified. <b>shared:X</b> means the mount is <b>shared</b>, <b>master:X</b> means the mount is <b>slave</b> and if nothing is there that means the mount is <b>private</b>. [1] ⟨#Footnote1⟩</p>

<p>To change propagation properties of a mount point use the <b>mount</b> command. For example, to bind mount the source directory <b>/foo</b> do <b>mount --bind /foo /foo</b> and <b>mount --make-private --make-shared /foo</b>. This will convert /foo into a <b>shared</b> mount point. The propagation properties of the source mount can be changed directly. For instance if <b>/</b> is the source mount for <b>/foo</b>, then use <b>mount --make-shared /</b> to convert <b>/</b> into a <b>shared</b> mount.</p>
 <h2>BUILD TIME VARIABLES</h2>
<p>The ENV instruction in a Containerfile can be used to define variable values. When the image is built, the values will persist in the container image. At times it is more convenient to change the values in the Containerfile via a command-line option rather than changing the values within the Containerfile itself.</p>

<p>The following variables can be used in conjunction with the <b>--build-arg</b> option to override the corresponding values set in the Containerfile using the <b>ENV</b> instruction.</p>
<ul> <li>HTTP_PROXY</li> <li>HTTPS_PROXY</li> <li>FTP_PROXY</li> <li>NO_PROXY  </li>
</ul>
<p>Please refer to the Using Build Time Variables ⟨#using-build-time-variables⟩ section of the Examples.</p>
 <h2>EXAMPLE</h2> <h3>Build an image using local Containerfiles</h3>
<p>buildah build .</p>

<p>buildah build -f Containerfile .</p>

<p>cat ~/Containerfile | buildah build -f - .</p>

<p>buildah build -f Containerfile.simple -f Containerfile.notsosimple .</p>

<p>buildah build --timestamp=$(date '+%s') -t imageName .</p>

<p>buildah build -t imageName .</p>

<p>buildah build --tls-verify=true -t imageName -f Containerfile.simple .</p>

<p>buildah build --tls-verify=false -t imageName .</p>

<p>buildah build --runtime-flag log-format=json .</p>

<p>buildah build -f Containerfile --runtime-flag debug .</p>

<p>buildah build --authfile /tmp/auths/myauths.json --cert-dir ~/auth --tls-verify=true --creds=username:password -t imageName -f Containerfile.simple .</p>

<p>buildah build --memory 40m --cpu-period 10000 --cpu-quota 50000 --ulimit nofile=1024:1028 -t imageName .</p>

<p>buildah build --security-opt label=level:s0:c100,c200 --cgroup-parent /path/to/cgroup/parent -t imageName .</p>

<p>buildah build --arch=arm --variant v7 -t imageName .</p>

<p>buildah build --volume /home/test:/myvol:ro,Z -t imageName .</p>

<p>buildah build -v /home/test:/myvol:z,U -t imageName .</p>

<p>buildah build -v /var/lib/dnf:/var/lib/dnf:O -t imageName .</p>

<p>buildah build --layers -t imageName .</p>

<p>buildah build --no-cache -t imageName .</p>

<p>buildah build -f Containerfile --layers --force-rm -t imageName .</p>

<p>buildah build --no-cache --rm=false -t imageName .</p>

<p>buildah build --dns-search=example.com --dns=223.5.5.5 --dns-option=use-vc .</p>

<p>buildah build -f Containerfile.in --cpp-flag=&quot;-DDEBUG&quot; -t imageName .</p>

<p>buildah build --network mynet .</p>

<p>buildah build --env LANG=en_US.UTF-8 -t imageName .</p>

<p>buildah build --env EDITOR -t imageName .</p>

<p>buildah build --unsetenv LANG -t imageName .</p>

<p>buildah build --os-version 10.0.19042.1645 -t imageName .</p>

<p>buildah build --os-feature win32k -t imageName .</p>

<p>buildah build --os-feature win32k- -t imageName .</p>

<p>buildah build --secret=id=mysecret .</p>

<p>buildah build --secret=id=mysecret,env=MYSECRET .</p>

<p>buildah build --secret=id=mysecret,src=MYSECRET,type=env .</p>

<p>buildah build --secret=id=mysecret,src=.mysecret,type=file .</p>

<p>buildah build --secret=id=mysecret,src=.mysecret .</p>
 <h3>Building an multi-architecture image using the --manifest option (requires emulation software)</h3>
<p>buildah build --arch arm --manifest myimage /tmp/mysrc</p>

<p>buildah build --arch amd64 --manifest myimage /tmp/mysrc</p>

<p>buildah build --arch s390x --manifest myimage /tmp/mysrc</p>

<p>buildah bud --platform linux/s390x,linux/ppc64le,linux/amd64 --manifest myimage /tmp/mysrc</p>

<p>buildah build --platform linux/arm64 --platform linux/amd64 --manifest myimage /tmp/mysrc</p>

<p>buildah bud --all-platforms --manifest myimage /tmp/mysrc</p>
 <h3>Building an image using (--output) custom build output</h3>
<p>buildah build -o out .</p>

<p>buildah build --output type=local,dest=out .</p>

<p>buildah build --output type=tar,dest=out.tar .</p>

<p>buildah build -o - . &gt; out.tar</p>
 <h3>Building an image using a URL</h3>
<p>This will clone the specified GitHub repository from the URL and use it as context. The Containerfile or Dockerfile at the root of the repository is used as the context of the build. This only works if the GitHub repository is a dedicated repository.</p>

<p>buildah build https://github.com/containers/PodmanHello.git</p>

<p>Note: Github does not support using <b>git://</b> for performing <b>clone</b> operation due to recent changes in their security guidance (https://github.blog/2021-09-01-improving-git-protocol-security-github/). Use an <b>https://</b> URL if the source repository is hosted on Github.</p>
 <h3>Building an image using a URL to a tarball'ed context</h3>
<p>Buildah will fetch the tarball archive, decompress it and use its contents as the build context. The Containerfile or Dockerfile at the root of the archive and the rest of the archive will get used as the context of the build. If you pass an -f PATH/Containerfile option as well, the system will look for that file inside the contents of the tarball.</p>

<p>buildah build -f dev/Containerfile https://10.10.10.1/buildah/context.tar.gz</p>

<p>Note: supported compression formats are 'xz', 'bzip2', 'gzip' and 'identity' (no compression).</p>
 <h3>Using Build Time Variables</h3> <h3>Replace the value set for the HTTP_PROXY environment variable within the Containerfile.</h3>
<p>buildah build --build-arg=HTTP_PROXY=&quot;http://127.0.0.1:8321&quot;</p>
 <h2>ENVIRONMENT</h2>
<p><b>BUILD_REGISTRY_SOURCES</b></p>

<p>BUILD_REGISTRY_SOURCES, if set, is treated as a JSON object which contains lists of registry names under the keys <b>insecureRegistries</b>, <b>blockedRegistries</b>, and <b>allowedRegistries</b>.</p>

<p>When pulling an image from a registry, if the name of the registry matches any of the items in the <b>blockedRegistries</b> list, the image pull attempt is denied. If there are registries in the <b>allowedRegistries</b> list, and the registry's name is not in the list, the pull attempt is denied.</p>

<p><b>TMPDIR</b> The TMPDIR environment variable allows the user to specify where temporary files are stored while pulling and pushing images. Defaults to '/var/tmp'.</p>
 <h2>Files</h2> <h3><b>.containerignore</b>/<b>.dockerignore</b></h3>
<p>If the .containerignore/.dockerignore file exists in the context directory, <b>buildah build</b> reads its contents. If both exist, then .containerignore is used. Use the <b>--ignorefile</b> flag to override the ignore file path location. Buildah uses the content to exclude files and directories from the context directory, when executing COPY and ADD directives in the Containerfile/Dockerfile</p>

<p>Users can specify a series of Unix shell globals in a .containerignore/.dockerignore file to identify files/directories to exclude.</p>

<p>Buildah supports a special wildcard string <b>**</b> which matches any number of directories (including zero). For example, <b>**/*.go</b> will exclude all files that end with .go that are found in all directories.</p>

<p>Example .containerignore file:</p>

<pre># exclude this content for image
*/*.c
**/output*
src
</pre>

<p><b>*/*.c</b> Excludes files and directories whose names end with .c in any top level subdirectory. For example, the source file include/rootless.c.</p>

<p><b>**/output*</b> Excludes files and directories starting with <b>output</b> from any directory.</p>

<p><b>src</b> Excludes files named src and the directory src as well as any content in it.</p>

<p>Lines starting with ! (exclamation mark) can be used to make exceptions to exclusions. The following is an example .containerignore/.dockerignore file that uses this mechanism:</p>

<pre>*.doc
!Help.doc
</pre>

<p>Exclude all doc files except Help.doc from the image.</p>

<p>This functionality is compatible with the handling of .containerignore files described here:</p>

<p>https://github.com/containers/common/blob/main/docs/containerignore.5.md</p>

<p><b>registries.conf</b> (<b>/etc/containers/registries.conf</b>)</p>

<p>registries.conf is the configuration file which specifies which container registries should be consulted when completing image names which do not include a registry or domain portion.</p>

<p><b>policy.json</b> (<b>/etc/containers/policy.json</b>)</p>

<p>Signature policy file. This defines the trust policy for container images. Controls which container registries can be used for image, and whether or not the tool should trust the images.</p>
 <h2>SEE ALSO</h2>
<p>buildah(1), <a href="/docs/linux/man/1-cpp/">cpp</a>(1), buildah-login(1), <a href="/docs/linux/man/1-docker-login/">docker-login</a>(1), <a href="/docs/linux/man/7-namespaces/">namespaces</a>(7), <a href="/docs/linux/man/7-pid_namespaces/">pid_namespaces</a>(7), <a href="/docs/linux/man/5-containers-policy-json/">containers-policy.json</a>(5), <a href="/docs/linux/man/5-containers-registries-conf/">containers-registries.conf</a>(5), <a href="/docs/linux/man/7-user_namespaces/">user_namespaces</a>(7), <a href="/docs/linux/man/1-crun/">crun</a>(1), <a href="/docs/linux/man/8-runc/">runc</a>(8), <a href="/docs/linux/man/5-containers-conf/">containers.conf</a>(5), oci-hooks(5), <a href="/docs/linux/man/5-containers-transports/">containers-transports</a>(5), <a href="/docs/linux/man/5-containers-auth-json/">containers-auth.json</a>(5)</p>
 <h2>FOOTNOTES</h2>
<p>1: The Buildah project is committed to inclusivity, a core value of open source. The <b>master</b> and <b>slave</b> mount propagation terminology used here is problematic and divisive, and should be changed. However, these terms are currently used within the Linux kernel and must be used as-is at this time. When the kernel maintainers rectify this usage, Buildah will follow suit immediately.</p>
