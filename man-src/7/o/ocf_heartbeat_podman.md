---
title: "ocf_heartbeat_podman(7)"
name: "ocf_heartbeat_podman"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_podman/"
description: "ocf_heartbeat_podman – Podman container resource agent."
---

<p>ocf_heartbeat_podman – Podman container resource agent.</p> <h2>SYNOPSIS</h2>
<pre><code>podman [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>The podman HA resource agent creates and launches a podman container based off a supplied podman image. Containers managed by this agent are both created and removed upon the agent's start and stop actions.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>image</b></p>
<p>The podman image to base this container off of.</p><p>(required, string, no default)</p> <p><b>name</b></p>
<p>The name to give the created container. By default this will be that resource's instance name.</p><p>(optional, string, no default)</p> <p><b>allow_pull</b></p>
<p>Allow the image to be pulled from the configured podman registry when the image does not exist locally. NOTE, this can drastically increase the time required to start the container if the image repository is pulled over the network.</p><p>(optional, boolean, no default)</p> <p><b>run_opts</b></p>
<p>Add options to be appended to the 'podman run' command which is used when creating the container during the start action. This option allows users to do things such as setting a custom entry point and injecting environment variables into the newly created container. Note the '-d' option is supplied regardless of this value to force containers to run in the background.</p><p>NOTE: Do not explicitly specify the --name argument in the run_opts. This agent will set --name using either the resource's instance or the name provided in the 'name' argument of this agent.</p>
<p>(optional, string, no default)</p> <p><b>run_cmd</b></p>
<p>Specify a command to launch within the container once it has initialized.</p><p>(optional, string, no default)</p> <p><b>mount_points</b></p>
<p>A comma separated list of directories that the container is expecting to use. The agent will ensure they exist by running 'mkdir -p'</p><p>(optional, string, no default)</p> <p><b>monitor_cmd</b></p>
<p>Specify the full path of a command to launch within the container to check the health of the container. This command must return 0 to indicate that the container is healthy. A non-zero return code will indicate that the container has failed and should be recovered.</p><p>Note: Using this method for monitoring processes inside a container is not recommended, as containerd tries to track processes running inside the container and does not deal well with many short-lived processes being spawned. Ensure that your container monitors its own processes and terminates on fatal error rather than invoking a command from the outside.</p>
<p>(optional, string, no default)</p> <p><b>force_kill</b></p>
<p>Kill a container immediately rather than waiting for it to gracefully shutdown</p><p>(optional, boolean, no default)</p> <p><b>reuse</b></p>
<p>Allow the container to be reused once it is stopped. By default, containers get removed once they are stopped. Enable this option to have the particular one persist when this happens.</p><p>(optional, boolean, default 0)</p> <p><b>drop_in_dependency</b></p>
<p>Use transient drop-in files to add extra dependencies to the systemd scopes associated to the container. During reboot, this prevents systemd to stop the container before pacemaker.</p><p>(optional, boolean, no default)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 90s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 90s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 30s. Suggested interval: 30s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 30s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a podman resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_podman ocf:heartbeat:podman \
  params \
    image=<i>string</i> \
  op monitor timeout=&quot;30s&quot; interval=&quot;30s&quot; depth=&quot;0&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a podman resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_podman ocf:heartbeat:podman \
  image=<i>string</i> \
  op monitor timeout=&quot;30s&quot; interval=&quot;30s&quot; OCF_CHECK_LEVEL=&quot;0&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
