---
title: "Minion::Worker(3)"
name: "minion-worker"
section: "3"
letter: "m"
url: "/docs/linux/man/3-minion-worker/"
description: "Minion::Worker – Minion worker"
---

<p>Minion::Worker – Minion worker</p> <h2>SYNOPSIS</h2>
<pre><code>  use Minion::Worker;
  my $worker = Minion::Worker-&gt;new(minion =&gt; $minion);</code></pre><h2>DESCRIPTION</h2>
<p>Minion::Worker performs jobs for Minion.</p> <h2>WORKER SIGNALS</h2>
<p>The Minion::Worker process can be controlled at runtime with the following signals.</p> <h3>INT, TERM</h3>
<p>Stop gracefully after finishing the current jobs.</p> <h3>QUIT</h3>
<p>Stop immediately without finishing the current jobs.</p> <h2>JOB SIGNALS</h2>
<p>The job processes spawned by the Minion::Worker process can be controlled at runtime with the following signals.</p> <h3>INT, TERM</h3>
<p>This signal starts out with the operating system default and allows for jobs to install a custom signal handler to stop gracefully.</p> <h3>USR1, USR2</h3>
<p>These signals start out being ignored and allow for jobs to install custom signal handlers.</p> <h2>EVENTS</h2>
<p>Minion::Worker inherits all events from Mojo::EventEmitter and can emit the following new ones.</p> <h3>busy</h3>
<pre>  $worker-&gt;on(busy =&gt; sub ($worker) {
    ...
  });
</pre>
<p>Emitted in the worker process when it is performing the maximum number of jobs in parallel.</p>

<pre>  $worker-&gt;on(busy =&gt; sub ($worker) {
    my $max = $worker-&gt;status-&gt;{jobs};
    say &quot;Performing $max jobs.&quot;;
  });
</pre> <h3>dequeue</h3>
<pre>  $worker-&gt;on(dequeue =&gt; sub ($worker, $job) {
    ...
  });
</pre>
<p>Emitted in the worker process after a job has been dequeued.</p>

<pre>  $worker-&gt;on(dequeue =&gt; sub ($worker, $job) {
    my $id = $job-&gt;id;
    say &quot;Job $id has been dequeued.&quot;;
  });
</pre> <h3>wait</h3>
<pre>  $worker-&gt;on(wait =&gt; sub ($worker) {
    ...
  });
</pre>
<p>Emitted in the worker process before it tries to dequeue a job.</p>

<pre>  $worker-&gt;on(wait =&gt; sub ($worker) {
    my $max = $worker-&gt;status-&gt;{dequeue_timeout};
    say &quot;Waiting up to $max seconds for a new job.&quot;;
  });
</pre> <h2>ATTRIBUTES</h2>
<p>Minion::Worker implements the following attributes.</p> <h3>commands</h3>
<pre>  my $commands = $worker-&gt;commands;
  $worker      = $worker-&gt;commands({jobs =&gt; sub {...}});
</pre>
<p>Registered worker remote control commands.</p> <h3>id</h3>
<pre>  my $id  = $worker-&gt;id;
  $worker = $worker-&gt;id($id);
</pre>
<p>Worker id.</p> <h3>minion</h3>
<pre>  my $minion = $worker-&gt;minion;
  $worker    = $worker-&gt;minion(Minion-&gt;new);
