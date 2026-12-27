---
title: "podman-container-update(1)"
name: "podman-container-update"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-container-update/"
description: "podman-update – Update the configuration of a given container"
---

<p>podman-update – Update the configuration of a given container</p>
 <h2>SYNOPSIS</h2>
<p>podman update [options] container</p><p>podman container update [options] container</p><h2>DESCRIPTION</h2>
<p>Updates the configuration of an existing container, allowing changes to resource limits and healthchecks.</p>
 <h2>OPTIONS</h2> <h3><b>--blkio-weight</b>=<i>weight</i></h3>
<p>Block IO relative weight. The <i>weight</i> is a value between <b>10</b> and <b>1000</b>.</p>

<p>This option is not supported on cgroups V1 rootless systems.</p>
 <h3><b>--blkio-weight-device</b>=<i>device:weight</i></h3>
<p>Block IO relative device weight.</p>
 <h3><b>--cpu-period</b>=<i>limit</i></h3>
<p>Set the CPU period for the Completely Fair Scheduler (CFS), which is a duration in microseconds. Once the container's CPU quota is used up, it will not be scheduled to run until the current period ends. Defaults to 100000 microseconds.</p>

<p>On some systems, changing the resource limits may not be allowed for non-root users. For more details, see https://github.com/containers/podman/blob/main/troubleshooting.md#26-running-containers-with-resource-limits-fails-with-a-permissions-error</p>

<p>This option is not supported on cgroups V1 rootless systems.</p>
 <h3><b>--cpu-quota</b>=<i>limit</i></h3>
<p>Limit the CPU Completely Fair Scheduler (CFS) quota.</p>

<p>Limit the container's CPU usage. By default, containers run with the full CPU resource. The limit is a number in microseconds. If a number is provided, the container is allowed to use that much CPU time until the CPU period ends (controllable via <b>--cpu-period</b>).</p>

<p>On some systems, changing the resource limits may not be allowed for non-root users. For more details, see https://github.com/containers/podman/blob/main/troubleshooting.md#26-running-containers-with-resource-limits-fails-with-a-permissions-error</p>

<p>This option is not supported on cgroups V1 rootless systems.</p>
 <h3><b>--cpu-rt-period</b>=<i>microseconds</i></h3>
<p>Limit the CPU real-time period in microseconds.</p>

<p>Limit the container's Real Time CPU usage. This option tells the kernel to restrict the container's Real Time CPU usage to the period specified.</p>

<p>This option is only supported on cgroups V1 rootful systems.</p>
 <h3><b>--cpu-rt-runtime</b>=<i>microseconds</i></h3>
<p>Limit the CPU real-time runtime in microseconds.</p>

<p>Limit the containers Real Time CPU usage. This option tells the kernel to limit the amount of time in a given CPU period Real Time tasks may consume. Ex: Period of 1,000,000us and Runtime of 950,000us means that this container can consume 95% of available CPU and leave the remaining 5% to normal priority tasks.</p>

<p>The sum of all runtimes across containers cannot exceed the amount allotted to the parent cgroup.</p>

<p>This option is only supported on cgroups V1 rootful systems.</p>
 <h3><b>--cpu-shares</b>, <b>-c</b>=<i>shares</i></h3>
<p>CPU shares (relative weight).</p>

<p>By default, all containers get the same proportion of CPU cycles. This proportion can be modified by changing the container's CPU share weighting relative to the combined weight of all the running containers. Default weight is <b>1024</b>.</p>

<p>The proportion only applies when CPU-intensive processes are running. When tasks in one container are idle, other containers can use the left-over CPU time. The actual amount of CPU time varies depending on the number of containers running on the system.</p>

<p>For example, consider three containers, one has a cpu-share of 1024 and two others have a cpu-share setting of 512. When processes in all three containers attempt to use 100% of CPU, the first container receives 50% of the total CPU time. If a fourth container is added with a cpu-share of 1024, the first container only gets 33% of the CPU. The remaining containers receive 16.5%, 16.5% and 33% of the CPU.</p>

<p>On a multi-core system, the shares of CPU time are distributed over all CPU cores. Even if a container is limited to less than 100% of CPU time, it can use 100% of each individual CPU core.</p>

