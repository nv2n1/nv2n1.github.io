---

title: "docker-container-run(1)"
name: "docker-container-run"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-container-run/"
description: "docker-container-run – Create and run a new container from an image"
---

<p>docker-container-run – Create and run a new container from an image</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker container run [OPTIONS] IMAGE [COMMAND] [ARG...]</code></pre><h2>DESCRIPTION</h2>
<p>Alias for <b>docker run</b>.</p>

 <h2>OPTIONS</h2>
<p><b>--add-host</b>= 	Add a custom host-to-IP mapping (host:ip)</p>

<p><b>--annotation</b>=map[] 	Add an annotation to the container (passed through to the OCI runtime)</p>

<p><b>-a</b>, <b>--attach</b>= 	Attach to STDIN, STDOUT or STDERR</p>

<p><b>--blkio-weight</b>=0 	Block IO (relative weight), between 10 and 1000, or 0 to disable (default 0)</p>

<p><b>--blkio-weight-device</b>=[] 	Block IO weight (relative device weight)</p>

<p><b>--cap-add</b>= 	Add Linux capabilities</p>

<p><b>--cap-drop</b>= 	Drop Linux capabilities</p>

<p><b>--cgroup-parent</b>=&quot;&quot; 	Optional parent cgroup for the container</p>

<p><b>--cgroupns</b>=&quot;&quot; 	Cgroup namespace to use (host|private) 'host': Run the container in the Docker host's cgroup namespace 'private': Run the container in its own private cgroup namespace '': Use the cgroup namespace as configured by the <br/> default-cgroupns-mode option on the daemon (default)</p>

<p><b>--cidfile</b>=&quot;&quot; 	Write the container ID to the file</p>

<p><b>--cpu-count</b>=0 	CPU count (Windows only)</p>

<p><b>--cpu-percent</b>=0 	CPU percent (Windows only)</p>

<p><b>--cpu-period</b>=0 	Limit CPU CFS (Completely Fair Scheduler) period</p>

<p><b>--cpu-quota</b>=0 	Limit CPU CFS (Completely Fair Scheduler) quota</p>

<p><b>--cpu-rt-period</b>=0 	Limit CPU real-time period in microseconds</p>

<p><b>--cpu-rt-runtime</b>=0 	Limit CPU real-time runtime in microseconds</p>

<p><b>-c</b>, <b>--cpu-shares</b>=0 	CPU shares (relative weight)</p>

<p><b>--cpus</b>= 	Number of CPUs</p>

<p><b>--cpuset-cpus</b>=&quot;&quot; 	CPUs in which to allow execution (0-3, 0,1)</p>

<p><b>--cpuset-mems</b>=&quot;&quot; 	MEMs in which to allow execution (0-3, 0,1)</p>

<p><b>-d</b>, <b>--detach</b>[=false] 	Run container in background and print container ID</p>

<p><b>--detach-keys</b>=&quot;&quot; 	Override the key sequence for detaching a container</p>

<p><b>--device</b>= 	Add a host device to the container</p>

<p><b>--device-cgroup-rule</b>= 	Add a rule to the cgroup allowed devices list</p>

<p><b>--device-read-bps</b>=[] 	Limit read rate (bytes per second) from a device</p>

<p><b>--device-read-iops</b>=[] 	Limit read rate (IO per second) from a device</p>

<p><b>--device-write-bps</b>=[] 	Limit write rate (bytes per second) to a device</p>

<p><b>--device-write-iops</b>=[] 	Limit write rate (IO per second) to a device</p>

<p><b>--dns</b>= 	Set custom DNS servers</p>

<p><b>--dns-option</b>= 	Set DNS options</p>

<p><b>--dns-search</b>= 	Set custom DNS search domains</p>

<p><b>--domainname</b>=&quot;&quot; 	Container NIS domain name</p>

<p><b>--entrypoint</b>=&quot;&quot; 	Overwrite the default ENTRYPOINT of the image</p>

<p><b>-e</b>, <b>--env</b>= 	Set environment variables</p>

<p><b>--env-file</b>= 	Read in a file of environment variables</p>

<p><b>--expose</b>= 	Expose a port or a range of ports</p>

<p><b>--gpus</b>= 	GPU devices to add to the container ('all' to pass all GPUs)</p>

<p><b>--group-add</b>= 	Add additional groups to join</p>

<p><b>--health-cmd</b>=&quot;&quot; 	Command to run to check health</p>

<p><b>--health-interval</b>=0s 	Time between running the check (ms|s|m|h) (default 0s)</p>

<p><b>--health-retries</b>=0 	Consecutive failures needed to report unhealthy</p>

<p><b>--health-start-interval</b>=0s 	Time between running the check during the start period (ms|s|m|h) (default 0s)</p>

<p><b>--health-start-period</b>=0s 	Start period for the container to initialize before starting health-retries countdown (ms|s|m|h) (default 0s)</p>

<p><b>--health-timeout</b>=0s 	Maximum time to allow one check to run (ms|s|m|h) (default 0s)</p>

<p><b>--help</b>[=false] 	Print usage</p>

<p><b>-h</b>, <b>--hostname</b>=&quot;&quot; 	Container host name</p>

<p><b>--init</b>[=false] 	Run an init inside the container that forwards signals and reaps processes</p>

