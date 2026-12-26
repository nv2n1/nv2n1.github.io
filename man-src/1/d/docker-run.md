---

title: "docker-run(1)"
name: "docker-run"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-run/"
description: "docker-run – Create and run a new container from an image"
---

<p>docker-run – Create and run a new container from an image</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker run [-a|--attach[=[]]] [--add-host[=[]]] [--annotation[=[]]] [--blkio-weight[=[BLKIO-WEIGHT]]] [--blkio-weight-device[=[]]] [-c|--cpu-shares[=0]] [--cap-add[=[]]] [--cap-drop[=[]]] [--cgroupns[=[]]] [--cgroup-parent[=CGROUP-PATH]] [--cidfile[=CIDFILE]] [--cpu-count[=0]] [--cpu-percent[=0]] [--cpu-period[=0]] [--cpu-quota[=0]] [--cpu-rt-period[=0]] [--cpu-rt-runtime[=0]] [--cpus[=0.0]] [--cpuset-cpus[=CPUSET-CPUS]] [--cpuset-mems[=CPUSET-MEMS]] [-d|--detach] [--detach-keys[=[]]] [--device[=[]]] [--device-cgroup-rule[=[]]] [--device-read-bps[=[]]] [--device-read-iops[=[]]] [--device-write-bps[=[]]] [--device-write-iops[=[]]] [--dns[=[]]] [--dns-option[=[]]] [--dns-search[=[]]] [--domainname[=DOMAINNAME]] [-e|--env[=[]]] [--entrypoint[=ENTRYPOINT]] [--env-file[=[]]] [--expose[=[]]] [--group-add[=[]]] [-h|--hostname[=HOSTNAME]] [--help] [--init] [-i|--interactive] [--ip[=IPv4-ADDRESS]] [--ip6[=IPv6-ADDRESS]] [--ipc[=IPC]] [--isolation[=default]] [-l|--label[=[]]] [--label-file[=[]]] [--link[=[]]] [--link-local-ip[=[]]] [--log-driver[=[]]] [--log-opt[=[]]] [-m|--memory[=MEMORY]] [--mac-address[=MAC-ADDRESS]] [--memory-reservation[=MEMORY-RESERVATION]] [--memory-swap[=LIMIT]] [--memory-swappiness[=MEMORY-SWAPPINESS]] [--mount[=[MOUNT]]] [--name[=NAME]] [--network-alias[=[]]] [--network[="bridge"]] [--oom-kill-disable] [--oom-score-adj[=0]] [-P|--publish-all] [-p|--publish[=[]]] [--pid[=[PID]]] [--userns[=[]]] [--pids-limit[=PIDS_LIMIT]] [--privileged] [--read-only] [--restart[=RESTART]] [--rm] [--security-opt[=[]]] [--storage-opt[=[]]] [--stop-signal[=SIGNAL]] [--stop-timeout[=TIMEOUT]] [--shm-size[=[]]] [--sig-proxy[=true]] [--sysctl[=[]]] [-t|--tty] [--tmpfs[=[CONTAINER-DIR[:OPTIONS]]] [-u|--user[=USER]] [--ulimit[=[]]] [--uts[=[]]] [-v|--volume[=[[HOST-DIR:]CONTAINER-DIR[:OPTIONS]]]] [--volume-driver[=DRIVER]] [--volumes-from[=[]]] [-w|--workdir[=WORKDIR]] IMAGE [COMMAND] [ARG...]</code></pre><h2>DESCRIPTION</h2>
<p>Run a process in a new container. <b>docker run</b> starts a process with its own file system, its own networking, and its own isolated process tree. The IMAGE which starts the process may define defaults related to the process that will be run in the container, the networking to expose, and more, but <b>docker run</b> gives final control to the operator or administrator who starts the container from the image. For that reason <b>docker run</b> has more options than any other Docker command.</p>

<p>If the IMAGE is not already loaded then <b>docker run</b> will pull the IMAGE, and all image dependencies, from the repository in the same way running <b>docker</b> <b>pull</b> IMAGE, before it starts the container from that image.</p>

 <h2>OPTIONS</h2>
<p><b>-a</b>, <b>--attach</b>=[] <br/> Attach to STDIN, STDOUT or STDERR.</p>

<p>In foreground mode (the default when <b>-d</b> is not specified), <b>docker run</b> <br/> can start the process in the container and attach the console to the process's <br/> standard input, output, and standard error. It can even pretend to be a TTY <br/> (this is what most commandline executables expect) and pass along signals. <br/> The <b>-a</b> option can be set for each of stdin, stdout, and stderr.</p>

<p><b>--add-host</b>=[] <br/> Add a custom host-to-IP mapping (host=ip, or host:ip)</p>

<p>Add a line to /etc/hosts. The format is hostname=ip, or hostname:ip. <br/> The <b>--add-host</b> option can be set multiple times.</p>

<p><b>--annotation</b>=[] <br/> Add an annotation to the container (passed through to the OCI runtime).</p>

<p>The annotations are provided to the OCI runtime.</p>

<p><b>--blkio-weight</b>=<i>0</i> <br/> Block IO weight (relative weight) accepts a weight value between 10 and 1000.</p>

<p><b>--blkio-weight-device</b>=[] <br/> Block IO weight (relative device weight, format: <b>DEVICE_NAME:WEIGHT</b>).</p>

<p><b>-c</b>, <b>--cpu-shares</b>=<i>0</i> <br/> CPU shares (relative weight)</p>

<p>By default, all containers get the same proportion of CPU cycles. This proportion <br/> can be modified by changing the container's CPU share weighting relative <br/> to the weighting of all other running containers.</p>

<p>To modify the proportion from the default of 1024, use the <b>-c</b> or <b>--cpu-shares</b> <br/> flag to set the weighting to 2 or higher.</p>

<p>The proportion will only apply when CPU-intensive processes are running. <br/> When tasks in one container are idle, other containers can use the <br/> left-over CPU time. The actual amount of CPU time will vary depending on <br/> the number of containers running on the system.</p>

<p>For example, consider three containers, one has a cpu-share of 1024 and <br/> two others have a cpu-share setting of 512. When processes in all three <br/> containers attempt to use 100% of CPU, the first container would receive <br/> 50% of the total CPU time. If you add a fourth container with a cpu-share <br/> of 1024, the first container only gets 33% of the CPU. The remaining containers <br/> receive 16.5%, 16.5% and 33% of the CPU.</p>

<p>On a multi-core system, the shares of CPU time are distributed over all CPU <br/> cores. Even if a container is limited to less than 100% of CPU time, it can <br/> use 100% of each individual CPU core.</p>

<p>For example, consider a system with more than three cores. If you start one <br/> container <b>{C0}</b> with <b>-c=512</b> running one process, and another container <br/> <b>{C1}</b> with <b>-c=1024</b> running two processes, this can result in the following <br/> division of CPU shares:</p>

<pre>PID    container	CPU	CPU share
100    {C0}		0	100% of CPU0
101    {C1}		1	100% of CPU1
102    {C1}		2	100% of CPU2
</pre>

<p><b>--cap-add</b>=[] <br/> Add Linux capabilities</p>

<p><b>--cap-drop</b>=[] <br/> Drop Linux capabilities</p>

<p><b>--cgroupns</b>=&quot;&quot; <br/> Set the cgroup namespace mode for the container. <br/> <b>host</b>: run the container in the host's cgroup namespace <br/> <b>private</b>: run the container in its own private cgroup namespace <br/> <b>&quot;&quot;</b>: (unset) use the daemon's default configuration (<b>host</b> on cgroup v1, <b>private</b> on cgroup v2)</p>

<p><b>--cgroup-parent</b>=&quot;&quot; <br/> Path to cgroups under which the cgroup for the container will be created. <br/> If the path is not absolute, the path is considered to be relative to the <br/> cgroups path of the init process. Cgroups will be created if they do not <br/> already exist.</p>

<p><b>--cidfile</b>=&quot;&quot; <br/> Write the container ID to the file</p>

<p><b>--cpu-count</b>=<i>0</i> <br/> Limit the number of CPUs available for execution by the container.</p>

<p>On Windows Server containers, this is approximated as a percentage of total <br/> CPU usage. On Windows Server containers, the processor resource controls <br/> are mutually exclusive, the order of precedence is CPUCount first, then <br/> CPUShares, and CPUPercent last.</p>

<p><b>--cpu-percent</b>=<i>0</i> <br/> Limit the percentage of CPU available for execution by a container running <br/> on a Windows daemon.</p>

<p>On Windows Server containers, the processor resource controls are mutually <br/> exclusive, the order of precedence is CPUCount first, then CPUShares, and <br/> CPUPercent last.</p>

<p><b>--cpu-period</b>=<i>0</i> <br/> Limit the CPU CFS (Completely Fair Scheduler) period</p>

<p>Limit the container's CPU usage. This flag tell the kernel to restrict the <br/> container's CPU usage to the period you specify.</p>

<p><b>--cpuset-cpus</b>=&quot;&quot; <br/> CPUs in which to allow execution (0-3, 0,1)</p>

<p><b>--cpuset-mems</b>=&quot;&quot; <br/> Memory nodes (MEMs) in which to allow execution (0-3, 0,1). Only effective <br/> on NUMA systems.</p>

<p>If you have four memory nodes on your system (0-3), use <b>--cpuset-mems=0,1</b> then processes in your Docker container will only use memory from the first two memory nodes.</p>

<p><b>--cpu-quota</b>=<i>0</i> <br/> Limit the CPU CFS (Completely Fair Scheduler) quota</p>

<p>Limit the container's CPU usage. By default, containers run with the full <br/> CPU resource. This flag tell the kernel to restrict the container's CPU <br/> usage to the quota you specify.</p>

<p><b>--cpu-rt-period</b>=0 <br/> Limit the CPU real-time period in microseconds</p>

<p>Limit the container's Real Time CPU usage. This flag tell the kernel to <br/> restrict the container's Real Time CPU usage to the period you specify.</p>

<p><b>--cpu-rt-runtime</b>=0 <br/> Limit the CPU real-time runtime in microseconds</p>

<p>Limit the containers Real Time CPU usage. This flag tells the kernel to <br/> limit the amount of time in a given CPU period Real Time tasks may consume. <br/> For example, a period of 1,000,000us and Runtime of 950,000us means that <br/> this container could consume 95% of available CPU and leave the remaining <br/> 5% to normal priority tasks.</p>

<p>The sum of all runtimes across containers cannot exceed the amount allotted <br/> to the parent cgroup.</p>

<p><b>--cpus</b>=0.0 <br/> Number of CPUs. The default is <i>0.0</i> which means no limit.</p>

<p><b>-d</b>, <b>--detach</b>=<i>true</i>|<i>false</i> <br/> Detached mode: run the container in the background and print the new <br/> container ID. The default is <i>false</i>.</p>

<p>At any time you can run <b>docker ps</b> in the other shell to view a list <br/> of the running containers. You can reattach to a detached container with <br/> <b>docker attach</b>.</p>

<p>When attached in the tty mode, you can detach from the container (and leave <br/> it running) using a configurable key sequence. The default sequence is <br/> <b>CTRL-p CTRL-q</b>. <br/> You configure the key sequence using the <b>--detach-keys</b> option or a <br/> configuration file. See <b>config-json(5)</b> for documentation on using a <br/> configuration file.</p>

<p><b>--detach-keys</b>=<i>key</i> <br/> Override the key sequence for detaching a container; <i>key</i> is a single <br/> character from the [a-Z] range, or <b>ctrl</b>-<i>value</i>, where <i>value</i> is <br/> one of: <b>a-z</b>, <b>@</b>, <b>^</b>, <b>[</b>, <b>,</b>, or <b>_</b>.</p>

<p><b>--device</b>=<i>onhost</i>:<i>incontainer</i>[:<i>mode</i>] <br/> Add a host device <i>onhost</i> to the container under the <i>incontainer</i> name. <br/> Optional <i>mode</i> parameter can be used to specify device permissions, it is <br/> a combination of <b>r</b> (for read), <b>w</b> (for write), and <b>m</b> (for <br/> <b><a href="/docs/linux/man/2-mknod/">mknod</a></b>(2)).</p>

<p>For example, <b>--device=/dev/sdc:/dev/xvdc:rwm</b> will give a container all <br/> permissions for the host device <b>/dev/sdc</b>, seen as <b>/dev/xvdc</b> inside <br/> the container.</p>

<p><b>--device-cgroup-rule</b>=&quot;<i>type</i> <i>major</i>:<i>minor</i> <i>mode</i>&quot; <br/> Add a rule to the cgroup allowed devices list. The rule is expected to be <br/> in the format specified in the Linux kernel documentation <br/> (Documentation/cgroup-v1/devices.txt): <br/> - <i>type</i>: <b>a</b> (all), <b>c</b> (char), or <b>b</b> (block); <br/> - <i>major</i> and <i>minor</i>: either a number, or <b>*</b> for all; <br/> - <i>mode</i>: a composition of <b>r</b> (read), <b>w</b> (write), and <b>m</b> (<b><a href="/docs/linux/man/2-mknod/">mknod</a></b>(2)).</p>

<p>Example: <b>--device-cgroup-rule &quot;c 1:3 mr&quot;</b>: allow for a character device <br/> identified by <b>1:3</b> to be created and read.</p>

<p><b>--device-read-bps</b>=[] <br/> Limit read rate from a device (e.g. --device-read-bps=/dev/sda:1mb)</p>

<p><b>--device-read-iops</b>=[] <br/> Limit read rate from a device (e.g. --device-read-iops=/dev/sda:1000)</p>

<p><b>--device-write-bps</b>=[] <br/> Limit write rate to a device (e.g. --device-write-bps=/dev/sda:1mb)</p>

<p><b>--device-write-iops</b>=[] <br/> Limit write rate to a device (e.g. --device-write-iops=/dev/sda:1000)</p>

<p><b>--dns-search</b>=[] <br/> Set custom DNS search domains (Use --dns-search=. if you don't wish to set <br/> the search domain)</p>

<p><b>--dns-option</b>=[] <br/> Set custom DNS options</p>

<p><b>--dns</b>=[] <br/> Set custom DNS servers</p>

<p>This option can be used to override the DNS configuration passed to the <br/> container. Typically this is necessary when the host DNS configuration <br/> is invalid for the container (e.g., 127.0.0.1). When this is the case <br/> the <b>--dns</b> flags is necessary for every run.</p>

<p><b>--domainname</b>=&quot;&quot; <br/> Container NIS domain name</p>

<p>Sets the container's NIS domain name (see also <b><a href="/docs/linux/man/2-setdomainname/">setdomainname</a>(2)</b>) that is <br/> available inside the container.</p>

<p><b>-e</b>, <b>--env</b>=[] <br/> Set environment variables</p>

<p>This option allows you to specify arbitrary environment variables that are available for the process that will be launched inside of the container.</p>

<p><b>--entrypoint</b>=&quot;&quot; <br/> Overwrite the default ENTRYPOINT of the image</p>

<p>This option allows you to overwrite the default entrypoint of the image that <br/> is set in the Dockerfile. The ENTRYPOINT of an image is similar to a COMMAND <br/> because it specifies what executable to run when the container starts, but it is <br/> (purposely) more difficult to override. The ENTRYPOINT gives a container its <br/> default nature or behavior, so that when you set an ENTRYPOINT you can run the <br/> container as if it were that binary, complete with default options, and you can <br/> pass in more options via the COMMAND. But, sometimes an operator may want to run <br/> something else inside the container, so you can override the default ENTRYPOINT <br/> at runtime by using a <b>--entrypoint</b> and a string to specify the new <br/> ENTRYPOINT.</p>

<p><b>--env-file</b>=[] <br/> Read in a line delimited file of environment variables</p>

<p><b>--expose</b>=[] <br/> Expose a port, or a range of ports (e.g. --expose=3300-3310) informs the <br/> docker daemon that the container listens on the specified network ports at <br/> runtime. The docker daemon uses this information to interconnect containers <br/> using links and to set up port redirection on the host system.</p>

<p><b>--group-add</b>=[] <br/> Add additional groups to run as</p>

<p><b>-h</b>, <b>--hostname</b>=&quot;&quot; <br/> Container host name</p>

<p>Sets the container host name that is available inside the container.</p>

<p><b>--help</b> <br/> Print usage statement</p>

<p><b>--init</b> <br/> Run an init inside the container that forwards signals and reaps processes</p>

<p><b>-i</b>, <b>--interactive</b>=<i>true</i>|<i>false</i> <br/> Keep STDIN open even if not attached. The default is <i>false</i>.</p>

<p>When set to true, keep stdin open even if not attached.</p>

<p><b>--ip</b>=&quot;&quot; <br/> Sets the container's interface IPv4 address (e.g., 172.23.0.9)</p>

<p>It can only be used in conjunction with <b>--network</b> for user-defined networks</p>

<p><b>--ip6</b>=&quot;&quot; <br/> Sets the container's interface IPv6 address (e.g., 2001:db8::1b99)</p>

<p>It can only be used in conjunction with <b>--network</b> for user-defined networks</p>

<p><b>--ipc</b>=&quot;&quot; <br/> Sets the IPC mode for the container. The following values are accepted:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b>Value</b></td> <td><b>Description</b></td> </tr> <tr> <td>(empty)</td> <td>Use daemon's default.</td> </tr> <tr> <td><b>none</b></td> <td>Own private IPC namespace, with /dev/shm not mounted.</td> </tr> <tr> <td><b>private</b></td> <td>Own private IPC namespace.</td> </tr> <tr> <td><b>shareable</b></td> <td>Own private IPC namespace, with a possibility to share it with other containers.</td> </tr> <tr> <td><b>container:</b><i>name-or-ID</i></td> <td>Join another (&quot;shareable&quot;) container's IPC namespace.</td> </tr> <tr> <td><b>host</b></td> <td>Use the host system's IPC namespace.</td> </tr>
</table>

<p>If not specified, daemon default is used, which can either be <b>private</b> or <b>shareable</b>, depending on the daemon version and configuration.</p>

<p><b>--isolation</b>=&quot;<i>default</i>&quot; <br/> Isolation specifies the type of isolation technology used by containers. Note that the default on Windows server is <b>process</b>, and the default on Windows client is <b>hyperv</b>. Linux only supports <b>default</b>.</p>

<p><b>-l</b>, <b>--label</b> <i>key</i>=<i>value</i> <br/> Set metadata on the container (for example, <b>--label com.example.key=value</b>).</p>

<p><b>--label-file</b>=[] <br/> Read in a line delimited file of labels</p>

<p><b>--link</b>=<i>name-or-id</i>[:<i>alias</i>] <br/> Add link to another container.</p>

<p>If the operator uses <b>--link</b> when starting the new client container, then the client container can access the exposed port via a private networking interface. Docker will set some environment variables in the client container to help indicate which interface and port to use.</p>

<p><b>--link-local-ip</b>=[] <br/> Add one or more link-local IPv4/IPv6 addresses to the container's interface</p>

<p><b>--log-driver</b>=&quot;<i>json-file</i>|<i>syslog</i>|<i>journald</i>|<i>gelf</i>|<i>fluentd</i>|<i>awslogs</i>|<i>splunk</i>|<i>etwlogs</i>|<i>gcplogs</i>|<i>none</i>&quot; <br/> Logging driver for the container. Default is defined by daemon <b>--log-driver</b> flag. <br/> <b>Warning</b>: the <b>docker logs</b> command works only for the <b>json-file</b> and <br/> <b>journald</b> logging drivers.</p>

<p><b>--log-opt</b>=[] <br/> Logging driver specific options.</p>

<p><b>-m</b>, <b>--memory</b>=<i>number</i>[*S] <br/> Memory limit; <i>S</i> is an optional suffix which can be one of <b>b</b>, <b>k</b>, <b>m</b>, or <b>g</b>.</p>

<p>Allows you to constrain the memory available to a container. If the host <br/> supports swap memory, then the <b>-m</b> memory setting can be larger than physical <br/> RAM. If a limit of 0 is specified (not using <b>-m</b>), the container's memory is <br/> not limited. The actual limit may be rounded up to a multiple of the operating <br/> system's page size (the value would be very large, that's millions of trillions).</p>

<p><b>--memory-reservation</b>=<i>number</i>[*S] <br/> Memory soft limit; <i>S</i> is an optional suffix which can be one of <b>b</b>, <b>k</b>, <b>m</b>, or <b>g</b>.</p>

<p>After setting memory reservation, when the system detects memory contention <br/> or low memory, containers are forced to restrict their consumption to their <br/> reservation. So you should always set the value below <b>--memory</b>, otherwise the <br/> hard limit will take precedence. By default, memory reservation will be the same <br/> as memory limit.</p>

<p><b>--memory-swap</b>=<i>number</i>[<i>S</i>] <br/> Combined memory plus swap limit; <i>S</i> is an optional suffix which can be <br/> one of <b>b</b>, <b>k</b>, <b>m</b>, or <b>g</b>.</p>

<p>This option can only be used together with <b>--memory</b>. The argument <br/> should always be larger than that of <b>--memory</b>. Default is double the <br/> value of <b>--memory</b>. Set to <b>-1</b> to enable unlimited swap.</p>

<p><b>--mac-address</b>=&quot;&quot; <br/> Container MAC address (e.g., <b>92:d0:c6:0a:29:33</b>)</p>

<p>Remember that the MAC address in an Ethernet network must be unique. The IPv6 link-local address will be based on the device's MAC address according to RFC4862.</p>

<p><b>--mount</b> <b>type=</b><i>TYPE</i>,<i>TYPE-SPECIFIC-OPTION</i>[,...] <br/> Attach a filesystem mount to the container</p>

<p>Current supported mount <b>TYPES</b> are <b>bind</b>, <b>volume</b>, and <b>tmpfs</b>.</p>

<p>For example;</p>

<p><b>type=bind,source=/path/on/host,destination=/path/in/container</b></p>

<p><b>type=volume,source=my-volume,destination=/path/in/container,volume-label=&quot;color=red&quot;</b></p>

<p><b>type=tmpfs,tmpfs-size=512M,destination=/path/in/container</b></p>

<p>Common Options:</p>
<ul> <li><b>src</b>, <b>source</b>: mount source spec for <b>bind</b> and <b>volume</b>. Mandatory for <b>bind</b>.</li> <li><b>dst</b>, <b>destination</b>, <b>target</b>: mount destination spec.</li> <li><b>ro</b>, <b>readonly</b>: <b>true</b> or <b>false</b> (default).  </li>
</ul>
<p><b>Note</b>: setting <b>readonly</b> for a bind mount may not make its submounts <br/> read-only depending on the kernel version. See also <b>bind-recursive</b>.</p>

<p>Options specific to <b>bind</b>:</p>
<ul> <li><b>bind-propagation</b>: <b>shared</b>, <b>slave</b>, <b>private</b>, <b>rshared</b>, <b>rslave</b>, or <b>rprivate</b>(default). See also <b><a href="/docs/linux/man/2-mount/">mount</a>(2)</b>.</li> <li><b>consistency</b>: <b>consistent</b>(default), <b>cached</b>, or <b>delegated</b>. Currently, only effective for Docker for Mac.</li> <li><b>bind-recursive</b>: <b>enabled</b> (default), <b>disabled</b>, <b>writable</b>, or <b>readonly</b>: <br/> If set to <b>enabled</b>, submounts are recursively bind-mounted and attempted to be made recursively read-only. <br/> If set to <b>disabled</b>, submounts are not recursively bind-mounted. <br/> If set to <b>writable</b>, submounts are recursively bind-mounted but not made recursively read-only. <br/> If set to <b>readonly</b>, submounts are recursively bind-mounted and forcibly made recursively read-only.  </li>
</ul>
<p>Options specific to <b>volume</b>:</p>
<ul> <li><b>volume-driver</b>: Name of the volume-driver plugin.</li> <li><b>volume-label</b>: Custom metadata.</li> <li><b>volume-nocopy</b>: <b>true</b>(default) or <b>false</b>. If set to <b>false</b>, the Engine <br/> copies existing files and directories under the mount-path into the volume, <br/> allowing the host to access them.</li> <li><b>volume-opt</b>: specific to a given volume driver.  </li>
</ul>
<p>Options specific to <b>tmpfs</b>:</p>
<ul> <li><b>tmpfs-size</b>: Size of the tmpfs mount in bytes. Unlimited by default in Linux.</li> <li><b>tmpfs-mode</b>: File mode of the tmpfs in octal. (e.g. <b>700</b> or <b>0700</b>.) Defaults to <b>1777</b> in Linux.  </li>
</ul>
<p><b>--name</b>=&quot;&quot; <br/> Assign a name to the container</p>

<p>The operator can identify a container in three ways:</p>
<ul> <li><b>long ID</b>: <b>f78375b1c487e03c9438c729345e54db9d20cfa2ac1fc3494b6eb60872e74778</b></li> <li><b>short ID</b>: <b>f78375b1c487</b></li> <li><b>Name</b>: <b>evil_ptolemy</b>  </li>
</ul>
<p>The ID identifiers come from the Docker daemon, and if a name is not assigned <br/> to the container with <b>--name</b> then the daemon will also generate a random <br/> string name. The name is useful when defining links (see <b>--link</b>) (or any <br/> other place you need to identify a container). This works for both background <br/> and foreground Docker containers.</p>

<p><b>--network</b>=<i>type</i> <br/> Set the Network mode for the container. Supported values are:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b>Value</b></td> <td><b>Description</b></td> </tr> <tr> <td><b>none</b></td> <td>No networking in the container.</td> </tr> <tr> <td><b>bridge</b></td> <td>Connect the container to the default Docker bridge via veth interfaces.</td> </tr> <tr> <td><b>host</b></td> <td>Use the host's network stack inside the container.</td> </tr> <tr> <td><b>container:</b><i>name</i>|<i>id</i></td> <td>Use the network stack of another container, specified via its <i>name</i> or <i>id</i>.</td> </tr> <tr> <td><i>network-name</i>|<i>network-id</i></td> <td>Connects the container to a user created network (using <b>docker network create</b> command)</td> </tr>
</table>

<p>Default is <b>bridge</b>.</p>

<p><b>--network-alias</b>=[] <br/> Add network-scoped alias for the container</p>

<p><b>--oom-kill-disable</b>=<i>true</i>|<i>false</i> <br/> Whether to disable OOM Killer for the container or not.</p>

<p><b>--oom-score-adj</b>=&quot;&quot; <br/> Tune the host's OOM preferences for containers (accepts -1000 to 1000)</p>

<p><b>-P</b>, <b>--publish-all</b>=<i>true</i>|<i>false</i> <br/> Publish all exposed ports to random ports on the host interfaces. The default is <i>false</i>.</p>

<p>When set to true publish all exposed ports to the host interfaces. The default is false. If the operator uses -P (or -p) then Docker will make the exposed port accessible on the host and the ports will be available to any client that can reach the host. When using -P, Docker will bind any exposed port to a random port on the host within an <i>ephemeral port range</i> defined by <b>/proc/sys/net/ipv4/ip_local_port_range</b>. To find the mapping between the host ports and the exposed ports, use <b>docker port</b>(1).</p>

<p><b>-p</b>, <b>--publish</b> <i>ip</i>:[<i>hostPort</i>]:<i>containerPort</i> | [<i>hostPort</i>:]<i>containerPort</i> <br/> Publish a container's port, or range of ports, to the host.</p>

<p>Both <i>hostPort</i> and <i>containerPort</i> can be specified as a range. When specifying ranges for both, the number of ports in ranges should be equal.</p>

<p>Examples: <b>-p 1234-1236:1222-1224</b>, <b>-p 127.0.0.1:$HOSTPORT:$CONTAINERPORT</b>.</p>

<p>Use <b>docker port</b>(1) to see the actual mapping, e.g. <b>docker port CONTAINER $CONTAINERPORT</b>.</p>

<p><b>--pid</b>=&quot;&quot; <br/> Set the PID mode for the container <br/> Default is to create a private PID namespace for the container <br/> 'container:': join another container's PID namespace <br/> 'host': use the host's PID namespace for the container. Note: the host mode <br/> gives the container full access to local PID and is therefore considered insecure.</p>

<p><b>--userns</b>=&quot;&quot; <br/> Set the usernamespace mode for the container when <b>userns-remap</b> option is enabled. <br/> <b>host</b>: use the host usernamespace and enable all privileged options (e.g., <b>pid=host</b> or <b>--privileged</b>).</p>

<p><b>--pids-limit</b>=&quot;&quot; <br/> Tune the container's pids (process IDs) limit. Set to <b>-1</b> to have unlimited pids for the container.</p>

<p><b>--uts</b>=<i>type</i> <br/> Set the UTS mode for the container. The only possible <i>type</i> is <b>host</b>, <br/> meaning to use the host's UTS namespace inside the container.</p>

<p>Note: the host mode gives the container access to changing the host's hostname <br/> and is therefore considered insecure.</p>

<p><b>--privileged</b> [<b>true</b>|<b>false</b>] <br/> Give extended privileges to this container. A &quot;privileged&quot; container is given access to all devices.</p>

<p>When the operator executes <b>docker run --privileged</b>, Docker will enable access to all devices on the host as well as set some configuration in AppArmor to allow the container nearly all the same access to the host as processes running outside of a container on the host.</p>

<p><b>--read-only</b>=<b>true</b>|<b>false</b> <br/> Mount the container's root filesystem as read only.</p>

<p>By default a container will have its root filesystem writable allowing processes to write files anywhere. By specifying the <b>--read-only</b> flag the container will have its root filesystem mounted as read only prohibiting any writes.</p>

<p><b>--restart</b> <i>policy</i> <br/> Restart policy to apply when a container exits. Supported values are:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b>Policy</b></td> <td><b>Result</b></td> </tr> <tr> <td><b>no</b></td> <td>Do not automatically restart the container when it exits.</td> </tr> <tr> <td><b>on-failure</b>[:<i>max-retries</i>]</td> <td>Restart only if the container exits with a non-zero exit status. Optionally, limit the number of restart retries the Docker daemon attempts.</td> </tr> <tr> <td><b>always</b></td> <td>Always restart the container regardless of the exit status. When you specify always, the Docker daemon tries to restart the container indefinitely. The container always start on daemon startup, regardless of the current state of the container.</td> </tr> <tr> <td><b>unless-stopped</b></td> <td>Always restart the container regardless of the exit status, but do not start it on daemon startup if the container has been put to a stopped state before.</td> </tr>
</table>

<p>Default is <b>no</b>.</p>

<p><b>--rm</b> <b>true</b>|<b>false</b> <br/> Automatically remove the container and its associated anonymous volumes when it exits. The default is <b>false</b>. <br/> <b>--rm</b> flag can work together with <b>-d</b>, and auto-removal will be done on <br/> daemon side. Note that it's incompatible with any restart policy other than <br/> <b>none</b>.</p>

<p><b>--security-opt</b> <i>value</i>[,...] <br/> Security Options for the container. The following options can be given:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b>Option</b></td> <td><b>Description</b></td> </tr> <tr> <td>&quot;label=user:USER&quot;</td> <td>Set the label user for the container</td> </tr> <tr> <td>&quot;label=role:ROLE&quot;</td> <td>Set the label role for the container</td> </tr> <tr> <td>&quot;label=type:TYPE&quot;</td> <td>Set the label type for the container</td> </tr> <tr> <td>&quot;label=level:LEVEL&quot;</td> <td>Set the label level for the container</td> </tr> <tr> <td>&quot;label=disable&quot;</td> <td>Turn off label confinement for the container</td> </tr> <tr> <td>&quot;no-new-privileges&quot;</td> <td>Disable container processes from gaining additional privileges</td> </tr> <tr> <td>&quot;seccomp=unconfined&quot;</td> <td>Turn off seccomp confinement for the container</td> </tr> <tr> <td>&quot;seccomp=profile.json&quot;</td> <td>White listed syscalls seccomp Json file to be used as a seccomp filter</td> </tr> <tr> <td>&quot;apparmor=unconfined&quot;</td> <td>Turn off apparmor confinement for the container</td> </tr> <tr> <td>&quot;apparmor=your-profile&quot;</td> <td>Set the apparmor confinement profile for the container</td> </tr>
</table>

<p><b>--storage-opt</b> <br/> Storage driver options per container</p>

<p>$ docker run -it --storage-opt size=120G fedora /bin/bash</p>

<p>This (size) will allow to set the container rootfs size to 120G at creation <br/> time. This option is only available for the <b>btrfs</b>, <b>overlay2</b> and <b>zfs</b> <br/> graph drivers. <br/> For the <b>btrfs</b> and <b>zfs</b> storage drivers, user cannot pass a size less than <br/> the Default BaseFS Size. For the <b>overlay2</b> storage driver, the size option <br/> is only available if the backing fs is <b>xfs</b> and mounted with the <b>pquota</b> <br/> mount option. Under these conditions, user can pass any size less than the <br/> backing fs size.</p>

<p><b>--stop-signal</b>=&quot;&quot; <br/> Signal to stop the container.</p>

<p>The <b>--stop-signal</b> flag sets the system call signal that will be sent to the <br/> container to exit. This signal can be a signal name in the format <b>SIG&lt;NAME&gt;</b>, <br/> for instance <b>SIGKILL</b>, or an unsigned number that matches a position in the <br/> kernel's syscall table, for instance <b>9</b>.</p>

<p>The default is defined by <b>STOPSIGNAL</b> in the image, or <b>SIGTERM</b> if the image <br/> has no <b>STOPSIGNAL</b> defined.</p>

<p><b>--stop-timeout</b> <br/> Timeout (in seconds) to stop a container, or <b>-1</b> to disable timeout.</p>

<p>The <b>--stop-timeout</b> flag sets the number of seconds to wait for the container <br/> to stop after sending the pre-defined (see <b>--stop-signal</b>) system call signal. <br/> If the container does not exit after the timeout elapses, it is forcibly killed <br/> with a <b>SIGKILL</b> signal.</p>

<p>If <b>--stop-timeout</b> is set to <b>-1</b>, no timeout is applied, and the daemon will <br/> wait indefinitely for the container to exit.</p>

<p>The default is determined by the daemon, and 10 seconds for Linux containers, <br/> and 30 seconds for Windows containers.</p>

<p><b>--shm-size</b>=&quot;&quot; <br/> Size of <b>/dev/shm</b>. The format is <b>&lt;number&gt;&lt;unit&gt;</b>. <br/> <b>number</b> must be greater than <b>0</b>. Unit is optional and can be <b>b</b> (bytes), <br/> <b>k</b> (kilobytes), <b>m</b>(megabytes), or <b>g</b> (gigabytes). If you omit the unit, <br/> the system uses bytes. If you omit the size entirely, the system uses <b>64m</b>.</p>

<p><b>--sysctl</b>=SYSCTL <br/> Configure namespaced kernel parameters at runtime</p>

<p>IPC Namespace - current sysctls allowed:</p>

<p>kernel.msgmax, kernel.msgmnb, kernel.msgmni, kernel.sem, kernel.shmall, <br/> kernel.shmmax, kernel.shmmni, kernel.shm_rmid_forced, and sysctls beginning <br/> with fs.mqueue.*</p>

<p>If you use the <b>--ipc=host</b> option these sysctls will not be allowed.</p>

<p>Network Namespace - current sysctls allowed: <br/> Sysctls beginning with net.*</p>

<p>If you use the <b>--network=host</b> option these sysctls will not be allowed.</p>

<p><b>--sig-proxy</b>=<i>true</i>|<i>false</i> <br/> Proxy received signals to the process (non-TTY mode only). SIGCHLD, SIGSTOP, <br/> and SIGKILL are not proxied. The default is <i>true</i>.</p>

<p><b>--memory-swappiness</b>=&quot;&quot; <br/> Tune a container's memory swappiness behavior. Accepts an integer between 0 and 100.</p>

<p><b>-t</b>, <b>--tty</b>=<i>true</i>|<i>false</i> <br/> Allocate a pseudo-TTY. The default is <i>false</i>.</p>

<p>When set to true Docker can allocate a pseudo-tty and attach to the standard input of any container. This can be used, for example, to run a throwaway interactive shell. The default is false.</p>

<p>The <b>-t</b> option is incompatible with a redirection of the docker client standard input.</p>

<p><b>--tmpfs</b>=[] Create a tmpfs mount</p>

<p>Mount a temporary filesystem (<b>tmpfs</b>) mount into a container, for example:</p>

<p>$ docker run -d --tmpfs /tmp:rw,size=787448k,mode=1777 my_image</p>

<p>This command mounts a <b>tmpfs</b> at <b>/tmp</b> within the container. The supported mount options are the same as the Linux default <b>mount</b> flags. If you do not specify any options, the systems uses the following options: <b>rw,noexec,nosuid,nodev,size=65536k</b>.</p>

<p>See also <b>--mount</b>, which is the successor of <b>--tmpfs</b> and <b>--volume</b>. <br/> Even though there is no plan to deprecate <b>--tmpfs</b>, usage of <b>--mount</b> is recommended.</p>

<p><b>-u</b>, <b>--user</b>=&quot;&quot; <br/> Sets the username or UID used and optionally the groupname or GID for the specified command.</p>

<p>The following examples are all valid: <br/> --user [user | user:group | uid | uid:gid | user:gid | uid:group ]</p>

<p>Without this argument the command will be run as root in the container.</p>

<p><b>--ulimit</b>=[] <br/> Ulimit options</p>

<p><b>-v</b>|<b>--volume</b>[=<i>[[HOST-DIR:]CONTAINER-DIR[:OPTIONS]]</i>] <br/> Create a bind mount. If you specify, <b>-v /HOST-DIR:/CONTAINER-DIR</b>, Docker <br/> bind mounts <b>/HOST-DIR</b> in the host to <b>/CONTAINER-DIR</b> in the Docker <br/> container. If 'HOST-DIR' is omitted, Docker automatically creates the new <br/> volume on the host. The <b>OPTIONS</b> are a comma delimited list and can be:</p>
<ul> <li>[rw|ro]</li> <li>[z|Z]</li> <li>[<b>[r]shared</b>|<b>[r]slave</b>|<b>[r]private</b>]</li> <li>[<b>delegated</b>|<b>cached</b>|<b>consistent</b>]</li> <li>[nocopy]  </li>
</ul>
<p>The <b>CONTAINER-DIR</b> must be an absolute path such as <b>/src/docs</b>. The <b>HOST-DIR</b> can be an absolute path or a <b>name</b> value. A <b>name</b> value must start with an alphanumeric character, followed by <b>a-z0-9</b>, <b>_</b> (underscore), <b>.</b> (period) or <b>-</b> (hyphen). An absolute path starts with a <b>/</b> (forward slash).</p>

<p>If you supply a <b>HOST-DIR</b> that is an absolute path, Docker bind-mounts to the path you specify. If you supply a <b>name</b>, Docker creates a named volume by that <b>name</b>. For example, you can specify either <b>/foo</b> or <b>foo</b> for a <b>HOST-DIR</b> value. If you supply the <b>/foo</b> value, Docker creates a bind mount. If you supply the <b>foo</b> specification, Docker creates a named volume.</p>

<p>You can specify multiple <b>-v</b> options to mount one or more mounts to a container. To use these same mounts in other containers, specify the <b>--volumes-from</b> option also.</p>

<p>You can supply additional options for each bind mount following an additional colon. A <b>:ro</b> or <b>:rw</b> suffix mounts a volume in read-only or read-write mode, respectively. By default, volumes are mounted in read-write mode. You can also specify the consistency requirement for the mount, either <b>:consistent</b> (the default), <b>:cached</b>, or <b>:delegated</b>. Multiple options are separated by commas, e.g. <b>:ro,cached</b>.</p>

<p>Labeling systems like SELinux require that proper labels are placed on volume content mounted into a container. Without a label, the security system might prevent the processes running inside the container from using the content. By default, Docker does not change the labels set by the OS.</p>

<p>To change a label in the container context, you can add either of two suffixes <b>:z</b> or <b>:Z</b> to the volume mount. These suffixes tell Docker to relabel file objects on the shared volumes. The <b>z</b> option tells Docker that two containers share the volume content. As a result, Docker labels the content with a shared content label. Shared volume labels allow all containers to read/write content. The <b>Z</b> option tells Docker to label the content with a private unshared label. Only the current container can use a private volume.</p>

<p>By default bind mounted volumes are <b>private</b>. That means any mounts done inside container will not be visible on host and vice versa. One can change this behavior by specifying a volume mount propagation property. Making a volume <b>shared</b> mounts done under that volume inside container will be visible on host and vice versa. Making a volume <b>slave</b> enables only one way mount propagation and that is mounts done on host under that volume will be visible inside container but not the other way around.</p>

<p>To control mount propagation property of volume one can use <b>:[r]shared</b>, <b>:[r]slave</b> or <b>:[r]private</b> propagation flag. Propagation property can be specified only for bind mounted volumes and not for internal volumes or named volumes. For mount propagation to work source mount point (mount point where source dir is mounted on) has to have right propagation properties. For shared volumes, source mount point has to be shared. And for slave volumes, source mount has to be either shared or slave.</p>

<p>Use <b>df &lt;source-dir&gt;</b> to figure out the source mount and then use <b>findmnt -o TARGET,PROPAGATION &lt;source-mount-dir&gt;</b> to figure out propagation properties of source mount. If <b>findmnt</b> utility is not available, then one can look at mount entry for source mount point in <b>/proc/self/mountinfo</b>. Look at <b>optional fields</b> and see if any propagation properties are specified. <b>shared:X</b> means mount is <b>shared</b>, <b>master:X</b> means mount is <b>slave</b> and if nothing is there that means mount is <b>private</b>.</p>

<p>To change propagation properties of a mount point use <b>mount</b> command. For example, if one wants to bind mount source directory <b>/foo</b> one can do <b>mount --bind /foo /foo</b> and <b>mount --make-private --make-shared /foo</b>. This will convert /foo into a <b>shared</b> mount point. Alternatively one can directly change propagation properties of source mount. Say <b>/</b> is source mount for <b>/foo</b>, then use <b>mount --make-shared /</b> to convert <b>/</b> into a <b>shared</b> mount.</p>

 
<p><b>Note</b>: When using systemd to manage the Docker daemon's start and stop, in the systemd unit file there is an option to control mount propagation for the Docker daemon itself, called <b>MountFlags</b>. The value of this setting may cause Docker to not see mount propagation changes made on the mount point. For example, if this value is <b>slave</b>, you may not be able to use the <b>shared</b> or <b>rshared</b> propagation on a volume.</p>
 
<p>To disable automatic copying of data from the container path to the volume, use the <b>nocopy</b> flag. The <b>nocopy</b> flag can be set on bind mounts and named volumes.</p>

<p>See also <b>--mount</b>, which is the successor of <b>--tmpfs</b> and <b>--volume</b>. Even though there is no plan to deprecate <b>--volume</b>, usage of <b>--mount</b> is recommended.</p>

<p><b>--volume-driver</b>=&quot;&quot; <br/> Container's volume driver. This driver creates volumes specified either from <br/> a Dockerfile's <b>VOLUME</b> instruction or from the <b>docker run -v</b> flag. <br/> See <b><a href="/docs/linux/man/1-docker-volume-create/">docker-volume-create</a>(1)</b> for full details.</p>

<p><b>--volumes-from</b>=[] <br/> Mount volumes from the specified container(s)</p>

<p>Mounts already mounted volumes from a source container onto another <br/> container. You must supply the source's container-id. To share <br/> a volume, use the <b>--volumes-from</b> option when running <br/> the target container. You can share volumes even if the source container <br/> is not running.</p>

<p>By default, Docker mounts the volumes in the same mode (read-write or <br/> read-only) as it is mounted in the source container. Optionally, you <br/> can change this by suffixing the container-id with either the <b>:ro</b> or <br/> <b>:rw</b> keyword.</p>

<p>If the location of the volume from the source container overlaps with <br/> data residing on a target container, then the volume hides <br/> that data on the target.</p>

<p><b>-w</b>, <b>--workdir</b>=&quot;&quot; <br/> Working directory inside the container</p>

<p>The default working directory for running binaries within a container is the root directory (/). The developer can set a different default with the Dockerfile WORKDIR instruction. The operator can override the working directory by using the <b>-w</b> option.</p>

 <h2>Exit Status</h2>
<p>The exit code from <b>docker run</b> gives information about why the container failed to run or why it exited. When <b>docker run</b> exits with a non-zero code, the exit codes follow the <b>chroot</b> standard, see below:</p>

<p><b></b><i>125</i><b></b><i> if the error is with Docker daemon </i><b></b><i>itself</i><b></b><i></i></p>

<pre>$ docker run --foo busybox; echo $?
# flag provided but not defined: --foo
  See 'docker run --help'.
  125
</pre>

<p><b></b><i>126</i><b></b><i> if the </i><b></b><i>contained command</i><b></b><i> cannot be invoked</i></p>

<pre>$ docker run busybox /etc; echo $?
# exec: &quot;/etc&quot;: permission denied
  docker: Error response from daemon: Contained command could not be invoked
  126
</pre>

<p><b></b><i>127</i><b></b><i> if the </i><b></b><i>contained command</i><b></b><i> cannot be found</i></p>

<pre>$ docker run busybox foo; echo $?
# exec: &quot;foo&quot;: executable file not found in $PATH
  docker: Error response from daemon: Contained command not found or does not exist
  127
</pre>

<p><b></b><i>Exit code</i><b></b><i> of </i><b></b><i>contained command</i><b></b><i> otherwise</i></p>

<pre>$ docker run busybox /bin/sh -c 'exit 3' 
# 3
</pre>

  <h2>Running container in read-only mode</h2>
<p>During container image development, containers often need to write to the image content. Installing packages into /usr, for example. In production, applications seldom need to write to the image. Container applications write to volumes if they need to write to file systems at all. Applications can be made more secure by running them in read-only mode using the --read-only switch. This protects the containers image from modification. Read only containers may still need to write temporary data. The best way to handle this is to mount tmpfs directories on /run and /tmp.</p>

<pre># docker run --read-only --tmpfs /run --tmpfs /tmp -i -t fedora /bin/bash
</pre>
 <h2>Exposing log messages from the container to the host's log</h2>
<p>If you want messages that are logged in your container to show up in the host's syslog/journal then you should bind mount the /dev/log directory as follows.</p>

<pre># docker run -v /dev/log:/dev/log -i -t fedora /bin/bash
</pre>

<p>From inside the container you can test this by sending a message to the log.</p>

<pre>(bash)# logger &quot;Hello from my container&quot;
</pre>

<p>Then exit and check the journal.</p>

<pre># exit
# journalctl -b | grep Hello
</pre>

<p>This should list the message sent to logger.</p>
 <h2>Attaching to one or more from STDIN, STDOUT, STDERR</h2>
<p>If you do not specify -a then Docker will attach everything (stdin,stdout,stderr) . You can specify to which of the three standard streams (stdin, stdout, stderr) you'd like to connect instead, as in:</p>

<pre># docker run -a stdin -a stdout -i -t fedora /bin/bash
</pre>
 <h2>Sharing IPC between containers</h2>
<p>Using shm_server.c available here: https://www.cs.cf.ac.uk/Dave/C/node27.html</p>

<p>Testing <b>--ipc=host</b> mode:</p>

<p>Host shows a shared memory segment with 7 pids attached, happens to be from httpd:</p>

<pre> $ sudo ipcs -m
 ------ Shared Memory Segments --------
 key        shmid      owner      perms      bytes      nattch     status      
 0x01128e25 0          root       600        1000       7                       
</pre>

<p>Now run a regular container, and it correctly does NOT see the shared memory segment from the host:</p>

<pre> $ docker run -it shm ipcs -m
 ------ Shared Memory Segments --------
 key        shmid      owner      perms      bytes      nattch     status      
</pre>

<p>Run a container with the new <b>--ipc=host</b> option, and it now sees the shared memory segment from the host httpd:</p>

<pre> $ docker run -it --ipc=host shm ipcs -m
 ------ Shared Memory Segments --------
 key        shmid      owner      perms      bytes      nattch     status      
 0x01128e25 0          root       600        1000       7                   
</pre>

<p>Testing <b>--ipc=container:CONTAINERID</b> mode:</p>

<p>Start a container with a program to create a shared memory segment:</p>

<pre> $ docker run -it shm bash
 $ sudo shm/shm_server &amp;
 $ sudo ipcs -m
 ------ Shared Memory Segments --------
 key        shmid      owner      perms      bytes      nattch     status      
 0x0000162e 0          root       666        27         1                       
</pre>

<p>Create a second container correctly shows no shared memory segment from first container:</p>

<pre> $ docker run shm ipcs -m
 ------ Shared Memory Segments --------
 key        shmid      owner      perms      bytes      nattch     status      
</pre>

<p>Create a 3rd container using the new --ipc=container:CONTAINERID option, now it shows the shared memory segment from the first:</p>

<pre> $ docker run -it --ipc=container:ed735b2264ac shm ipcs -m
 $ sudo ipcs -m
 ------ Shared Memory Segments --------
 key        shmid      owner      perms      bytes      nattch     status      
 0x0000162e 0          root       666        27         1
</pre>
 <h2>Linking Containers</h2> 
<p><b>Note</b>: This section describes linking between containers on the default (bridge) network, also known as &quot;legacy links&quot;. Using <b>--link</b> on user-defined networks uses the DNS-based discovery, which does not add entries to <b>/etc/hosts</b>, and does not set environment variables for discovery.</p>
 
<p>The link feature allows multiple containers to communicate with each other. For example, a container whose Dockerfile has exposed port 80 can be run and named as follows:</p>

<pre># docker run --name=link-test -d -i -t fedora/httpd
</pre>

<p>A second container, in this case called linker, can communicate with the httpd container, named link-test, by running with the <b>--link=:</b></p>

<pre># docker run -t -i --link=link-test:lt --name=linker fedora /bin/bash
</pre>

<p>Now the container linker is linked to container link-test with the alias lt. Running the <b>env</b> command in the linker container shows environment variables <br/> with the LT (alias) context (<b>LT_</b>)</p>

<pre># env
HOSTNAME=668231cb0978
TERM=xterm
LT_PORT_80_TCP=tcp://172.17.0.3:80
LT_PORT_80_TCP_PORT=80
LT_PORT_80_TCP_PROTO=tcp
LT_PORT=tcp://172.17.0.3:80
PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin
PWD=/
LT_NAME=/linker/lt
SHLVL=1
HOME=/
LT_PORT_80_TCP_ADDR=172.17.0.3
_=/usr/bin/env
</pre>

<p>When linking two containers Docker will use the exposed ports of the container to create a secure tunnel for the parent to access.</p>

<p>If a container is connected to the default bridge network and <b>linked</b> with other containers, then the container's <b>/etc/hosts</b> file is updated with the linked container's name.</p>

 
<p><b>Note</b> Since Docker may live update the container's <b>/etc/hosts</b> file, there may be situations when processes inside the container can end up reading an empty or incomplete <b>/etc/hosts</b> file. In most cases, retrying the read again should fix the problem.</p>
  <h2>Mapping Ports for External Usage</h2>
<p>The exposed port of an application can be mapped to a host port using the <b>-p</b> flag. For example, an httpd port 80 can be mapped to the host port 8080 using the following:</p>

<pre># docker run -p 8080:80 -d -i -t fedora/httpd
</pre>
 <h2>Creating and Mounting a Data Volume Container</h2>
<p>Many applications require the sharing of persistent data across several containers. Docker allows you to create a Data Volume Container that other containers can mount from. For example, create a named container that contains directories /var/volume1 and /tmp/volume2. The image will need to contain these directories so a couple of RUN mkdir instructions might be required for you fedora-data image:</p>

<pre># docker run --name=data -v /var/volume1 -v /tmp/volume2 -i -t fedora-data true
# docker run --volumes-from=data --name=fedora-container1 -i -t fedora bash
</pre>

<p>Multiple --volumes-from parameters will bring together multiple data volumes from multiple containers. And it's possible to mount the volumes that came from the DATA container in yet another container via the fedora-container1 intermediary container, allowing to abstract the actual data source from users of that data:</p>

<pre># docker run --volumes-from=fedora-container1 --name=fedora-container2 -i -t fedora bash
</pre>
 <h2>Mounting External Volumes</h2>
<p>To mount a host directory as a container volume, specify the absolute path to the directory and the absolute path for the container directory separated by a colon:</p>

<pre># docker run -v /var/db:/data1 -i -t fedora bash
</pre>

<p>When using SELinux, be aware that the host has no knowledge of container SELinux policy. Therefore, in the above example, if SELinux policy is enforced, the <b>/var/db</b> directory is not writable to the container. A &quot;Permission Denied&quot; message will occur and an avc: message in the host's syslog.</p>

<p>To work around this, at time of writing this man page, the following command needs to be run in order for the proper SELinux policy type label to be attached to the host directory:</p>

<pre># chcon -Rt svirt_sandbox_file_t /var/db
</pre>

<p>Now, writing to the /data1 volume in the container will be allowed and the changes will also be reflected on the host in /var/db.</p>
 <h2>Using alternative security labeling</h2>
<p>You can override the default labeling scheme for each container by specifying the <b>--security-opt</b> flag. For example, you can specify the MCS/MLS level, a requirement for MLS systems. Specifying the level in the following command allows you to share the same content between containers.</p>

<pre># docker run --security-opt label=level:s0:c100,c200 -i -t fedora bash
</pre>

<p>An MLS example might be:</p>

<pre># docker run --security-opt label=level:TopSecret -i -t rhel7 bash
</pre>

<p>To disable the security labeling for this container versus running with the <b>--permissive</b> flag, use the following command:</p>

<pre># docker run --security-opt label=disable -i -t fedora bash
</pre>

<p>If you want a tighter security policy on the processes within a container, you can specify an alternate type for the container. You could run a container that is only allowed to listen on Apache ports by executing the following command:</p>

<pre># docker run --security-opt label=type:svirt_apache_t -i -t centos bash
</pre>

<p>Note:</p>

<p>You would have to write policy defining a <b>svirt_apache_t</b> type.</p>
 <h2>Setting device weight</h2>
<p>If you want to set <b>/dev/sda</b> device weight to <b>200</b>, you can specify the device weight by <b>--blkio-weight-device</b> flag. Use the following command:</p>

<pre># docker run -it --blkio-weight-device &quot;/dev/sda:200&quot; ubuntu
</pre>
 <h2>Specify isolation technology for container (--isolation)</h2>
<p>This option is useful in situations where you are running Docker containers on Microsoft Windows. The <b>--isolation &lt;value&gt;</b> option sets a container's isolation technology. On Linux, the only supported is the <b>default</b> option which uses Linux namespaces. These two commands are equivalent on Linux:</p>

<pre>$ docker run -d busybox top
$ docker run -d --isolation default busybox top
</pre>

<p>On Microsoft Windows, can take any of these values:</p>
<ul> <li><b>default</b>: Use the value specified by the Docker daemon's <b>--exec-opt</b> . If the <b>daemon</b> does not specify an isolation technology, Microsoft Windows uses <b>process</b> as its default value.</li> <li><b>process</b>: Namespace isolation only.</li> <li><b>hyperv</b>: Hyper-V hypervisor partition-based isolation.  </li>
</ul>
<p>In practice, when running on Microsoft Windows without a <b>daemon</b> option set, these two commands are equivalent:</p>

<pre>$ docker run -d --isolation default busybox top
$ docker run -d --isolation process busybox top
</pre>

<p>If you have set the <b>--exec-opt isolation=hyperv</b> option on the Docker <b>daemon</b>, any of these commands also result in <b>hyperv</b> isolation:</p>

<pre>$ docker run -d --isolation default busybox top
$ docker run -d --isolation hyperv busybox top
</pre>
 <h2>Setting Namespaced Kernel Parameters (Sysctls)</h2>
<p>The <b>--sysctl</b> sets namespaced kernel parameters (sysctls) in the container. For example, to turn on IP forwarding in the containers network namespace, run this command:</p>

<pre>$ docker run --sysctl net.ipv4.ip_forward=1 someimage
</pre>

<p>Note:</p>

<p>Not all sysctls are namespaced. Docker does not support changing sysctls inside of a container that also modify the host system. As the kernel evolves we expect to see more sysctls become namespaced.</p>

<p>See the definition of the <b>--sysctl</b> option above for the current list of supported sysctls.</p>

 <h2>HISTORY</h2>
<p>April 2014, Originally compiled by William Henry (whenry at redhat dot com) based on docker.com source material and internal work. June 2014, updated by Sven Dowideit SvenDowideit@home.org.au ⟨mailto:SvenDowideit@home.org.au⟩ July 2014, updated by Sven Dowideit SvenDowideit@home.org.au ⟨mailto:SvenDowideit@home.org.au⟩ November 2015, updated by Sally O'Malley somalley@redhat.com ⟨mailto:somalley@redhat.com⟩</p>
