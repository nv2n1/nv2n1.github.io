---

title: "docker-service-update(1)"
name: "docker-service-update"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-service-update/"
description: "docker-service-update – Update a service"
---

<p>docker-service-update – Update a service</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker service update [OPTIONS] SERVICE</code></pre><h2>DESCRIPTION</h2>
<p>Update a service</p>

 <h2>OPTIONS</h2>
<p><b>--args</b>= 	Service command args</p>

<p><b>--cap-add</b>= 	Add Linux capabilities</p>

<p><b>--cap-drop</b>= 	Drop Linux capabilities</p>

<p><b>--config-add</b>= 	Add or update a config file on a service</p>

<p><b>--config-rm</b>= 	Remove a configuration file</p>

<p><b>--constraint-add</b>= 	Add or update a placement constraint</p>

<p><b>--constraint-rm</b>= 	Remove a constraint</p>

<p><b>--container-label-add</b>= 	Add or update a container label</p>

<p><b>--container-label-rm</b>= 	Remove a container label by its key</p>

<p><b>--credential-spec</b>= 	Credential spec for managed service account (Windows only)</p>

<p><b>-d</b>, <b>--detach</b>[=false] 	Exit immediately instead of waiting for the service to converge</p>

<p><b>--dns-add</b>= 	Add or update a custom DNS server</p>

<p><b>--dns-option-add</b>= 	Add or update a DNS option</p>

<p><b>--dns-option-rm</b>= 	Remove a DNS option</p>

<p><b>--dns-rm</b>= 	Remove a custom DNS server</p>

<p><b>--dns-search-add</b>= 	Add or update a custom DNS search domain</p>

<p><b>--dns-search-rm</b>= 	Remove a DNS search domain</p>

<p><b>--endpoint-mode</b>=&quot;&quot; 	Endpoint mode (vip or dnsrr)</p>

<p><b>--entrypoint</b>= 	Overwrite the default ENTRYPOINT of the image</p>

<p><b>--env-add</b>= 	Add or update an environment variable</p>

<p><b>--env-rm</b>= 	Remove an environment variable</p>

<p><b>--force</b>[=false] 	Force update even if no changes require it</p>

<p><b>--generic-resource-add</b>= 	Add a Generic resource</p>

<p><b>--generic-resource-rm</b>= 	Remove a Generic resource</p>

<p><b>--group-add</b>= 	Add an additional supplementary user group to the container</p>

<p><b>--group-rm</b>= 	Remove a previously added supplementary user group from the container</p>

<p><b>--health-cmd</b>=&quot;&quot; 	Command to run to check health</p>

<p><b>--health-interval</b>= 	Time between running the check (ms|s|m|h)</p>

<p><b>--health-retries</b>=0 	Consecutive failures needed to report unhealthy</p>

<p><b>--health-start-interval</b>= 	Time between running the check during the start period (ms|s|m|h)</p>

<p><b>--health-start-period</b>= 	Start period for the container to initialize before counting retries towards unstable (ms|s|m|h)</p>

<p><b>--health-timeout</b>= 	Maximum time to allow one check to run (ms|s|m|h)</p>

<p><b>--host-add</b>= 	Add a custom host-to-IP mapping (&quot;host:ip&quot;)</p>

<p><b>--host-rm</b>= 	Remove a custom host-to-IP mapping (&quot;host:ip&quot;)</p>

<p><b>--hostname</b>=&quot;&quot; 	Container hostname</p>

<p><b>--image</b>=&quot;&quot; 	Service image tag</p>

<p><b>--init</b>[=false] 	Use an init inside each service container to forward signals and reap processes</p>

<p><b>--isolation</b>=&quot;&quot; 	Service container isolation mode</p>

<p><b>--label-add</b>= 	Add or update a service label</p>

<p><b>--label-rm</b>= 	Remove a label by its key</p>

<p><b>--limit-cpu</b>= 	Limit CPUs</p>

<p><b>--limit-memory</b>=0 	Limit Memory</p>

<p><b>--limit-pids</b>=0 	Limit maximum number of processes (default 0 = unlimited)</p>

<p><b>--log-driver</b>=&quot;&quot; 	Logging driver for service</p>

<p><b>--log-opt</b>= 	Logging driver options</p>

<p><b>--max-concurrent</b>= 	Number of job tasks to run concurrently (default equal to --replicas)</p>

<p><b>--memory-swap</b>=0 	Swap Bytes (-1 for unlimited)</p>

<p><b>--memory-swappiness</b>=-1 	Tune memory swappiness (0-100), -1 to reset to default</p>

<p><b>--mount-add</b>= 	Add or update a mount on a service</p>

