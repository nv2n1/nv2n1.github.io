---
title: "singularity-instance-run(1)"
name: "singularity-instance-run"
section: "1"
letter: "s"
url: "/docs/linux/man/1-singularity-instance-run/"
description: "apptainer-instance-run – Run a named instance of the given container image"
---

<p>apptainer-instance-run – Run a named instance of the given container image</p>

 <h2>SYNOPSIS</h2>
<pre><code>apptainer instance run [start options...] [runscript args...]</code></pre><h2>DESCRIPTION</h2>
<p>The instance run command allows you to create a new named instance from an <br/> existing container image that will begin running in the background. If a <br/> runscript is defined in the container metadata the commands in that script <br/> will be executed with the instance run command as well. You can optionally <br/> pass arguments to runscript.</p>

<p>NOTE: This command was added to Apptainer significantly later than the other <br/> action commands and will not work with older containers. In that case, you may <br/> need to rebuild the container.</p>

<p>apptainer instance run accepts the following container formats</p>

<p>*.sif Singularity Image Format (SIF). Native to Singularity <br/> (3.0+) and Apptainer (v1.0.0+)</p>

<p>*.sqsh SquashFS format. Native to Singularity 2.4+</p>

<p>*.img ext3 format. Native to Singularity versions &lt; 2.4.</p>

<p>directory/ sandbox format. Directory containing a valid root file <br/> system and optionally Apptainer meta-data.</p>

<p>instance://* A local running instance of a container. (See the instance <br/> command group.)</p>

<p>library://* A SIF container hosted on a Library (no default)</p>

<p>docker://* A Docker/OCI container hosted on Docker Hub or another <br/> OCI registry.</p>

<p>shub://* A container hosted on Singularity Hub.</p>

<p>oras://* A SIF container hosted on an OCI registry that supports <br/> the OCI Registry As Storage (ORAS) specification.</p>

 <h2>OPTIONS</h2>
<p><b>--add-caps</b>=&quot;&quot; 	a comma separated capability list to add</p>

<p><b>--allow-setuid</b>[=false] 	allow setuid binaries in container (root only)</p>

<p><b>--app</b>=&quot;&quot; 	set an application to run inside a container</p>

<p><b>--apply-cgroups</b>=&quot;&quot; 	apply cgroups from file for container processes (root only)</p>

<p><b>--authfile</b>=&quot;&quot; 	Docker-style authentication file to use for writing/reading OCI registry credentials</p>

<p><b>-B</b>, <b>--bind</b>=[] 	a user-bind path specification. spec has the format src[:dest[:opts]], where src and dest are outside and inside paths. If dest is not given, it is set equal to src. Mount options ('opts') may be specified as 'ro' (read-only) or 'rw' (read/write, which is the default). Multiple bind paths can be given by a comma separated list.</p>

<p><b>--blkio-weight</b>=0 	Block IO relative weight in range 10-1000, 0 to disable</p>

<p><b>--blkio-weight-device</b>=[] 	Device specific block IO relative weight</p>

<p><b>--boot</b>[=false] 	execute /sbin/init to boot container (root only)</p>

<p><b>-e</b>, <b>--cleanenv</b>[=false] 	clean environment before running container</p>

<p><b>--compat</b>[=false] 	apply settings for increased OCI/Docker compatibility. Infers --containall, --no-init, --no-umask, --no-eval, --writable-tmpfs.</p>

<p><b>-c</b>, <b>--contain</b>[=false] 	use minimal /dev and empty other directories (e.g. /tmp and $HOME) instead of sharing filesystems from your host</p>

<p><b>-C</b>, <b>--containall</b>[=false] 	contain not only file systems, but also PID, IPC, and environment</p>

<p><b>--cpu-shares</b>=-1 	CPU shares for container</p>

<p><b>--cpus</b>=&quot;&quot; 	Number of CPUs available to container</p>

<p><b>--cpuset-cpus</b>=&quot;&quot; 	List of host CPUs available to container</p>

<p><b>--cpuset-mems</b>=&quot;&quot; 	List of host memory nodes available to container</p>

<p><b>--disable-cache</b>[=false] 	do not use or create cache</p>

<p><b>--dmtcp-launch</b>=&quot;&quot; 	checkpoint for dmtcp to save container process state to (experimental)</p>

<p><b>--dmtcp-restart</b>=&quot;&quot; 	checkpoint for dmtcp to use to restart container process (experimental)</p>

<p><b>--dns</b>=&quot;&quot; 	list of DNS server separated by commas to add in resolv.conf</p>

<p><b>--docker-host</b>=&quot;&quot; 	specify a custom Docker daemon host</p>

<p><b>--docker-login</b>[=false] 	login to a Docker Repository interactively</p>

<p><b>--drop-caps</b>=&quot;&quot; 	a comma separated capability list to drop</p>

<p><b>--env</b>=[] 	pass environment variable to contained process</p>

<p><b>--env-file</b>=[] 	pass environment variables from file to contained process</p>

<p><b>-f</b>, <b>--fakeroot</b>[=false] 	run container with the appearance of running as root</p>

<p><b>--fusemount</b>=[] 	A FUSE filesystem mount specification of the form ': ' - where is 'container' or 'host', specifying where the mount will be performed ('container-daemon' or 'host-daemon' will run the FUSE process detached). is the path to the FUSE executable, plus options for the mount. is the location in the container to which the FUSE mount will be attached. E.g. 'container:sshfs 10.0.0.1:/ /sshfs'. Implies --pid.</p>