<p><b>-i</b>, <b>--interactive</b>[=false] 	Keep STDIN open even if not attached</p>

<p><b>--io-maxbandwidth</b>=0 	Maximum IO bandwidth limit for the system drive (Windows only)</p>

<p><b>--io-maxiops</b>=0 	Maximum IOps limit for the system drive (Windows only)</p>

<p><b>--ip</b>= 	IPv4 address (e.g., 172.30.100.104)</p>

<p><b>--ip6</b>= 	IPv6 address (e.g., 2001:db8::33)</p>

<p><b>--ipc</b>=&quot;&quot; 	IPC mode to use</p>

<p><b>--isolation</b>=&quot;&quot; 	Container isolation technology</p>

<p><b>-l</b>, <b>--label</b>= 	Set meta data on a container</p>

<p><b>--label-file</b>= 	Read in a line delimited file of labels</p>

<p><b>--link</b>= 	Add link to another container</p>

<p><b>--link-local-ip</b>= 	Container IPv4/IPv6 link-local addresses</p>

<p><b>--log-driver</b>=&quot;&quot; 	Logging driver for the container</p>

<p><b>--log-opt</b>= 	Log driver options</p>

<p><b>--mac-address</b>=&quot;&quot; 	Container MAC address (e.g., 92:d0:c6:0a:29:33)</p>

<p><b>-m</b>, <b>--memory</b>=0 	Memory limit</p>

<p><b>--memory-reservation</b>=0 	Memory soft limit</p>

<p><b>--memory-swap</b>=0 	Swap limit equal to memory plus swap: '-1' to enable unlimited swap</p>

<p><b>--memory-swappiness</b>=-1 	Tune container memory swappiness (0 to 100)</p>

<p><b>--mount</b>= 	Attach a filesystem mount to the container</p>

<p><b>--name</b>=&quot;&quot; 	Assign a name to the container</p>

<p><b>--network</b>= 	Connect a container to a network</p>

<p><b>--network-alias</b>= 	Add network-scoped alias for the container</p>

<p><b>--no-healthcheck</b>[=false] 	Disable any container-specified HEALTHCHECK</p>

<p><b>--oom-kill-disable</b>[=false] 	Disable OOM Killer</p>

<p><b>--oom-score-adj</b>=0 	Tune host's OOM preferences (-1000 to 1000)</p>

<p><b>--pid</b>=&quot;&quot; 	PID namespace to use</p>

<p><b>--pids-limit</b>=0 	Tune container pids limit (set -1 for unlimited)</p>

<p><b>--platform</b>=&quot;&quot; 	Set platform if server is multi-platform capable</p>

<p><b>--privileged</b>[=false] 	Give extended privileges to this container</p>

<p><b>-p</b>, <b>--publish</b>= 	Publish a container's port(s) to the host</p>

<p><b>-P</b>, <b>--publish-all</b>[=false] 	Publish all exposed ports to random ports</p>

<p><b>--pull</b>=&quot;missing&quot; 	Pull image before running (&quot;always&quot;, &quot;missing&quot;, &quot;never&quot;)</p>

<p><b>-q</b>, <b>--quiet</b>[=false] 	Suppress the pull output</p>

<p><b>--read-only</b>[=false] 	Mount the container's root filesystem as read only</p>

<p><b>--restart</b>=&quot;no&quot; 	Restart policy to apply when a container exits</p>

<p><b>--rm</b>[=false] 	Automatically remove the container and its associated anonymous volumes when it exits</p>

<p><b>--runtime</b>=&quot;&quot; 	Runtime to use for this container</p>

<p><b>--security-opt</b>= 	Security Options</p>

<p><b>--shm-size</b>=0 	Size of /dev/shm</p>

<p><b>--sig-proxy</b>[=true] 	Proxy received signals to the process</p>

<p><b>--stop-signal</b>=&quot;&quot; 	Signal to stop the container</p>

<p><b>--stop-timeout</b>=0 	Timeout (in seconds) to stop a container</p>

<p><b>--storage-opt</b>= 	Storage driver options for the container</p>

<p><b>--sysctl</b>=map[] 	Sysctl options</p>

<p><b>--tmpfs</b>= 	Mount a tmpfs directory</p>

<p><b>-t</b>, <b>--tty</b>[=false] 	Allocate a pseudo-TTY</p>

<p><b>--ulimit</b>=[] 	Ulimit options</p>

<p><b>--use-api-socket</b>[=false] 	Bind mount Docker API socket and required auth</p>

<p><b>-u</b>, <b>--user</b>=&quot;&quot; 	Username or UID (format: [:])</p>

<p><b>--userns</b>=&quot;&quot; 	User namespace to use</p>

<p><b>--uts</b>=&quot;&quot; 	UTS namespace to use</p>

<p><b>-v</b>, <b>--volume</b>= 	Bind mount a volume</p>

<p><b>--volume-driver</b>=&quot;&quot; 	Optional volume driver for the container</p>

<p><b>--volumes-from</b>= 	Mount volumes from the specified container(s)</p>

<p><b>-w</b>, <b>--workdir</b>=&quot;&quot; 	Working directory inside the container</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker-container/">docker-container</a>(1)</b></p>