<p><b>--mount-rm</b>= 	Remove a mount by its target path</p>

<p><b>--network-add</b>= 	Add a network</p>

<p><b>--network-rm</b>= 	Remove a network</p>

<p><b>--no-healthcheck</b>[=false] 	Disable any container-specified HEALTHCHECK</p>

<p><b>--no-resolve-image</b>[=false] 	Do not query the registry to resolve image digest and supported platforms</p>

<p><b>--oom-score-adj</b>=0 	Tune host's OOM preferences (-1000 to 1000)</p>

<p><b>--placement-pref-add</b>= 	Add a placement preference</p>

<p><b>--placement-pref-rm</b>= 	Remove a placement preference</p>

<p><b>--publish-add</b>= 	Add or update a published port</p>

<p><b>--publish-rm</b>= 	Remove a published port by its target port</p>

<p><b>-q</b>, <b>--quiet</b>[=false] 	Suppress progress output</p>

<p><b>--read-only</b>[=false] 	Mount the container's root filesystem as read only</p>

<p><b>--replicas</b>= 	Number of tasks</p>

<p><b>--replicas-max-per-node</b>=0 	Maximum number of tasks per node (default 0 = unlimited)</p>

<p><b>--reserve-cpu</b>= 	Reserve CPUs</p>

<p><b>--reserve-memory</b>=0 	Reserve Memory</p>

<p><b>--restart-condition</b>=&quot;&quot; 	Restart when condition is met (&quot;none&quot;, &quot;on-failure&quot;, &quot;any&quot;)</p>

<p><b>--restart-delay</b>= 	Delay between restart attempts (ns|us|ms|s|m|h)</p>

<p><b>--restart-max-attempts</b>= 	Maximum number of restarts before giving up</p>

<p><b>--restart-window</b>= 	Window used to evaluate the restart policy (ns|us|ms|s|m|h)</p>

<p><b>--rollback</b>[=false] 	Rollback to previous specification</p>

<p><b>--rollback-delay</b>=0s 	Delay between task rollbacks (ns|us|ms|s|m|h)</p>

<p><b>--rollback-failure-action</b>=&quot;&quot; 	Action on rollback failure (&quot;pause&quot;, &quot;continue&quot;)</p>

<p><b>--rollback-max-failure-ratio</b>=0 	Failure rate to tolerate during a rollback</p>

<p><b>--rollback-monitor</b>=0s 	Duration after each task rollback to monitor for failure (ns|us|ms|s|m|h)</p>

<p><b>--rollback-order</b>=&quot;&quot; 	Rollback order (&quot;start-first&quot;, &quot;stop-first&quot;)</p>

<p><b>--rollback-parallelism</b>=0 	Maximum number of tasks rolled back simultaneously (0 to roll back all at once)</p>

<p><b>--secret-add</b>= 	Add or update a secret on a service</p>

<p><b>--secret-rm</b>= 	Remove a secret</p>

<p><b>--stop-grace-period</b>= 	Time to wait before force killing a container (ns|us|ms|s|m|h)</p>

<p><b>--stop-signal</b>=&quot;&quot; 	Signal to stop the container</p>

<p><b>--sysctl-add</b>= 	Add or update a Sysctl option</p>

<p><b>--sysctl-rm</b>= 	Remove a Sysctl option</p>

<p><b>-t</b>, <b>--tty</b>[=false] 	Allocate a pseudo-TTY</p>

<p><b>--ulimit-add</b>=[] 	Add or update a ulimit option</p>

<p><b>--ulimit-rm</b>= 	Remove a ulimit option</p>

<p><b>--update-delay</b>=0s 	Delay between updates (ns|us|ms|s|m|h)</p>

<p><b>--update-failure-action</b>=&quot;&quot; 	Action on update failure (&quot;pause&quot;, &quot;continue&quot;, &quot;rollback&quot;)</p>

<p><b>--update-max-failure-ratio</b>=0 	Failure rate to tolerate during an update</p>

<p><b>--update-monitor</b>=0s 	Duration after each task update to monitor for failure (ns|us|ms|s|m|h)</p>

<p><b>--update-order</b>=&quot;&quot; 	Update order (&quot;start-first&quot;, &quot;stop-first&quot;)</p>

<p><b>--update-parallelism</b>=0 	Maximum number of tasks updated simultaneously (0 to update all at once)</p>

<p><b>-u</b>, <b>--user</b>=&quot;&quot; 	Username or UID (format: [:])</p>

<p><b>--with-registry-auth</b>[=false] 	Send registry authentication details to swarm agents</p>

<p><b>-w</b>, <b>--workdir</b>=&quot;&quot; 	Working directory inside the container</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker-service/">docker-service</a>(1)</b></p>
