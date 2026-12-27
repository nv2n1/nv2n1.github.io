---
title: "podman-container-checkpoint(1)"
name: "podman-container-checkpoint"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-container-checkpoint/"
description: "podman-container-checkpoint – Checkpoint one or more running containers"
---

<p>podman-container-checkpoint – Checkpoint one or more running containers</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman container checkpoint [options] container [container ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>podman container checkpoint</b> checkpoints all the processes in one or more <i>containers</i>. A <i>container</i> can be restored from a checkpoint with <b>podman-container-restore</b>. The <i>container IDs</i> or <i>names</i> are used as input.</p>

<p><i>IMPORTANT: If the container is using </i><b>systemd</b><i> as </i><b>entrypoint</b><i> checkpointing the container might not be possible.</i><b></b></p>
 <h2>OPTIONS</h2> <h3><b>--all</b>, <b>-a</b></h3>
<p>Checkpoint all running <i>containers</i>. <br/> The default is <b>false</b>. <br/> <i>IMPORTANT: This OPTION does not need a container name or ID as input argument.</i></p>
 <h3><b>--compress</b>, <b>-c</b>=<b>zstd</b> | <i>none</i> | <i>gzip</i></h3>
<p>Specify the compression algorithm used for the checkpoint archive created with the <b>--export, -e</b> OPTION. Possible algorithms are <b>zstd</b>, <i>none</i> and <i>gzip</i>. <br/> One possible reason to use <i>none</i> is to enable faster creation of checkpoint archives. Not compressing the checkpoint archive can result in faster checkpoint archive creation. <br/> The default is <b>zstd</b>.</p>
 <h3><b>--create-image</b>=<i>image</i></h3>
<p>Create a checkpoint image from a running container. This is a standard OCI image created in the local image store. It consists of a single layer that contains all of the checkpoint files. The content of this image layer is in the same format as a checkpoint created with <b>--export</b>. A checkpoint image can be pushed to a standard container registry and pulled on a different system to enable container migration. In addition, the image can be exported with <b>podman image save</b> and inspected with <b>podman inspect</b>. Inspecting a checkpoint image displays additional information, stored as annotations, about the host environment used to do the checkpoint:</p>
<ul> <li><b>io.podman.annotations.checkpoint.name</b>: Human-readable name of the original container.</li> <li><b>io.podman.annotations.checkpoint.rawImageName</b>: Unprocessed name of the image used to create the original container (as specified by the user).</li> <li><b>io.podman.annotations.checkpoint.rootfsImageID</b>: ID of the image used to create the original container.</li> <li><b>io.podman.annotations.checkpoint.rootfsImageName</b>: Image name used to create the original container.</li> <li><b>io.podman.annotations.checkpoint.podman.version</b>: Version of Podman used to create the checkpoint.</li> <li><b>io.podman.annotations.checkpoint.criu.version</b>: Version of CRIU used to create the checkpoint.</li> <li><b>io.podman.annotations.checkpoint.runtime.name</b>: Container runtime (e.g., runc, crun) used to create the checkpoint.</li> <li><b>io.podman.annotations.checkpoint.runtime.version</b>: Version of the container runtime used to create the checkpoint.</li> <li><b>io.podman.annotations.checkpoint.conmon.version</b>: Version of conmon used with the original container.</li> <li><b>io.podman.annotations.checkpoint.host.arch</b>: CPU architecture of the host on which the checkpoint was created.</li> <li><b>io.podman.annotations.checkpoint.host.kernel</b>: Version of Linux kernel of the host where the checkpoint was created.</li> <li><b>io.podman.annotations.checkpoint.cgroups.version</b>: cgroup version used by the host where the checkpoint was created.</li> <li><b>io.podman.annotations.checkpoint.distribution.version</b>: Version of host distribution on which the checkpoint was created.</li> <li><b>io.podman.annotations.checkpoint.distribution.name</b>: Name of host distribution on which the checkpoint was created.  </li>
</ul> <h3><b>--export</b>, <b>-e</b>=<i>archive</i></h3>
<p>Export the checkpoint to an archive. The archive type is specified with <b>--compress</b>. The exported checkpoint can be used to import the <i>container</i> on another system and thus enabling container live migration. This checkpoint archive also includes all changes to the <i>container's</i> root file-system, if not explicitly disabled using <b>--ignore-rootfs</b>.</p>
 <h3><b>--file-locks</b></h3>
<p>Checkpoint a <i>container</i> with file locks. If an application running in the container is using file locks, this OPTION is required during checkpoint and restore. Otherwise checkpointing <i>containers</i> with file locks is expected to fail. If file locks are not used, this option is ignored. <br/> The default is <b>false</b>.</p>
 <h3><b>--ignore-rootfs</b></h3>
<p>If a checkpoint is exported to an archive it is possible with the help of <b>--ignore-rootfs</b> to explicitly disable including changes to the root file-system into the checkpoint archive file. <br/> The default is <b>false</b>. <br/> <i>IMPORTANT: This OPTION only works in combination with </i><b>--export, -e</b><i>.</i><b></b></p>
 <h3><b>--ignore-volumes</b></h3>
<p>This OPTION must be used in combination with the <b>--export, -e</b> OPTION. When this OPTION is specified, the content of volumes associated with the <i>container</i> is not included into the checkpoint archive. <br/> The default is <b>false</b>.</p>
 <h3><b>--keep</b>, <b>-k</b></h3>
<p>Keep all temporary log and statistics files created by CRIU during checkpointing. These files are not deleted if checkpointing fails for further debugging. If checkpointing succeeds these files are theoretically not needed, but if these files are needed Podman can keep the files for further analysis. <br/> The default is <b>false</b>.</p>
 <h3><b>--latest</b>, <b>-l</b></h3>
<p>Instead of providing the <i>container ID</i> or <i>name</i>, use the last created <i>container</i>. The default is <b>false</b>. <i>IMPORTANT: This OPTION is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines. This OPTION does not need a container name or ID as input argument.</i></p>
 <h3><b>--leave-running</b>, <b>-R</b></h3>
<p>Leave the <i>container</i> running after checkpointing instead of stopping it. <br/> The default is <b>false</b>.</p>
 <h3><b>--pre-checkpoint</b>, <b>-P</b></h3>
<p>Dump the <i>container's</i> memory information only, leaving the <i>container</i> running. Later operations supersedes prior dumps. <br/> The default is <b>false</b>.</p>

<p>The functionality to only checkpoint the memory of the container and in a second checkpoint only write out the memory pages which have changed since the first checkpoint relies on the Linux kernel's soft-dirty bit, which is not available on all systems as it depends on the system architecture and the configuration of the Linux kernel. Podman verifies if the current system supports this functionality and return an error if the current system does not support it.</p>
 <h3><b>--print-stats</b></h3>
<p>Print out statistics about checkpointing the container(s). The output is rendered in a JSON array and contains information about how much time different checkpoint operations required. Many of the checkpoint statistics are created by CRIU and just passed through to Podman. The following information is provided in the JSON array:</p>
<ul> <li><b>podman_checkpoint_duration</b>: Overall time (in microseconds) needed to create all checkpoints.</li> <li><b>runtime_checkpoint_duration</b>: Time (in microseconds) the container runtime needed to create the checkpoint.</li> <li><b>freezing_time</b>: Time (in microseconds) CRIU needed to pause (freeze) all processes in the container (measured by CRIU).</li> <li><b>frozen_time</b>: Time (in microseconds) all processes in the container were paused (measured by CRIU).</li> <li><b>memdump_time</b>: Time (in microseconds) needed to extract all required memory pages from all container processes (measured by CRIU).</li> <li><b>memwrite_time</b>: Time (in microseconds) needed to write all required memory pages to the corresponding checkpoint image files (measured by CRIU).</li> <li><b>pages_scanned</b>: Number of memory pages scanned to determine if they need to be checkpointed (measured by CRIU).</li> <li><b>pages_written</b>: Number of memory pages actually written to the checkpoint image files (measured by CRIU).  </li>
</ul>
<p>The default is <b>false</b>.</p>
 <h3><b>--tcp-established</b></h3>
<p>Checkpoint a <i>container</i> with established TCP connections. If the checkpoint image contains established TCP connections, this OPTION is required during restore. Defaults to not checkpointing <i>containers</i> with established TCP connections. <br/> The default is <b>false</b>.</p>
 <h3><b>--with-previous</b></h3>
<p>Check out the <i>container</i> with previous criu image files in pre-dump. It only works on <b>runc 1.0-rc3</b> or <b>higher</b>. <br/> The default is <b>false</b>. <br/> <i>IMPORTANT: This OPTION is not available with </i><b>--pre-checkpoint</b><i></i><b>.</b></p>

<p>This option requires that the option <b>--pre-checkpoint</b> has been used before on the same container. Without an existing pre-checkpoint, this option fails.</p>

<p>Also see <b>--pre-checkpoint</b> for additional information about <b>--pre-checkpoint</b> availability on different systems.</p>
 <h2>EXAMPLES</h2>
<p>Make a checkpoint for the container &quot;mywebserver&quot;.</p>

<pre># podman container checkpoint mywebserver
</pre>

<p>Create a checkpoint image for the container &quot;mywebserver&quot;.</p>

<pre># podman container checkpoint --create-image mywebserver-checkpoint-1 mywebserver
</pre>

<p>Dumps the container's memory information of the latest container into an archive.</p>

<pre># podman container checkpoint -P -e pre-checkpoint.tar.zst -l
</pre>

<p>Keep the container's memory information from an older dump and add the new container's memory information.</p>

<pre># podman container checkpoint --with-previous -e checkpoint.tar.zst -l
</pre>

<p>Dump the container's memory information of the latest container into an archive with the specified compress method.</p>

<pre># podman container checkpoint -l --compress=none --export=dump.tar
# podman container checkpoint -l --compress=gzip --export=dump.tar.gz
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-container-restore(1)</b>, <b><a href="/docs/linux/man/8-criu/">criu</a>(8)</b></p>
 <h2>HISTORY</h2>
<p>September 2018, Originally compiled by Adrian Reber areber@redhat.com ⟨mailto:areber@redhat.com⟩</p>
