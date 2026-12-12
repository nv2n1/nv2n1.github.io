---

title: "docker-container-run(1)"
name: "docker-container-run"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-container-run/"
description: "docker-container-run – Run a command in a new container"
---

<p> docker-container-run &#8211; Run a command in a new container </p>
<h2>SYNOPSIS</h2>
<p> <code>docker container run [OPTIONS] IMAGE [COMMAND] [ARG&#8230;]</code> </p>
<h2>DESCRIPTION</h2>
<p> Alias for docker run. </p>
<h2>OPTIONS</h2>
<p> <code>--add-host</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Add a custom host-to-IP mapping (host:ip)</p>
<p> <code>-a</code>, <code>--attach</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Attach to STDIN, STDOUT or STDERR</p>
<p> <code>--blkio-weight</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Block IO (relative weight), between 10 and 1000, or 0 to disable (default 0)</p>
<p> <code>--blkio-weight-device</code>=[] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Block IO weight (relative device weight)</p>
<p> <code>--cap-add</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Add Linux capabilities</p>
<p> <code>--cap-drop</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Drop Linux capabilities</p>
<p> <code>--cgroup-parent</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Optional parent cgroup for the container</p>
<p> <code>--cgroupns</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Cgroup namespace to use (host|private)</p>
<p>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;default-cgroupns-mode option on the daemon&nbsp;(default) </p>
<p> <code>--cidfile</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Write the container ID to the file</p>
<p> <code>--cpu-count</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>CPU count (Windows only)</p>
<p> <code>--cpu-percent</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>CPU percent (Windows only)</p>
<p> <code>--cpu-period</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Limit CPU CFS (Completely Fair Scheduler) period</p>
<p> <code>--cpu-quota</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Limit CPU CFS (Completely Fair Scheduler) quota</p>
<p> <code>--cpu-rt-period</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Limit CPU real-time period in microseconds</p>
<p> <code>--cpu-rt-runtime</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Limit CPU real-time runtime in microseconds</p>
<p> <code>-c</code>, <code>--cpu-shares</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>CPU shares (relative weight)</p>
<p> <code>--cpus</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Number of CPUs</p>
<p> <code>--cpuset-cpus</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>CPUs in which to allow execution (0-3, 0,1)</p>
<p> <code>--cpuset-mems</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>MEMs in which to allow execution (0-3, 0,1)</p>
<p> <code>-d</code>, <code>--detach</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Run container in background and print container ID</p>
<p> <code>--detach-keys</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Override the key sequence for detaching a container</p>
<p> <code>--device</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Add a host device to the container</p>
<p> <code>--device-cgroup-rule</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Add a rule to the cgroup allowed devices list</p>
<p> <code>--device-read-bps</code>=[] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Limit read rate (bytes per second) from a device</p>
<p> <code>--device-read-iops</code>=[] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Limit read rate (IO per second) from a device</p>
<p> <code>--device-write-bps</code>=[] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Limit write rate (bytes per second) to a device</p>
<p> <code>--device-write-iops</code>=[] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Limit write rate (IO per second) to a device</p>
<p> <code>--disable-content-trust</code>[=true] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Skip image verification</p>
<p> <code>--dns</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Set custom DNS servers</p>
<p> <code>--dns-option</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Set DNS options</p>
<p> <code>--dns-search</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Set custom DNS search domains</p>
<p> <code>--domainname</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Container NIS domain name</p>
<p> <code>--entrypoint</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Overwrite the default ENTRYPOINT of the image</p>
<p> <code>-e</code>, <code>--env</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Set environment variables</p>
<p> <code>--env-file</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Read in a file of environment variables</p>
<p> <code>--expose</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Expose a port or a range of ports</p>
<p> <code>--gpus</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>GPU devices to add to the container (&#8216;all&#8217; to pass all GPUs)</p>
<p> <code>--group-add</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Add additional groups to join</p>
<p> <code>--health-cmd</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Command to run to check health</p>
<p> <code>--health-interval</code>=0s <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Time between running the check (ms|s|m|h) (default 0s)</p>
<p> <code>--health-retries</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Consecutive failures needed to report unhealthy</p>
<p> <code>--health-start-period</code>=0s <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Start period for the container to initialize before starting health-retries countdown (ms|s|m|h) (default 0s)</p>
<p> <code>--health-timeout</code>=0s <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Maximum time to allow one check to run (ms|s|m|h) (default 0s)</p>
<p> <code>--help</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Print usage</p>
<p> <code>-h</code>, <code>--hostname</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Container host name</p>
<p> <code>--init</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Run an init inside the container that forwards signals and reaps processes</p>
<p> <code>-i</code>, <code>--interactive</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Keep STDIN open even if not attached</p>
<p> <code>--io-maxbandwidth</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Maximum IO bandwidth limit for the system drive (Windows only)</p>
<p> <code>--io-maxiops</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Maximum IOps limit for the system drive (Windows only)</p>
<p> <code>--ip</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>IPv4 address (e.g., 172.30.100.104)</p>
<p> <code>--ip6</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>IPv6 address (e.g., 2001:db8::33)</p>
<p> <code>--ipc</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>IPC mode to use</p>
<p> <code>--isolation</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Container isolation technology</p>
<p> <code>--kernel-memory</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Kernel memory limit</p>
<p> <code>-l</code>, <code>--label</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Set meta data on a container</p>
<p> <code>--label-file</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Read in a line delimited file of labels</p>
<p> <code>--link</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Add link to another container</p>
<p> <code>--link-local-ip</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Container IPv4/IPv6 link-local addresses</p>
<p> <code>--log-driver</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Logging driver for the container</p>
<p> <code>--log-opt</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Log driver options</p>
<p> <code>--mac-address</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Container MAC address (e.g., 92:d0:c6:0a:29:33)</p>
<p> <code>-m</code>, <code>--memory</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Memory limit</p>
<p> <code>--memory-reservation</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Memory soft limit</p>
<p> <code>--memory-swap</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Swap limit equal to memory plus swap: &#8216;-1&#8217; to enable unlimited swap</p>
<p> <code>--memory-swappiness</code>=-1 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Tune container memory swappiness (0 to 100)</p>
<p> <code>--mount</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Attach a filesystem mount to the container</p>
<p> <code>--name</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Assign a name to the container</p>
<p> <code>--network</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Connect a container to a network</p>
<p> <code>--network-alias</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Add network-scoped alias for the container</p>
<p> <code>--no-healthcheck</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Disable any container-specified HEALTHCHECK</p>
<p> <code>--oom-kill-disable</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Disable OOM Killer</p>
<p> <code>--oom-score-adj</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Tune host&#8217;s OOM preferences (-1000 to 1000)</p>
<p> <code>--pid</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>PID namespace to use</p>
<p> <code>--pids-limit</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Tune container pids limit (set -1 for unlimited)</p>
<p> <code>--platform</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Set platform if server is multi-platform capable</p>
<p> <code>--privileged</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Give extended privileges to this container</p>
<p> <code>-p</code>, <code>--publish</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Publish a container&#8217;s port(s) to the host</p>
<p> <code>-P</code>, <code>--publish-all</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Publish all exposed ports to random ports</p>
<p> <code>--pull</code>=&quot;missing&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Pull image before running (&quot;always&quot;|&quot;missing&quot;|&quot;never&quot;)</p>
<p> <code>--read-only</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Mount the container&#8217;s root filesystem as read only</p>
<p> <code>--restart</code>=&quot;no&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Restart policy to apply when a container exits</p>
<p> <code>--rm</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Automatically remove the container when it exits</p>
<p> <code>--runtime</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Runtime to use for this container</p>
<p> <code>--security-opt</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Security Options</p>
<p> <code>--shm-size</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Size of /dev/shm</p>
<p> <code>--sig-proxy</code>[=true] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Proxy received signals to the process</p>
<p> <code>--stop-signal</code>=&quot;SIGTERM&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Signal to stop a container</p>
<p> <code>--stop-timeout</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Timeout (in seconds) to stop a container</p>
<p> <code>--storage-opt</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Storage driver options for the container</p>
<p> <code>--sysctl</code>=map[] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Sysctl options</p>
<p> <code>--tmpfs</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Mount a tmpfs directory</p>
<p> <code>-t</code>, <code>--tty</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Allocate a pseudo-TTY</p>
<p> <code>--ulimit</code>=[] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Ulimit options</p>
<p> <code>-u</code>, <code>--user</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Username or UID (format: [:])</p>
<p> <code>--userns</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>User namespace to use</p>
<p> <code>--uts</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>UTS namespace to use</p>
<p> <code>-v</code>, <code>--volume</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Bind mount a volume</p>
<p> <code>--volume-driver</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Optional volume driver for the container</p>
<p> <code>--volumes-from</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Mount volumes from the specified container(s)</p>
<p> <code>-w</code>, <code>--workdir</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Working directory inside the container</p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-docker-container/">docker-container</a>(1)</code> </p>