<p>For example, consider a system with more than three cores. If the container <i>C0</i> is started with <b>--cpu-shares=512</b> running one process, and another container <i>C1</i> with <b>--cpu-shares=1024</b> running two processes, this can result in the following division of CPU shares:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b>PID</b></td> <td><b>container</b></td> <td><b>CPU</b></td> <td><b>CPU share</b></td> </tr> <tr> <td>100</td> <td>C0</td> <td>0</td> <td>100% of CPU0</td> </tr> <tr> <td>101</td> <td>C1</td> <td>1</td> <td>100% of CPU1</td> </tr> <tr> <td>102</td> <td>C1</td> <td>2</td> <td>100% of CPU2</td> </tr>
</table>

<p>On some systems, changing the resource limits may not be allowed for non-root users. For more details, see https://github.com/containers/podman/blob/main/troubleshooting.md#26-running-containers-with-resource-limits-fails-with-a-permissions-error</p>

<p>This option is not supported on cgroups V1 rootless systems.</p>
 <h3><b>--cpus</b>=<i>number</i></h3>
<p>Number of CPUs. The default is <i>0.0</i> which means no limit. This is shorthand for <b>--cpu-period</b> and <b>--cpu-quota</b>, therefore the option cannot be specified with <b>--cpu-period</b> or <b>--cpu-quota</b>.</p>

<p>On some systems, changing the CPU limits may not be allowed for non-root users. For more details, see https://github.com/containers/podman/blob/main/troubleshooting.md#26-running-containers-with-resource-limits-fails-with-a-permissions-error</p>

<p>This option is not supported on cgroups V1 rootless systems.</p>
 <h3><b>--cpuset-cpus</b>=<i>number</i></h3>
<p>CPUs in which to allow execution. Can be specified as a comma-separated list (e.g. <b>0,1</b>), as a range (e.g. <b>0-3</b>), or any combination thereof (e.g. <b>0-3,7,11-15</b>).</p>

<p>On some systems, changing the resource limits may not be allowed for non-root users. For more details, see https://github.com/containers/podman/blob/main/troubleshooting.md#26-running-containers-with-resource-limits-fails-with-a-permissions-error</p>

<p>This option is not supported on cgroups V1 rootless systems.</p>
 <h3><b>--cpuset-mems</b>=<i>nodes</i></h3>
<p>Memory nodes (MEMs) in which to allow execution (0-3, 0,1). Only effective on NUMA systems.</p>

<p>If there are four memory nodes on the system (0-3), use <b>--cpuset-mems=0,1</b> then processes in the container only uses memory from the first two memory nodes.</p>

<p>On some systems, changing the resource limits may not be allowed for non-root users. For more details, see https://github.com/containers/podman/blob/main/troubleshooting.md#26-running-containers-with-resource-limits-fails-with-a-permissions-error</p>

<p>This option is not supported on cgroups V1 rootless systems.</p>
 <h3><b>--device-read-bps</b>=<i>path:rate</i></h3>
<p>Limit read rate (in bytes per second) from a device (e.g. <b>--device-read-bps=/dev/sda:1mb</b>).</p>

<p>On some systems, changing the resource limits may not be allowed for non-root users. For more details, see https://github.com/containers/podman/blob/main/troubleshooting.md#26-running-containers-with-resource-limits-fails-with-a-permissions-error</p>

<p>This option is not supported on cgroups V1 rootless systems.</p>
 <h3><b>--device-read-iops</b>=<i>path:rate</i></h3>
<p>Limit read rate (in IO operations per second) from a device (e.g. <b>--device-read-iops=/dev/sda:1000</b>).</p>

<p>On some systems, changing the resource limits may not be allowed for non-root users. For more details, see https://github.com/containers/podman/blob/main/troubleshooting.md#26-running-containers-with-resource-limits-fails-with-a-permissions-error</p>

<p>This option is not supported on cgroups V1 rootless systems.</p>
 <h3><b>--device-write-bps</b>=<i>path:rate</i></h3>
<p>Limit write rate (in bytes per second) to a device (e.g. <b>--device-write-bps=/dev/sda:1mb</b>).</p>

<p>On some systems, changing the resource limits may not be allowed for non-root users. For more details, see https://github.com/containers/podman/blob/main/troubleshooting.md#26-running-containers-with-resource-limits-fails-with-a-permissions-error</p>

<p>This option is not supported on cgroups V1 rootless systems.</p>
 <h3><b>--device-write-iops</b>=<i>path:rate</i></h3>
<p>Limit write rate (in IO operations per second) to a device (e.g. <b>--device-write-iops=/dev/sda:1000</b>).</p>

<p>On some systems, changing the resource limits may not be allowed for non-root users. For more details, see https://github.com/containers/podman/blob/main/troubleshooting.md#26-running-containers-with-resource-limits-fails-with-a-permissions-error</p>

