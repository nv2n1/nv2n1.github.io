---

title: "docker-service-update(1)"
name: "docker-service-update"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-service-update/"
description: "docker-service-update – Update a service"
---

<p> docker-service-update &#8211; Update a service </p>
<h2>SYNOPSIS</h2>
<p> <code>docker service update [OPTIONS] SERVICE</code> </p>
<h2>DESCRIPTION</h2>
<p> Update a service </p>
<h2>OPTIONS</h2>
<p> <code>--args</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Service command args</p>
<p> <code>--cap-add</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Add Linux capabilities</p>
<p> <code>--cap-drop</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Drop Linux capabilities</p>
<p> <code>--config-add</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Add or update a config file on a service</p>
<p> <code>--config-rm</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Remove a configuration file</p>
<p> <code>--constraint-add</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Add or update a placement constraint</p>
<p> <code>--constraint-rm</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Remove a constraint</p>
<p> <code>--container-label-add</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Add or update a container label</p>
<p> <code>--container-label-rm</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Remove a container label by its key</p>
<p> <code>--credential-spec</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Credential spec for managed service account (Windows only)</p>
<p> <code>-d</code>, <code>--detach</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Exit immediately instead of waiting for the service to converge</p>
<p> <code>--dns-add</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Add or update a custom DNS server</p>
<p> <code>--dns-option-add</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Add or update a DNS option</p>
<p> <code>--dns-option-rm</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Remove a DNS option</p>
<p> <code>--dns-rm</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Remove a custom DNS server</p>
<p> <code>--dns-search-add</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Add or update a custom DNS search domain</p>
<p> <code>--dns-search-rm</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Remove a DNS search domain</p>
<p> <code>--endpoint-mode</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Endpoint mode (vip or dnsrr)</p>
<p> <code>--entrypoint</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Overwrite the default ENTRYPOINT of the image</p>
<p> <code>--env-add</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Add or update an environment variable</p>
<p> <code>--env-rm</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Remove an environment variable</p>
<p> <code>--force</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Force update even if no changes require it</p>
<p> <code>--generic-resource-add</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Add a Generic resource</p>
<p> <code>--generic-resource-rm</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Remove a Generic resource</p>
<p> <code>--group-add</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Add an additional supplementary user group to the container</p>
<p> <code>--group-rm</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Remove a previously added supplementary user group from the container</p>
<p> <code>--health-cmd</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Command to run to check health</p>
<p> <code>--health-interval</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Time between running the check (ms|s|m|h)</p>
<p> <code>--health-retries</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Consecutive failures needed to report unhealthy</p>
<p> <code>--health-start-period</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Start period for the container to initialize before counting retries towards unstable (ms|s|m|h)</p>
<p> <code>--health-timeout</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Maximum time to allow one check to run (ms|s|m|h)</p>
<p> <code>-h</code>, <code>--help</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>help for update</p>
<p> <code>--host-add</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Add a custom host-to-IP mapping (host:ip)</p>
<p> <code>--host-rm</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Remove a custom host-to-IP mapping (host:ip)</p>
<p> <code>--hostname</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Container hostname</p>
<p> <code>--image</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Service image tag</p>
<p> <code>--init</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Use an init inside each service container to forward signals and reap processes</p>
<p> <code>--isolation</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Service container isolation mode</p>
<p> <code>--label-add</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Add or update a service label</p>
<p> <code>--label-rm</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Remove a label by its key</p>
<p> <code>--limit-cpu</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Limit CPUs</p>
<p> <code>--limit-memory</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Limit Memory</p>
<p> <code>--limit-pids</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Limit maximum number of processes (default 0 = unlimited)</p>
<p> <code>--log-driver</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Logging driver for service</p>
<p> <code>--log-opt</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Logging driver options</p>
<p> <code>--max-concurrent</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Number of job tasks to run concurrently (default equal to &#8211;replicas)</p>
<p> <code>--mount-add</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Add or update a mount on a service</p>
<p> <code>--mount-rm</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Remove a mount by its target path</p>
<p> <code>--network-add</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Add a network</p>
<p> <code>--network-rm</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Remove a network</p>
<p> <code>--no-healthcheck</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Disable any container-specified HEALTHCHECK</p>
<p> <code>--no-resolve-image</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Do not query the registry to resolve image digest and supported platforms</p>
<p> <code>--placement-pref-add</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Add a placement preference</p>
<p> <code>--placement-pref-rm</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Remove a placement preference</p>
<p> <code>--publish-add</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Add or update a published port</p>
<p> <code>--publish-rm</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Remove a published port by its target port</p>
<p> <code>-q</code>, <code>--quiet</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Suppress progress output</p>
<p> <code>--read-only</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Mount the container&#8217;s root filesystem as read only</p>
<p> <code>--replicas</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Number of tasks</p>
<p> <code>--replicas-max-per-node</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Maximum number of tasks per node (default 0 = unlimited)</p>
<p> <code>--reserve-cpu</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Reserve CPUs</p>
<p> <code>--reserve-memory</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Reserve Memory</p>
<p> <code>--restart-condition</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Restart when condition is met (&quot;none&quot;|&quot;on-failure&quot;|&quot;any&quot;)</p>
<p> <code>--restart-delay</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Delay between restart attempts (ns|us|ms|s|m|h)</p>
<p> <code>--restart-max-attempts</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Maximum number of restarts before giving up</p>
<p> <code>--restart-window</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Window used to evaluate the restart policy (ns|us|ms|s|m|h)</p>
<p> <code>--rollback</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Rollback to previous specification</p>
<p> <code>--rollback-delay</code>=0s <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Delay between task rollbacks (ns|us|ms|s|m|h)</p>
<p> <code>--rollback-failure-action</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Action on rollback failure (&quot;pause&quot;|&quot;continue&quot;)</p>
<p> <code>--rollback-max-failure-ratio</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Failure rate to tolerate during a rollback</p>
<p> <code>--rollback-monitor</code>=0s <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Duration after each task rollback to monitor for failure (ns|us|ms|s|m|h)</p>
<p> <code>--rollback-order</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Rollback order (&quot;start-first&quot;|&quot;stop-first&quot;)</p>
<p> <code>--rollback-parallelism</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Maximum number of tasks rolled back simultaneously (0 to roll back all at once)</p>
<p> <code>--secret-add</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Add or update a secret on a service</p>
<p> <code>--secret-rm</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Remove a secret</p>
<p> <code>--stop-grace-period</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Time to wait before force killing a container (ns|us|ms|s|m|h)</p>
<p> <code>--stop-signal</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Signal to stop the container</p>
<p> <code>--sysctl-add</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Add or update a Sysctl option</p>
<p> <code>--sysctl-rm</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Remove a Sysctl option</p>
<p> <code>-t</code>, <code>--tty</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Allocate a pseudo-TTY</p>
<p> <code>--ulimit-add</code>=[] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Add or update a ulimit option</p>
<p> <code>--ulimit-rm</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Remove a ulimit option</p>
<p> <code>--update-delay</code>=0s <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Delay between updates (ns|us|ms|s|m|h)</p>
<p> <code>--update-failure-action</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Action on update failure (&quot;pause&quot;|&quot;continue&quot;|&quot;rollback&quot;)</p>
<p> <code>--update-max-failure-ratio</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Failure rate to tolerate during an update</p>
<p> <code>--update-monitor</code>=0s <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Duration after each task update to monitor for failure (ns|us|ms|s|m|h)</p>
<p> <code>--update-order</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Update order (&quot;start-first&quot;|&quot;stop-first&quot;)</p>
<p> <code>--update-parallelism</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Maximum number of tasks updated simultaneously (0 to update all at once)</p>
<p> <code>-u</code>, <code>--user</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Username or UID (format: [:])</p>
<p> <code>--with-registry-auth</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Send registry authentication details to swarm agents</p>
<p> <code>-w</code>, <code>--workdir</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Working directory inside the container</p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-docker-service/">docker-service</a>(1)</code> </p>
