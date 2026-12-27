---
title: "ocf_heartbeat_podman-etcd(7)"
name: "ocf_heartbeat_podman-etcd"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_podman-etcd/"
description: "ocf_heartbeat_podman-etcd – Podman etcd container resource agent."
---

<p>ocf_heartbeat_podman-etcd – Podman etcd container resource agent.</p> <h2>SYNOPSIS</h2>
<pre><code>podman-etcd [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>The podman-etcd HA resource agent creates and launches a etcd podman container based off a supplied podman image. Containers managed by this agent are both created and removed upon the agent's start and stop actions.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>pod_manifest</b></p>
<p>The Pod manifest with the configuration for Etcd.</p><p>(optional, string, default &quot;/etc/kubernetes/static-pod-resources/etcd-certs/configmaps/external-etcd-pod/pod.yaml&quot;)</p> <p><b>etcd_certs_dir</b></p>
<p>The Etcd certificates directory mounted into the etcd container. The agent will monitor this directory for changes and restart the etcd container if the certificates have changed.</p><p>(optional, string, default &quot;/etc/kubernetes/static-pod-resources/etcd-certs&quot;)</p> <p><b>image</b></p>
<p>The podman image to base this container off of.</p><p>(optional, string, default &quot;default&quot;)</p> <p><b>name</b></p>
<p>The name to give the created container. By default this will be that resource's instance name.</p><p>(optional, string, default &quot;etcd&quot;)</p> <p><b>node_ip_map</b></p>
<p>A mapping of node names to IPs.</p><p>This takes the form of: n1:ip1;n2:ip2</p>
<p>where the etcd container on n1 would have IP ip1</p>
<p>(required, string, no default)</p> <p><b>nic</b></p>
<p>Network interface to lookup interface for host.</p><p>(optional, string, default &quot;br-ex&quot;)</p> <p><b>authfile</b></p>
<p>Path of the authentication file.</p><p>The file is created by podman login.</p>
<p>(optional, string, default &quot;/var/lib/kubelet/config.json&quot;)</p> <p><b>allow_pull</b></p>
<p>Allow the image to be pulled from the configured podman registry when the image does not exist locally. NOTE, this can drastically increase the time required to start the container if the image repository is pulled over the network.</p><p>(optional, boolean, default 1)</p> <p><b>run_opts</b></p>
<p>Add options to be appended to the 'podman run' command which is used when creating the container during the start action. This option allows users to do things such as setting a custom entry point and injecting environment variables into the newly created container. Note the '-d' option is supplied regardless of this value to force containers to run in the background.</p><p>NOTE: Do not explicitly specify the --name argument in the run_opts. This agent will set --name using either the resource's instance or the name provided in the 'name' argument of this agent.</p>
<p>(optional, string, no default)</p> <p><b>run_cmd</b></p>
<p>Specify a command to launch within the container once it has initialized.</p><p>(optional, string, no default)</p> <p><b>run_cmd_opts</b></p>
<p>Options to be added to the 'run_cmd'.</p><p>(optional, string, no default)</p> <p><b>mount_points</b></p>
<p>A comma separated list of directories that the container is expecting to use. The agent will ensure they exist by running 'mkdir -p'</p><p>(optional, string, no default)</p> <p><b>monitor_cmd</b></p>
<p>Specify the full path of a command to launch within the container to check the health of the container. This command must return 0 to indicate that the container is healthy. A non-zero return code will indicate that the container has failed and should be recovered.</p><p>Note: Using this method for monitoring processes inside a container is not recommended, as containerd tries to track processes running inside the container and does not deal well with many short-lived processes being spawned. Ensure that your container monitors its own processes and terminates on fatal error rather than invoking a command from the outside.</p>
<p>(optional, string, no default)</p> <p><b>force_kill</b></p>
<p>Kill a container immediately rather than waiting for it to gracefully shutdown</p><p>(optional, boolean, no default)</p> <p><b>reuse</b></p>
<p>Allow the container to be reused once it is stopped. By default, containers get removed once they are stopped. Enable this option to have the particular one persist when this happens.</p><p>(optional, boolean, default 0)</p> <p><b>drop_in_dependency</b></p>
<p>Use transient drop-in files to add extra dependencies to the systemd scopes associated to the container. During reboot, this prevents systemd to stop the container before pacemaker.</p><p>(optional, boolean, no default)</p> <p><b>oom</b></p>
<p>Tune the host's Out-Of-Memory (OOM) preferences for containers (accepts values from -1000 to 1000). Default to same OOM score as system-node-critical https://kubernetes.io/docs/concepts/scheduling-eviction/node-pressure-eviction/#node-out-of-memory-behavior</p><p>(optional, integer, default -997)</p> <p><b>config_location</b></p>
<p>The directory where the resource agent stores its state files, such as the generated etcd configuration and a copy of the pod manifest.</p><p>(optional, string, default &quot;/var/lib/etcd&quot;)</p> <p><b>backup_location</b></p>
<p>The directory where the resource agent stores its backups.</p><p>(optional, string, default &quot;/var/lib/etcd&quot;)</p> <p><b>max_backup_snapshots</b></p>
<p>Maximum number of etcd database snapshots to retain. When a new snapshot is created, older snapshots will be automatically removed to maintain this limit. This helps control storage usage while ensuring recent backups are available for recovery. Set max_backup_snapshots=0 to disable backups.</p><p>(optional, integer, default 3)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 600s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 90s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 25s. Suggested interval: 30s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 30s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a podman-etcd resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_podman-etcd ocf:heartbeat:podman-etcd \
  params \
    node_ip_map=<i>string</i> \
  op monitor timeout=&quot;25s&quot; interval=&quot;30s&quot; depth=&quot;0&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a podman-etcd resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_podman-etcd ocf:heartbeat:podman-etcd \
  node_ip_map=<i>string</i> \
  op monitor timeout=&quot;25s&quot; interval=&quot;30s&quot; OCF_CHECK_LEVEL=&quot;0&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
