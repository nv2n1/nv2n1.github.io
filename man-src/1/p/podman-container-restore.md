---
title: "podman-container-restore(1)"
name: "podman-container-restore"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-container-restore/"
description: "podman-container-restore – Restore one or more containers from a checkpoint"
---

<p>podman-container-restore – Restore one or more containers from a checkpoint</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman container restore [options] name [...]</code></pre><h2>DESCRIPTION</h2>
<p><b>podman container restore</b> restores a container from a container checkpoint or checkpoint image. The <i>container IDs</i>, <i>image IDs</i> or <i>names</i> are used as input.</p>
 <h2>OPTIONS</h2> <h3><b>--all</b>, <b>-a</b></h3>
<p>Restore all checkpointed <i>containers</i>. <br/> The default is <b>false</b>. <br/> <i>IMPORTANT: This OPTION does not need a container name or ID as input argument.</i></p>
 <h3><b>--file-locks</b></h3>
<p>Restore a <i>container</i> with file locks. This option is required to restore file locks from a checkpoint image. If the checkpoint image does not contain file locks, this option is ignored. Defaults to not restoring file locks. <br/> The default is <b>false</b>.</p>
 <h3><b>--ignore-rootfs</b></h3>
<p>If a <i>container</i> is restored from a checkpoint tar.gz file it is possible that it also contains all root file-system changes. With <b>--ignore-rootfs</b> it is possible to explicitly disable applying these root file-system changes to the restored <i>container</i>. <br/> The default is <b>false</b>. <br/> <i>IMPORTANT: This OPTION is only available in combination with </i><b>--import, -i</b><i>.</i><b></b></p>
 <h3><b>--ignore-static-ip</b></h3>
<p>If the <i>container</i> was started with <b>--ip</b> the restored <i>container</i> also tries to use that IP address and restore fails if that IP address is already in use. This can happen, if a <i>container</i> is restored multiple times from an exported checkpoint with <b>--name, -n</b>.</p>

<p>Using <b>--ignore-static-ip</b> tells Podman to ignore the IP address if it was configured with <b>--ip</b> during <i>container</i> creation.</p>

<p>The default is <b>false</b>.</p>
 <h3><b>--ignore-static-mac</b></h3>
<p>If the <i>container</i> was started with <b>--mac-address</b> the restored <i>container</i> also tries to use that MAC address and restore fails if that MAC address is already in use. This can happen, if a <i>container</i> is restored multiple times from an exported checkpoint with <b>--name, -n</b>.</p>

<p>Using <b>--ignore-static-mac</b> tells Podman to ignore the MAC address if it was configured with <b>--mac-address</b> during <i>container</i> creation.</p>

<p>The default is <b>false</b>.</p>
 <h3><b>--ignore-volumes</b></h3>
<p>This option must be used in combination with the <b>--import, -i</b> option. When restoring <i>containers</i> from a checkpoint tar.gz file with this option, the content of associated volumes are not restored. <br/> The default is <b>false</b>.</p>
 <h3><b>--import</b>, <b>-i</b>=<i>file</i></h3>
<p>Import a checkpoint tar.gz file, which was exported by Podman. This can be used to import a checkpointed <i>container</i> from another host. <br/> <i>IMPORTANT: This OPTION does not need a container name or ID as input argument.</i></p>

<p>During the import of a checkpoint file Podman selects the same container runtime which was used during checkpointing. This is especially important if a specific (non-default) container runtime was specified during container creation. Podman also aborts the restore if the container runtime specified during restore does not much the container runtime used for container creation.</p>
 <h3><b>--import-previous</b>=<i>file</i></h3>
<p>Import a pre-checkpoint tar.gz file which was exported by Podman. This option must be used with <b>-i</b> or <b>--import</b>. It only works on <b>runc 1.0-rc3</b> or <b>higher</b>. <i>IMPORTANT: This OPTION is not supported on the remote client, including Mac and Windows (excluding WSL2) machines.</i></p>
 <h3><b>--keep</b>, <b>-k</b></h3>
<p>Keep all temporary log and statistics files created by <b>CRIU</b> during checkpointing as well as restoring. These files are not deleted if restoring fails for further debugging. If restoring succeeds these files are theoretically not needed, but if these files are needed Podman can keep the files for further analysis. This includes the checkpoint directory with all files created during checkpointing. The size required by the checkpoint directory is roughly the same as the amount of memory required by the processes in the checkpointed <i>container</i>. <br/> Without the <b>--keep</b>, <b>-k</b> option, the checkpoint is consumed and cannot be used again. <br/> The default is <b>false</b>.</p>
 <h3><b>--latest</b>, <b>-l</b></h3>