<p>This option is not supported on cgroups V1 rootless systems.</p>
 <h3><b>--env</b>, <b>-e</b>=<i>env</i></h3>
<p>Add a value (e.g. env=<i>value</i>) to the container. Can be used multiple times. If the value already exists in the container, it is overridden. To remove an environment variable from the container, use the <b>--unsetenv</b> option.</p>

<p>Note that the env updates only affect the main container process after the next start.</p>
 <h3><b>--health-cmd</b>=<i>&quot;command&quot;</i> | <i>'[&quot;command&quot;,</i> <i>arg1</i> <i>,</i> <i>...]'</i></h3>
<p>Set or alter a healthcheck command for a container. The command is a command to be executed inside the container that determines the container health. The command is required for other healthcheck options to be applied. A value of <b>none</b> disables existing healthchecks.</p>

<p>Multiple options can be passed in the form of a JSON array; otherwise, the command is interpreted as an argument to <b>/bin/sh -c</b>.</p>

<p>Note: The default values are used even if healthcheck is configured in the image.</p>
 <h3><b>--health-interval</b>=<i>interval</i></h3>
<p>Set an interval for the healthchecks. An <i>interval</i> of <b>disable</b> results in no automatic timer setup. The default is <b>30s</b>.</p>

<p>Note: This parameter will overwrite related healthcheck configuration from the image.</p>

<p>Changing this setting resets the timer.</p>
 <h3><b>--health-log-destination</b>=<i>directory_path</i></h3>
<p>Set the destination of the HealthCheck log. Directory path, local or events_logger (local use container state file) (Default: local)</p>
<ul> <li><b>local</b>: (default) HealthCheck logs are stored in overlay containers. (For example: <b>$runroot/healthcheck.log</b>)</li> <li><b>directory</b>: creates a log file named <b>&lt;container-ID&gt;-healthcheck.log</b> with HealthCheck logs in the specified directory.</li> <li><b>events_logger</b>: The log will be written with logging mechanism set by events_logger. It also saves the log to a default directory, for performance on a system with a large number of logs.  </li>
</ul>
<p>Warning: Changing this setting may cause the loss of previous logs.</p>
 <h3><b>--health-max-log-count</b>=<i>number</i> <i>of</i> <i>stored</i> <i>logs</i></h3>
<p>Set maximum number of attempts in the HealthCheck log file. ('0' value means an infinite number of attempts in the log file) (Default: 5 attempts)</p>
 <h3><b>--health-max-log-size</b>=<i>size</i> <i>of</i> <i>stored</i> <i>logs</i></h3>
<p>Set maximum length in characters of stored HealthCheck log. (&quot;0&quot; value means an infinite log length) (Default: 500 characters)</p>
 <h3><b>--health-on-failure</b>=<i>action</i></h3>
<p>Action to take once the container transitions to an unhealthy state. The default is <b>none</b>.</p>
<ul> <li><b>none</b>: Take no action.</li> <li><b>kill</b>: Kill the container.</li> <li><b>restart</b>: Restart the container. Do not combine the <b>restart</b> action with the <b>--restart</b> flag. When running inside of a systemd unit, consider using the <b>kill</b> or <b>stop</b> action instead to make use of systemd's restart policy.</li> <li><b>stop</b>: Stop the container.  </li>
</ul> <h3><b>--health-retries</b>=<i>retries</i></h3>
<p>The number of retries allowed before a healthcheck is considered to be unhealthy. The default value is <b>3</b>.</p>

<p>Note: This parameter can overwrite the healthcheck configuration from the image.</p>
 <h3><b>--health-start-period</b>=<i>period</i></h3>
<p>The initialization time needed for a container to bootstrap. The value can be expressed in time format like <b>2m3s</b>. The default value is <b>0s</b>.</p>

<p>Note: The health check command is executed as soon as a container is started, if the health check is successful the container's health state will be updated to <b>healthy</b>. However, if the health check fails, the health state will stay as <b>starting</b> until either the health check is successful or until the <b>--health-start-period</b> time is over. If the health check command fails after the <b>--health-start-period</b> time is over, the health state will be updated to <b>unhealthy</b>. The health check command is executed periodically based on the value of <b>--health-interval</b>.</p>

<p>Note: This parameter will overwrite related healthcheck configuration from the image.</p>
 <h3><b>--health-startup-cmd</b>=<i>&quot;command&quot;</i> | <i>'[&quot;command&quot;,</i> <i>arg1</i> <i>,</i> <i>...]'</i></h3>