<p><b>-h</b>, <b>--help</b>[=false] 	help for run</p>

<p><b>-H</b>, <b>--home</b>=&quot;/home/buildd&quot; 	a home directory specification. spec can either be a src path or src:dest pair. src is the source path of the home directory outside the container and dest overrides the home directory within the container.</p>

<p><b>--hostname</b>=&quot;&quot; 	set container hostname</p>

<p><b>-i</b>, <b>--ipc</b>[=false] 	run container in a new IPC namespace</p>

<p><b>--keep-privs</b>[=false] 	let root user keep privileges in container (root only)</p>

<p><b>--memory</b>=&quot;&quot; 	Memory limit in bytes</p>

<p><b>--memory-reservation</b>=&quot;&quot; 	Memory soft limit in bytes</p>

<p><b>--memory-swap</b>=&quot;&quot; 	Swap limit, use -1 for unlimited swap</p>

<p><b>--mount</b>=[] 	a mount specification e.g. 'type=bind,source=/opt,destination=/hostopt'.</p>

<p><b>-n</b>, <b>--net</b>[=false] 	run container in a new network namespace (sets up a bridge network interface by default)</p>

<p><b>--netns-path</b>=&quot;&quot; 	join the network namespace at the specified path (as root, or if permitted in apptainer.conf)</p>

<p><b>--network</b>=&quot;&quot; 	specify desired network type separated by commas, each network will bring up a dedicated interface inside container</p>

<p><b>--network-args</b>=[] 	specify network arguments to pass to CNI plugins</p>

<p><b>--no-eval</b>[=false] 	do not shell evaluate env vars or OCI container CMD/ENTRYPOINT/ARGS</p>

<p><b>--no-home</b>[=false] 	do NOT mount users home directory if /home is not the current working directory</p>

<p><b>--no-https</b>[=false] 	use http instead of https for docker:// oras:// and library:///... URIs</p>

<p><b>--no-init</b>[=false] 	do NOT start shim process with --pid</p>

<p><b>--no-mount</b>=[] 	disable one or more 'mount xxx' options set in apptainer.conf and/or specify absolute destination path to disable a bind path entry, or 'bind-paths' to disable all bind path entries.</p>

<p><b>--no-privs</b>[=false] 	drop all privileges from root user in container)</p>

<p><b>--no-umask</b>[=false] 	do not propagate umask to the container, set default 0022 umask</p>

<p><b>--nv</b>[=false] 	enable Nvidia support</p>

<p><b>--nvccli</b>[=false] 	use nvidia-container-cli for GPU setup (experimental)</p>

<p><b>--oom-kill-disable</b>[=false] 	Disable OOM killer</p>

<p><b>-o</b>, <b>--overlay</b>=[] 	use an overlayFS image for persistent data storage or as read-only layer of container</p>

<p><b>--passphrase</b>[=false] 	prompt for an encryption passphrase</p>

<p><b>--pem-path</b>=&quot;&quot; 	enter an path to a PEM formatted RSA key for an encrypted container</p>

<p><b>--pid-file</b>=&quot;&quot; 	write instance PID to the file with the given name</p>

<p><b>--pids-limit</b>=0 	Limit number of container PIDs, use -1 for unlimited</p>

<p><b>--rocm</b>[=false] 	enable experimental Rocm support</p>

<p><b>--runscript-timeout</b>=&quot;&quot; 	set the timeout duration for runscript (default 1m)</p>

<p><b>-S</b>, <b>--scratch</b>=[] 	include a scratch directory within the container that is linked to a temporary dir (use -W to force location)</p>

<p><b>--security</b>=[] 	enable security features (SELinux, Apparmor, Seccomp)</p>

<p><b>--unsquash</b>[=false] 	Convert SIF file to temporary sandbox before running</p>

<p><b>-u</b>, <b>--userns</b>[=false] 	run container in a new user namespace</p>

<p><b>--uts</b>[=false] 	run container in a new UTS namespace</p>

<p><b>-W</b>, <b>--workdir</b>=&quot;&quot; 	working directory to be used for /tmp, /var/tmp and $HOME (if -c/--contain was also used)</p>

<p><b>-w</b>, <b>--writable</b>[=false] 	by default all Apptainer containers are available as read only. This option makes the file system accessible as read/write.</p>

<p><b>--writable-tmpfs</b>[=false] 	makes the file system accessible as read-write with non persistent data (with overlay support only)</p>

 <h2>EXAMPLE</h2>
<pre>  $ apptainer instance run /tmp/my-sql.sif mysql
  $ apptainer shell instance://mysql
  Apptainer my-sql.sif&gt; pwd
  /home/mibauer/mysql
  Apptainer my-sql.sif&gt; ps
  PID TTY          TIME CMD
    1 pts/0    00:00:00 appinit
    2 pts/0    00:00:00 bash
    3 pts/0    00:00:00 ps
  Apptainer my-sql.sif&gt;
  $ apptainer instance stop /tmp/my-sql.sif mysql
  Stopping /tmp/my-sql.sif mysql
</pre>

 <h2>SEE ALSO</h2>
<p><b>apptainer-instance(1)</b></p>

 <h2>HISTORY</h2>
<p>28-Aug-2026 Auto generated by spf13/cobra</p>