</pre>
<p>Minion object this worker belongs to.</p> <h3>status</h3>
<pre>  my $status = $worker-&gt;status;
  $worker    = $worker-&gt;status({queues =&gt; ['default', 'important']);
</pre>
<p>Status information to configure workers started with &quot;run&quot; and to share every time &quot;register&quot; is called.</p> <h2>METHODS</h2>
<p>Minion::Worker inherits all methods from Mojo::EventEmitter and implements the following new ones.</p> <h3>add_command</h3>
<pre>  $worker = $worker-&gt;add_command(jobs =&gt; sub {...});
</pre>
<p>Register a worker remote control command.</p>

<pre>  $worker-&gt;add_command(foo =&gt; sub ($worker, @args) {
    ...
  });
</pre> <h3>dequeue</h3>
<pre>  my $job = $worker-&gt;dequeue(0.5);
  my $job = $worker-&gt;dequeue(0.5 =&gt; {queues =&gt; ['important']});
</pre>
<p>Wait a given amount of time in seconds for a job, dequeue Minion::Job object and transition from &quot;inactive&quot; to &quot;active&quot; state, or return &quot;undef&quot; if queues were empty.</p>
<p>These options are currently available:</p>
<dl> 
<dt>id</dt> 
<dd> <pre>  id =&gt; '10023'
    </pre> <p>Dequeue a specific job.</p> </dd> 
<dt>min_priority</dt> 
<dd> <pre>  min_priority =&gt; 3
    </pre> <p>Do not dequeue jobs with a lower priority.</p> </dd> 
<dt>queues</dt> 
<dd> <pre>  queues =&gt; ['important']
    </pre> <p>One or more queues to dequeue jobs from, defaults to &quot;default&quot;.</p> </dd> 
<dt>tasks</dt> 
<dd> <pre>  tasks =&gt; ['foo', 'bar']
    </pre> <p>One or more tasks to dequeue jobs from, defaults to all tasks.</p> </dd>
</dl> <h3>info</h3>
<pre>  my $info = $worker-&gt;info;
</pre>
<p>Get worker information.</p>

<pre>  # Check worker host
  my $host = $worker-&gt;info-&gt;{host};
</pre>
<p>These fields are currently available:</p>
<dl> 
<dt>host</dt> 
<dd> <pre>  host =&gt; 'localhost'
    </pre> <p>Worker host.</p> </dd> 
<dt>jobs</dt> 
<dd> <pre>  jobs =&gt; ['10023', '10024', '10025', '10029']
    </pre> <p>Ids of jobs the worker is currently processing.</p> </dd> 
<dt>notified</dt> 
<dd> <pre>  notified =&gt; 784111777
    </pre> <p>Epoch time worker sent the last heartbeat.</p> </dd> 
<dt>pid</dt> 
<dd> <pre>  pid =&gt; 12345
    </pre> <p>Process id of worker.</p> </dd> 
<dt>started</dt> 
<dd> <pre>  started =&gt; 784111777
    </pre> <p>Epoch time worker was started.</p> </dd> 
<dt>status</dt> 
<dd> <pre>  status =&gt; {queues =&gt; ['default', 'important']}
    </pre> <p>Hash reference with whatever status information the worker would like to share.</p> </dd>
</dl> <h3>new</h3>
<pre>  my $worker = Minion::Worker-&gt;new;
  my $worker = Minion::Worker-&gt;new(status =&gt; {foo =&gt; 'bar'});
  my $worker = Minion::Worker-&gt;new({status =&gt; {foo =&gt; 'bar'}});
</pre>
<p>Construct a new Minion::Worker object and subscribe to &quot;busy&quot; event with default handler that sleeps for one second.</p> <h3>process_commands</h3>
<pre>  $worker = $worker-&gt;process_commands;
</pre>
<p>Process worker remote control commands.</p> <h3>register</h3>
<pre>  $worker = $worker-&gt;register;
</pre>
<p>Register worker or send heartbeat to show that this worker is still alive.</p> <h3>run</h3>
<pre>  $worker-&gt;run;
</pre>
<p>Run worker and wait for &quot;WORKER SIGNALS&quot;.</p>

<pre>  # Start a worker for a special named queue
  my $worker = $minion-&gt;worker;
  $worker-&gt;status-&gt;{queues} = ['important'];
  $worker-&gt;run;
</pre>
<p>These &quot;status&quot; options are currently available:</p>
<dl> 
<dt>command_interval</dt> 
<dd> <pre>  command_interval =&gt; 20
    </pre> <p>Worker remote control command interval, defaults to 10.</p> </dd> 
<dt>dequeue_timeout</dt> 
<dd> <pre>  dequeue_timeout =&gt; 5
    </pre> <p>Maximum amount time in seconds to wait for a job, defaults to 5.</p> </dd> 
<dt>heartbeat_interval</dt> 
<dd> <pre>  heartbeat_interval =&gt; 60
    </pre> <p>Heartbeat interval, defaults to 300.</p> </dd> 
<dt>jobs</dt> 
<dd> <pre>  jobs =&gt; 12
    </pre> <p>Maximum number of jobs to perform parallel in forked worker processes (not including spare processes), defaults to 4.</p> </dd> 
<dt>queues</dt> 
<dd> <pre>  queues =&gt; ['test']
    </pre> <p>One or more queues to get jobs from, defaults to &quot;default&quot;.</p> </dd> 
<dt>repair_interval</dt> 
<dd> <pre>  repair_interval =&gt; 3600
    </pre> <p>Repair interval, up to half of this value can be subtracted randomly to make sure not all workers repair at the same time, defaults to 21600 (6 hours).</p> </dd> 
<dt>spare</dt> 
<dd> <pre>  spare =&gt; 2
    </pre> <p>Number of spare worker processes to reserve for high priority jobs, defaults to 1.</p> </dd> 
<dt>spare_min_priority</dt> 
<dd> <pre>  spare_min_priority =&gt; 7
    </pre> <p>Minimum priority of jobs to use spare worker processes for, defaults to 1.</p> </dd>
</dl>
<p>These remote control &quot;commands&quot; are currently available:</p>
<dl> 
<dt>jobs</dt> 
<dd> <pre>  $minion-&gt;broadcast('jobs', [10]);
  $minion-&gt;broadcast('jobs', [10], [$worker_id]);
    </pre> <p>Instruct one or more workers to change the number of jobs to perform concurrently. Setting this value to 0 will effectively pause the worker. That means all current jobs will be finished, but no new ones accepted, until the number is increased again.</p> </dd> 
<dt>kill</dt> 
<dd> <pre>  $minion-&gt;broadcast('kill', ['INT', 10025]);
  $minion-&gt;broadcast('kill', ['INT', 10025], [$worker_id]);
    </pre> <p>Instruct one or more workers to send a signal to a job that is currently being performed. This command will be ignored by workers that do not have a job matching the id. That means it is safe to broadcast this command to all workers.</p> </dd> 
<dt>stop</dt> 
<dd> <pre>  $minion-&gt;broadcast('stop', [10025]);
  $minion-&gt;broadcast('stop', [10025], [$worker_id]);
    </pre> <p>Instruct one or more workers to stop a job that is currently being performed immediately. This command will be ignored by workers that do not have a job matching the id. That means it is safe to broadcast this command to all workers.</p> </dd>
</dl> <h3>unregister</h3>
<pre>  $worker = $worker-&gt;unregister;
</pre>
<p>Unregister worker.</p> <h2>SEE ALSO</h2>
<p>Minion, Minion::Guide, &lt;https://minion.pm&gt;, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
