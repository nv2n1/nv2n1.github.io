---
title: "run-singularity.apptainer(1)"
name: "run-singularity-apptainer"
section: "1"
letter: "r"
url: "/docs/linux/man/1-run-singularity-apptainer/"
description: "run-singularity.apptainer – launch a Singularity container with a runscript"
---

<p>run-singularity.apptainer – launch a Singularity container with a runscript</p> <h2>DESCRIPTION</h2>
<p>Run the user-defined default command within a container</p> <h3>Usage:</h3>
<dl> 
 
<dd>apptainer run [run options...] &lt;container&gt; [args...]</dd>
</dl> <h3>Description:</h3>
<dl> 
 
<dd>This command will launch an Apptainer container and execute a runscript if one is defined for that container. The runscript is a metadata file within the container that contains shell commands. If the file is present (and executable) then this command will execute that file within the container automatically. All arguments following the container name will be passed directly to the runscript.</dd> 
 
<dd>apptainer run accepts the following container formats:</dd>
</dl>
<dl> 
<dt>*.sif</dt> 
<dd>Singularity Image Format (SIF). Native to Singularity (3.0+) and Apptainer (v1.0.0+)</dd> 
<dt>*.sqsh</dt> 
<dd>SquashFS format. Native to Singularity 2.4+</dd> 
<dt>*.img</dt> 
<dd>ext3 format. Native to Singularity versions &lt; 2.4.</dd> 
<dt>directory/</dt> 
<dd>sandbox format. Directory containing a valid root file system and optionally Apptainer meta-data.</dd> 
<dt>instance://*</dt> 
<dd>A local running instance of a container. (See the instance command group.)</dd> 
<dt>library://*</dt> 
<dd>A SIF container hosted on a Library (no default)</dd> 
<dt>docker://*</dt> 
<dd>A Docker/OCI container hosted on Docker Hub or another OCI registry.</dd> 
<dt>shub://*</dt> 
<dd>A container hosted on Singularity Hub.</dd> 
<dt>oras://*</dt> 
<dd>A SIF container hosted on an OCI registry that supports the OCI Registry As Storage (ORAS) specification.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--add-caps</b> string</dt> 
<dd>a comma separated capability list to add</dd> 
<dt><b>--allow-setuid</b></dt> 
<dd>allow setuid binaries in container (root only)</dd> 
<dt><b>--app</b> string</dt> 
<dd>set an application to run inside a container</dd> 
<dt><b>--apply-cgroups</b> string</dt> 
<dd>apply cgroups from file for container processes (root only)</dd> 
<dt><b>--authfile</b> string</dt> 
<dd>Docker-style authentication file to use for writing/reading OCI registry credentials</dd> 
<dt><b>-B</b>, <b>--bind</b> stringArray</dt> 
<dd>a user-bind path specification. spec has the format src[:dest[:opts]], where src and dest are outside and inside paths. If dest is not given, it is set equal to src. Mount options ('opts') may be specified as 'ro' (read-only) or 'rw' (read/write, which is the default). Multiple bind paths can be given by a comma separated list.</dd> 
<dt><b>--blkio-weight</b> int</dt> 
<dd>Block IO relative weight in range 10-1000, 0 to disable</dd> 
<dt><b>--blkio-weight-device</b> strings</dt> 
<dd>Device specific block IO relative weight</dd> 
<dt><b>-e</b>, <b>--cleanenv</b></dt> 
<dd>clean environment before running container</dd> 
<dt><b>--compat</b></dt> 
<dd>apply settings for increased OCI/Docker compatibility. Infers <b>--containall</b>, <b>--no-init</b>, <b>--no-umask</b>, <b>--no-eval</b>, <b>--writable-tmpfs</b>.</dd> 
<dt><b>-c</b>, <b>--contain</b></dt> 
<dd>use minimal <i>/dev</i> and empty other directories (e.g. <i>/tmp</i> and $HOME) instead of sharing filesystems from your host</dd> 
<dt><b>-C</b>, <b>--containall</b></dt> 
<dd>contain not only file systems, but also PID, IPC, and environment</dd> 
<dt><b>--cpu-shares</b> int</dt> 
<dd>CPU shares for container (default <b>-1</b>)</dd> 
<dt><b>--cpus</b> string</dt> 
<dd>Number of CPUs available to container</dd> 
<dt><b>--cpuset-cpus</b> string</dt> 
<dd>List of host CPUs available to container</dd> 
<dt><b>--cpuset-mems</b> string</dt> 
<dd>List of host memory nodes available to container</dd> 
<dt><b>--cwd</b> string</dt> 
<dd>initial working directory for payload process inside the container (synonym for <b>--pwd</b>)</dd> 
<dt><b>--disable-cache</b></dt> 
<dd>do not use or create cache</dd> 
<dt><b>--dns</b> string</dt> 
<dd>list of DNS server separated by commas to add in resolv.conf</dd> 
<dt><b>--docker-host</b> string</dt> 
<dd>specify a custom Docker daemon host</dd> 
<dt><b>--docker-login</b></dt> 
<dd>login to a Docker Repository interactively</dd> 
<dt><b>--drop-caps</b> string</dt> 
<dd>a comma separated capability list to drop</dd> 
<dt><b>--env</b> stringToString</dt> 
<dd>pass environment variable to contained process (default [])</dd> 
<dt><b>--env-file</b> strings</dt> 
<dd>pass environment variables from file to contained process</dd> 
<dt><b>-f</b>, <b>--fakeroot</b></dt> 
<dd>run container with the appearance of running as root</dd> 
<dt><b>--fusemount</b> strings</dt> 
<dd>A FUSE filesystem mount specification of the form '&lt;type&gt;:&lt;fuse command&gt; &lt;mountpoint&gt;' - where &lt;type&gt; is 'container' or 'host', specifying where the mount will be performed ('container-daemon' or 'host-daemon' will run the FUSE process detached). &lt;fuse command&gt; is the path to the FUSE executable, plus options for the mount. &lt;mountpoint&gt; is the location in the container to which the FUSE mount will be attached. E.g. 'container:sshfs 10.0.0.1:/ /sshfs'. Implies <b>--pid</b>.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>help for run</dd> 
<dt><b>-H</b>, <b>--home</b> string</dt> 
<dd>a home directory specification. spec can either be a src path or src:dest pair. src is the source path of the home directory outside the container and dest overrides the home directory within the container. (default &quot;/home/buildd&quot;)</dd> 
<dt><b>--hostname</b> string</dt> 
<dd>set container hostname</dd> 
<dt><b>-i</b>, <b>--ipc</b></dt> 
<dd>run container in a new IPC namespace</dd> 
<dt><b>--keep-privs</b></dt> 
<dd>let root user keep privileges in container (root only)</dd> 
<dt><b>--memory</b> string</dt> 
<dd>Memory limit in bytes</dd> 
<dt><b>--memory-reservation</b> string</dt> 
<dd>Memory soft limit in bytes</dd> 
<dt><b>--memory-swap</b> string</dt> 
<dd>Swap limit, use <b>-1</b> for unlimited swap</dd> 
<dt><b>--mount</b> stringArray</dt> 
<dd>a mount specification e.g. 'type=bind,source=/opt,destination=/hostopt'.</dd> 
<dt><b>-n</b>, <b>--net</b></dt> 
<dd>run container in a new network namespace (sets up a bridge network interface by default)</dd> 
<dt><b>--netns-path</b> string</dt> 
<dd>join the network namespace at the specified path (as root, or if permitted in apptainer.conf)</dd> 
<dt><b>--network</b> string</dt> 
<dd>specify desired network type separated by commas, each network will bring up a dedicated interface inside container</dd> 
<dt><b>--network-args</b> strings</dt> 
<dd>specify network arguments to pass to CNI plugins</dd> 
<dt><b>--no-eval</b></dt> 
<dd>do not shell evaluate env vars or OCI container CMD/ENTRYPOINT/ARGS</dd> 
<dt><b>--no-home</b></dt> 
<dd>do NOT mount users home directory if <i>/home</i> is not the current working directory</dd> 
<dt><b>--no-https</b></dt> 
<dd>use http instead of https for docker:// oras:// and library://&lt;hostname&gt;/... URIs</dd> 
<dt><b>--no-init</b></dt> 
<dd>do NOT start shim process with <b>--pid</b></dd> 
<dt><b>--no-mount</b> strings</dt> 
<dd>disable one or more 'mount xxx' options set in apptainer.conf and/or specify absolute destination path to disable a bind path entry, or 'bind-paths' to disable all bind path entries.</dd> 
<dt><b>--no-pid</b></dt> 
<dd>do not run container in a new PID namespace</dd> 
<dt><b>--no-privs</b></dt> 
<dd>drop all privileges from root user in container)</dd> 
<dt><b>--no-umask</b></dt> 
<dd>do not propagate umask to the container, set default 0022 umask</dd> 
<dt><b>--nv</b></dt> 
<dd>enable Nvidia support</dd> 
<dt><b>--nvccli</b></dt> 
<dd>use nvidia-container-cli for GPU setup (experimental)</dd> 
<dt><b>--oom-kill-disable</b></dt> 
<dd>Disable OOM killer</dd> 
<dt><b>-o</b>, <b>--overlay</b> strings</dt> 
<dd>use an overlayFS image for persistent data storage or as read-only layer of container</dd> 
<dt><b>--passphrase</b></dt> 
<dd>prompt for an encryption passphrase</dd> 
<dt><b>--pem-path</b> string</dt> 
<dd>enter an path to a PEM formatted RSA key for an encrypted container</dd> 
<dt><b>-p</b>, <b>--pid</b></dt> 
<dd>run container in a new PID namespace</dd> 
<dt><b>--pids-limit</b> int</dt> 
<dd>Limit number of container PIDs, use <b>-1</b> for unlimited</dd> 
<dt><b>--rocm</b></dt> 
<dd>enable experimental Rocm support</dd> 
<dt><b>--runscript-timeout</b> string</dt> 
<dd>set the timeout duration for runscript (default 1m)</dd> 
<dt><b>-S</b>, <b>--scratch</b> strings</dt> 
<dd>include a scratch directory within the container that is linked to a temporary dir (use <b>-W</b> to force location)</dd> 
<dt><b>--security</b> strings</dt> 
<dd>enable security features (SELinux, Apparmor, Seccomp)</dd> 
<dt><b>--sharens</b></dt> 
<dd>share the namespace and image with other containers launched from the same parent process</dd> 
<dt><b>--unsquash</b></dt> 
<dd>Convert SIF file to temporary sandbox before running</dd> 
<dt><b>-u</b>, <b>--userns</b></dt> 
<dd>run container in a new user namespace</dd> 
<dt><b>--uts</b></dt> 
<dd>run container in a new UTS namespace</dd> 
<dt><b>-W</b>, <b>--workdir</b> string</dt> 
<dd>working directory to be used for <i>/tmp</i>, <i>/var/tmp</i> and $HOME (if <b>-c</b>/--contain was also used)</dd> 
<dt><b>-w</b>, <b>--writable</b></dt> 
<dd>by default all Apptainer containers are available as read only. This option makes the file system accessible as read/write.</dd> 
<dt><b>--writable-tmpfs</b></dt> 
<dd>makes the file system accessible as read-write with non persistent data (with overlay support only)</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd># Here we see that the runscript prints &quot;Hello world: &quot; $ apptainer exec /tmp/debian.sif cat /apptainer #!/bin/sh echo &quot;Hello world: &quot;</dd> 
 
<dd># It runs with our inputs when we run the image $ apptainer run /tmp/debian.sif one two three Hello world: one two three</dd> 
 
<dd># Note that this does the same thing $ ./tmp/debian.sif one two three</dd>
</dl>
<p>For additional help or support, please visit https://apptainer.org/help/</p>