<p>Instead of providing the <i>container ID</i> or <i>name</i>, use the last created <i>container</i>. The default is <b>false</b>. <i>IMPORTANT: This OPTION is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines. This OPTION does not need a container name or ID as input argument.</i></p>
 <h3><b>--name</b>, <b>-n</b>=<i>name</i></h3>
<p>If a <i>container</i> is restored from a checkpoint tar.gz file it is possible to rename it with <b>--name, -n</b>. This way it is possible to restore a <i>container</i> from a checkpoint multiple times with different names.</p>

<p>If the <b>--name, -n</b> option is used, Podman does not attempt to assign the same IP address to the <i>container</i> it was using before checkpointing as each IP address can only be used once, and the restored <i>container</i> has another IP address. This also means that <b>--name, -n</b> cannot be used in combination with <b>--tcp-established</b>. <br/> <i>IMPORTANT: This OPTION is only available for a checkpoint image or in combination</i> <i>with </i><b>--import, -i</b><i>.</i><b></b></p>
 <h3><b>--pod</b>=<i>name</i></h3>
<p>Restore a container into the pod <i>name</i>. The destination pod for this restore has to have the same namespaces shared as the pod this container was checkpointed from (see **podman pod create --share. <br/> <i>IMPORTANT: This OPTION is only available for a checkpoint image or in combination</i> <i>with </i><b>--import, -i</b><i>.</i><b></b></p>

<p>This option requires at least CRIU 3.16.</p>
 <h3><b>--print-stats</b></h3>
<p>Print out statistics about restoring the container(s). The output is rendered in a JSON array and contains information about how much time different restore operations required. Many of the restore statistics are created by CRIU and just passed through to Podman. The following information is provided in the JSON array:</p>
<ul> <li><b>podman_restore_duration</b>: Overall time (in microseconds) needed to restore all checkpoints.</li> <li><b>runtime_restore_duration</b>: Time (in microseconds) the container runtime needed to restore the checkpoint.</li> <li><b>forking_time</b>: Time (in microseconds) CRIU needed to create (fork) all processes in the restored container (measured by CRIU).</li> <li><b>restore_time</b>: Time (in microseconds) CRIU needed to restore all processes in the container (measured by CRIU).</li> <li><b>pages_restored</b>: Number of memory pages restored (measured by CRIU).  </li>
</ul>
<p>The default is <b>false</b>.</p>
 <h3><b>--publish</b>, <b>-p</b>=<i>port</i></h3>
<p>Replaces the ports that the <i>container</i> publishes, as configured during the initial <i>container</i> start, with a new set of port forwarding rules.</p>

<p>For more details, see <b>podman run --publish</b>.</p>
 <h3><b>--tcp-close</b></h3>
<p>Restore a <i>container</i> and close all TCP connections. This option is useful when TCP connections are not needed after restore or when connections will be reestablished by the application. If the checkpoint image was created with <b>--tcp-close</b>, this option should be used during restore. <br/> The default is <b>false</b>.</p>
 <h3><b>--tcp-established</b></h3>
<p>Restore a <i>container</i> with established TCP connections. If the checkpoint image contains established TCP connections, this option is required during restore. If the checkpoint image does not contain established TCP connections this option is ignored. Defaults to not restoring <i>containers</i> with established TCP connections. <br/> The default is <b>false</b>.</p>
 <h2>EXAMPLES</h2>
<p>Restore the container &quot;mywebserver&quot;.</p>

<pre># podman container restore mywebserver
</pre>

<p>Import a checkpoint file and a pre-checkpoint file.</p>

<pre># podman container restore --import-previous pre-checkpoint.tar.gz --import checkpoint.tar.gz
</pre>

<p>Start the container &quot;mywebserver&quot;. Make a checkpoint of the container and export it. Restore the container with other port ranges from the exported file.</p>

<pre>$ podman run --rm -p 2345:80 -d webserver
# podman container checkpoint -l --export=dump.tar
# podman container restore -p 5432:8080 --import=dump.tar
</pre>

<p>Start a container with the name &quot;foobar-1&quot;. Create a checkpoint image &quot;foobar-checkpoint&quot;. Restore the container from the checkpoint image with a different name.</p>

<pre># podman run --name foobar-1 -d webserver
# podman container checkpoint --create-image foobar-checkpoint foobar-1
# podman inspect foobar-checkpoint
# podman container restore --name foobar-2 foobar-checkpoint
# podman container restore --name foobar-3 foobar-checkpoint
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-container-checkpoint(1)</b>, <b>podman-run(1)</b>, <b>podman-pod-create(1)</b>, <b><a href="/docs/linux/man/8-criu/">criu</a>(8)</b></p>
 <h2>HISTORY</h2>
<p>September 2018, Originally compiled by Adrian Reber areber@redhat.com ⟨mailto:areber@redhat.com⟩</p>
