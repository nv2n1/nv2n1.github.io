---

title: "docker-service-create(1)"
name: "docker-service-create"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-service-create/"
description: "docker-service-create – Create a new service"
---

<p> docker-service-create &#8211; Create a new service </p>
<h2>SYNOPSIS</h2>
<p> <code>docker service create [OPTIONS] IMAGE [COMMAND] [ARG&#8230;]</code> </p>
<h2>DESCRIPTION</h2>
<p> Create a new service </p>
<h2>OPTIONS</h2>
<p> <code>--cap-add</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Add Linux capabilities</p>
<p> <code>--cap-drop</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Drop Linux capabilities</p>
<p> <code>--config</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Specify configurations to expose to the service</p>
<p> <code>--constraint</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Placement constraints</p>
<p> <code>--container-label</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Container labels</p>
<p> <code>--credential-spec</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Credential spec for managed service account (Windows only)</p>
<p> <code>-d</code>, <code>--detach</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Exit immediately instead of waiting for the service to converge</p>
<p> <code>--dns</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Set custom DNS servers</p>
<p> <code>--dns-option</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Set DNS options</p>
<p> <code>--dns-search</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Set custom DNS search domains</p>
<p> <code>--endpoint-mode</code>=&quot;vip&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Endpoint mode (vip or dnsrr)</p>
<p> <code>--entrypoint</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Overwrite the default ENTRYPOINT of the image</p>
<p> <code>-e</code>, <code>--env</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Set environment variables</p>
<p> <code>--env-file</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Read in a file of environment variables</p>
<p> <code>--generic-resource</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>User defined resources</p>
<p> <code>--group</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Set one or more supplementary user groups for the container</p>
<p> <code>--health-cmd</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Command to run to check health</p>
<p> <code>--health-interval</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Time between running the check (ms|s|m|h)</p>
<p> <code>--health-retries</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Consecutive failures needed to report unhealthy</p>
<p> <code>--health-start-period</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Start period for the container to initialize before counting retries towards unstable (ms|s|m|h)</p>
<p> <code>--health-timeout</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Maximum time to allow one check to run (ms|s|m|h)</p>
<p> <code>-h</code>, <code>--help</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>help for create</p>
<p> <code>--host</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Set one or more custom host-to-IP mappings (host:ip)</p>
<p> <code>--hostname</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Container hostname</p>
<p> <code>--init</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Use an init inside each service container to forward signals and reap processes</p>
<p> <code>--isolation</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Service container isolation mode</p>
<p> <code>-l</code>, <code>--label</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Service labels</p>
<p> <code>--limit-cpu</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Limit CPUs</p>
<p> <code>--limit-memory</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Limit Memory</p>
<p> <code>--limit-pids</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Limit maximum number of processes (default 0 = unlimited)</p>
<p> <code>--log-driver</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Logging driver for service</p>
<p> <code>--log-opt</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Logging driver options</p>
<p> <code>--max-concurrent</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Number of job tasks to run concurrently (default equal to &#8211;replicas)</p>
<p> <code>--mode</code>=&quot;replicated&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Service mode (replicated, global, replicated-job, or global-job)</p>
<p> <code>--mount</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Attach a filesystem mount to the service</p>
<p> <code>--name</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Service name</p>
<p> <code>--network</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Network attachments</p>
<p> <code>--no-healthcheck</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Disable any container-specified HEALTHCHECK</p>
<p> <code>--no-resolve-image</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Do not query the registry to resolve image digest and supported platforms</p>
<p> <code>--placement-pref</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Add a placement preference</p>
<p> <code>-p</code>, <code>--publish</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Publish a port as a node port</p>
<p> <code>-q</code>, <code>--quiet</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Suppress progress output</p>
<p> <code>--read-only</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Mount the container&#8217;s root filesystem as read only</p>
<p> <code>--replicas</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Number of tasks</p>
<p> <code>--replicas-max-per-node</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Maximum number of tasks per node (default 0 = unlimited)</p>
<p> <code>--reserve-cpu</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Reserve CPUs</p>
<p> <code>--reserve-memory</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Reserve Memory</p>
<p> <code>--restart-condition</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Restart when condition is met (&quot;none&quot;|&quot;on-failure&quot;|&quot;any&quot;) (default &quot;any&quot;)</p>
<p> <code>--restart-delay</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Delay between restart attempts (ns|us|ms|s|m|h) (default 5s)</p>
<p> <code>--restart-max-attempts</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Maximum number of restarts before giving up</p>
<p> <code>--restart-window</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Window used to evaluate the restart policy (ns|us|ms|s|m|h)</p>
<p> <code>--rollback-delay</code>=0s <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Delay between task rollbacks (ns|us|ms|s|m|h) (default 0s)</p>
<p> <code>--rollback-failure-action</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Action on rollback failure (&quot;pause&quot;|&quot;continue&quot;) (default &quot;pause&quot;)</p>
<p> <code>--rollback-max-failure-ratio</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Failure rate to tolerate during a rollback (default 0)</p>
<p> <code>--rollback-monitor</code>=0s <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Duration after each task rollback to monitor for failure (ns|us|ms|s|m|h) (default 5s)</p>
<p> <code>--rollback-order</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Rollback order (&quot;start-first&quot;|&quot;stop-first&quot;) (default &quot;stop-first&quot;)</p>
<p> <code>--rollback-parallelism</code>=1 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Maximum number of tasks rolled back simultaneously (0 to roll back all at once)</p>
<p> <code>--secret</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Specify secrets to expose to the service</p>
<p> <code>--stop-grace-period</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Time to wait before force killing a container (ns|us|ms|s|m|h) (default 10s)</p>
<p> <code>--stop-signal</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Signal to stop the container</p>
<p> <code>--sysctl</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Sysctl options</p>
<p> <code>-t</code>, <code>--tty</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Allocate a pseudo-TTY</p>
<p> <code>--ulimit</code>=[] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Ulimit options</p>
<p> <code>--update-delay</code>=0s <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Delay between updates (ns|us|ms|s|m|h) (default 0s)</p>
<p> <code>--update-failure-action</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Action on update failure (&quot;pause&quot;|&quot;continue&quot;|&quot;rollback&quot;) (default &quot;pause&quot;)</p>
<p> <code>--update-max-failure-ratio</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Failure rate to tolerate during an update (default 0)</p>
<p> <code>--update-monitor</code>=0s <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Duration after each task update to monitor for failure (ns|us|ms|s|m|h) (default 5s)</p>
<p> <code>--update-order</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Update order (&quot;start-first&quot;|&quot;stop-first&quot;) (default &quot;stop-first&quot;)</p>
<p> <code>--update-parallelism</code>=1 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Maximum number of tasks updated simultaneously (0 to update all at once)</p>
<p> <code>-u</code>, <code>--user</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Username or UID (format: [:])</p>
<p> <code>--with-registry-auth</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Send registry authentication details to swarm agents</p>
<p> <code>-w</code>, <code>--workdir</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Working directory inside the container</p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-docker-service/">docker-service</a>(1)</code> </p>