<p>Set a startup healthcheck command for a container. This command is executed inside the container and is used to gate the regular healthcheck. When the startup command succeeds, the regular healthcheck begins and the startup healthcheck ceases. Optionally, if the command fails for a set number of attempts, the container is restarted. A startup healthcheck can be used to ensure that containers with an extended startup period are not marked as unhealthy until they are fully started. Startup healthchecks can only be used when a regular healthcheck (from the container's image or the <b>--health-cmd</b> option) is also set.</p>
 <h3><b>--health-startup-interval</b>=<i>interval</i></h3>
<p>Set an interval for the startup healthcheck. An <i>interval</i> of <b>disable</b> results in no automatic timer setup. The default is <b>30s</b>.</p>

<p>Changing this setting resets the timer, depending on the state of the container.</p>
 <h3><b>--health-startup-retries</b>=<i>retries</i></h3>
<p>The number of attempts allowed before the startup healthcheck restarts the container. If set to <b>0</b>, the container is never restarted. The default is <b>0</b>.</p>
 <h3><b>--health-startup-success</b>=<i>retries</i></h3>
<p>The number of successful runs required before the startup healthcheck succeeds and the regular healthcheck begins. A value of <b>0</b> means that any success begins the regular healthcheck. The default is <b>0</b>.</p>
 <h3><b>--health-startup-timeout</b>=<i>timeout</i></h3>
<p>The maximum time a startup healthcheck command has to complete before it is marked as failed. The value can be expressed in a time format like <b>2m3s</b>. The default value is <b>30s</b>.</p>
 <h3><b>--health-timeout</b>=<i>timeout</i></h3>
<p>The maximum time allowed to complete the healthcheck before an interval is considered failed. Like start-period, the value can be expressed in a time format such as <b>1m22s</b>. The default value is <b>30s</b>.</p>

<p>Note: A timeout marks the healthcheck as failed. If the healthcheck command itself runs longer than the specified <i>timeout</i>, it will be sent a <b>SIGKILL</b> signal.</p>

<p>Note: This parameter will overwrite related healthcheck configuration from the image.</p>
 <h3><b>--latest</b>, <b>-l</b></h3>
<p>Instead of providing the container name or ID, use the last created container. Note: the last started container can be from other users of Podman on the host machine. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>
 <h3><b>--memory</b>, <b>-m</b>=<i>number[unit]</i></h3>
<p>Memory limit. A <i>unit</i> can be <b>b</b> (bytes), <b>k</b> (kibibytes), <b>m</b> (mebibytes), or <b>g</b> (gibibytes).</p>

<p>Allows the memory available to a container to be constrained. If the host supports swap memory, then the <b>-m</b> memory setting can be larger than physical RAM. If a limit of 0 is specified (not using <b>-m</b>), the container's memory is not limited. The actual limit may be rounded up to a multiple of the operating system's page size (the value is very large, that's millions of trillions).</p>

<p>This option is not supported on cgroups V1 rootless systems.</p>
 <h3><b>--memory-reservation</b>=<i>number[unit]</i></h3>
<p>Memory soft limit. A <i>unit</i> can be <b>b</b> (bytes), <b>k</b> (kibibytes), <b>m</b> (mebibytes), or <b>g</b> (gibibytes).</p>

<p>After setting memory reservation, when the system detects memory contention or low memory, containers are forced to restrict their consumption to their reservation. So always set the value below <b>--memory</b>, otherwise the hard limit takes precedence. By default, memory reservation is the same as memory limit.</p>

<p>This option is not supported on cgroups V1 rootless systems.</p>
 <h3><b>--memory-swap</b>=<i>number[unit]</i></h3>
<p>A limit value equal to memory plus swap. A <i>unit</i> can be <b>b</b> (bytes), <b>k</b> (kibibytes), <b>m</b> (mebibytes), or <b>g</b> (gibibytes).</p>

<p>Must be used with the <b>-m</b> (<b>--memory</b>) flag. The argument value must be larger than that of <br/> <b>-m</b> (<b>--memory</b>) By default, it is set to double the value of <b>--memory</b>.</p>

<p>Set <i>number</i> to <b>-1</b> to enable unlimited swap.</p>

<p>This option is not supported on cgroups V1 rootless systems.</p>
 <h3><b>--memory-swappiness</b>=<i>number</i></h3>
<p>Tune a container's memory swappiness behavior. Accepts an integer between <i>0</i> and <i>100</i>.</p>

<p>This flag is only supported on cgroups V1 rootful systems.</p>
 <h3><b>--no-healthcheck</b></h3>
<p>Disable any defined healthchecks for container.</p>
 <h3><b>--pids-limit</b>=<i>limit</i></h3>
<p>Tune the container's pids limit. Set to <b>-1</b> to have unlimited pids for the container. The default is <b>2048</b> on systems that support &quot;pids&quot; cgroup controller.</p>
 <h3><b>--restart</b>=<i>policy</i></h3>
<p>Restart policy to follow when containers exit. Restart policy does not take effect if a container is stopped via the <b>podman kill</b> or <b>podman stop</b> commands.</p>

<p>Valid <i>policy</i> values are:</p>
<ul> <li><b>no</b> : Do not restart containers on exit</li> <li><b>never</b> : Synonym for <b>no</b>; do not restart containers on exit</li> <li><b>on-failure[:max_retries]</b> : Restart containers when they exit with a non-zero exit code, retrying indefinitely or until the optional <i>max_retries</i> count is hit</li> <li><b>always</b> : Restart containers when they exit, regardless of status, retrying indefinitely</li> <li><b>unless-stopped</b> : Restart containers when they exit, unless the container was explicitly stopped by the user. After a system reboot, containers with this policy will be restarted by podman-restart.service only if they were not explicitly stopped by the user before the reboot. This differs from <b>always</b>, which restarts containers after a system reboot regardless of whether they were user-stopped  </li>
</ul>
<p>Podman provides a systemd unit file, podman-restart.service, which restarts containers after a system reboot.</p>

<p>When running containers in systemd services, use the restart functionality provided by systemd. In other words, do not use this option in a container unit, instead set the <b>Restart=</b> systemd directive in the <b>[Service]</b> section. See <b>podman-systemd.unit</b>(5) and <b><a href="/docs/linux/man/5-systemd-service/">systemd.service</a></b>(5).</p>
 <h3><b>--ulimit</b>=<i>option</i></h3>
<p>Ulimit options. Sets the ulimits values inside of the container.</p>

<p>--ulimit with a soft and hard limit in the format =[:]. For example:</p>

<p>$ podman run --ulimit nofile=1024:1024 --rm ubi9 ulimit -n 1024</p>

<p>Set -1 for the soft or hard limit to set the limit to the maximum limit of the current process. In rootful mode this is often unlimited.</p>

<p>If nofile and nproc are unset, a default value of 1048576 will be used, unless overridden in containers.conf(5). However, if the default value exceeds the hard limit for the current rootless user, the current hard limit will be applied instead.</p>

<p>Use <b>host</b> to copy the current configuration from the host.</p>

<p>Don't use nproc with the ulimit flag as Linux uses nproc to set the maximum number of processes available to a user, not to a container.</p>

<p>Use the --pids-limit option to modify the cgroup control to limit the number of processes within a container.</p>

<p>Note: Ulimit changes apply after container restart.</p>
 <h3><b>--unsetenv</b>=<i>env</i></h3>
<p>Unset environment variables from the container.</p>

<p>Note that the env updates only affect the main container process after the next start.</p>
 <h2>EXAMPLES</h2>
<p>Update a container with a new cpu quota and period:</p>

<pre>podman update --cpus=0.5 ctrID
</pre>

<p>Update the latest container with a new cpu value:</p>

<pre>podman update --latest --cpus=1
</pre>

<p>Update a container's ulimit:</p>

<pre>podman update --ulimit nofile=1024:1024 ctrID
</pre>

<p>Update a container with multiple options at ones:</p>

<pre>podman update --cpus 5 --cpuset-cpus 0 --cpu-shares 123 --cpuset-mems 0 \  
  --memory 1G --memory-swap 2G --memory-reservation 2G \  
  --blkio-weight-device /dev/sda:123 --blkio-weight 123 \  
  --device-read-bps /dev/sda:10mb --device-write-bps /dev/sda:10mb \  
  --device-read-iops /dev/sda:1000 --device-write-iops /dev/sda:1000 \  
  --pids-limit 123 ctrID
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-create(1)</b>, <b>podman-run(1)</b></p>
 <h2>HISTORY</h2>
<p>June 2025, Latest option added by Hayato Kihara kai.21banana@gmail.com ⟨mailto:kai.21banana@gmail.com⟩ August 2022, Originally written by Charlie Doern cdoern@redhat.com ⟨mailto:cdoern@redhat.com⟩</p>
