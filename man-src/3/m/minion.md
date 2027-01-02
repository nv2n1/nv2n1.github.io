---
title: "Minion(3)"
name: "minion"
section: "3"
letter: "m"
url: "/docs/linux/man/3-minion/"
description: "Minion – Job queue"
---

<p>Minion – Job queue</p> <h2>SYNOPSIS</h2>
<pre><code>  use Minion;
  # Connect to backend
  my $minion = Minion-&gt;new(Pg =&gt; 'postgresql://postgres@/test');
  # Add tasks
  $minion-&gt;add_task(something_slow =&gt; sub ($job, @args) {
    sleep 5;
    say 'This is a background worker process.';
  });
  # Enqueue jobs
  $minion-&gt;enqueue(something_slow =&gt; ['foo', 'bar']);
  $minion-&gt;enqueue(something_slow =&gt; [1, 2, 3] =&gt; {priority =&gt; 5});
  # Perform jobs for testing
  $minion-&gt;enqueue(something_slow =&gt; ['foo', 'bar']);
  $minion-&gt;perform_jobs;
  # Start a worker to perform up to 12 jobs concurrently
  my $worker = $minion-&gt;worker;
  $worker-&gt;status-&gt;{jobs} = 12;
  $worker-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>Minion is a high performance job queue for the Perl programming language, with support for multiple named queues, priorities, high priority fast lane, delayed jobs, job dependencies, job progress, job results, retries with backoff, rate limiting, unique jobs, expiring jobs, statistics, distributed workers, parallel processing, autoscaling, remote control, Mojolicious &lt;https://mojolicious.org&gt; admin ui, resource leak protection and multiple backends (such as PostgreSQL &lt;https://www.postgresql.org&gt;).</p>
<p>Job queues allow you to process time and/or computationally intensive tasks in background processes, outside of the request/response lifecycle of web applications. Among those tasks you'll commonly find image resizing, spam filtering, HTTP downloads, building tarballs, warming caches and basically everything else you can imagine that's not super fast.</p>
<p>Take a look at our excellent documentation in Minion::Guide!</p> <h2>EXAMPLES</h2>
<p>This distribution also contains a great example application you can use for inspiration. The link checker &lt;https://github.com/mojolicious/minion/tree/main/examples/linkcheck&gt; will show you how to integrate background jobs into well-structured Mojolicious applications.</p> <h2>EVENTS</h2>
<p>Minion inherits all events from Mojo::EventEmitter and can emit the following new ones.</p> <h3>enqueue</h3>
<pre>  $minion-&gt;on(enqueue =&gt; sub ($minion, $id) {
    ...
  });
</pre>
<p>Emitted after a job has been enqueued, in the process that enqueued it.</p>

<pre>  $minion-&gt;on(enqueue =&gt; sub ($minion, $id) {
    say &quot;Job $id has been enqueued.&quot;;
  });
</pre> <h3>worker</h3>
<pre>  $minion-&gt;on(worker =&gt; sub ($minion, $worker) {
    ...
  });
</pre>
<p>Emitted in the worker process after it has been created.</p>

<pre>  $minion-&gt;on(worker =&gt; sub ($minion, $worker) {
    say &quot;Worker $$ started.&quot;;
  });
</pre> <h2>ATTRIBUTES</h2>
<p>Minion implements the following attributes.</p> <h3>app</h3>
<pre>  my $app = $minion-&gt;app;
  $minion = $minion-&gt;app(MyApp-&gt;new);
</pre>
<p>Application for job queue, defaults to a Mojo::HelloWorld object. Note that this attribute is weakened.</p> <h3>backend</h3>
<pre>  my $backend = $minion-&gt;backend;
  $minion     = $minion-&gt;backend(Minion::Backend::Pg-&gt;new);
</pre>
<p>Backend, usually a Minion::Backend::Pg object.</p> <h3>backoff</h3>
<pre>  my $cb  = $minion-&gt;backoff;
  $minion = $minion-&gt;backoff(sub {...});
</pre>
<p>A callback used to calculate the delay for automatically retried jobs, defaults to &quot;(retries ** 4) + 15&quot; (15, 16, 31, 96, 271, 640...), which means that roughly 25 attempts can be made in 21 days.</p>

<pre>  $minion-&gt;backoff(sub ($retries) {
    return ($retries ** 4) + 15 + int(rand 30);
  });
</pre> <h3>missing_after</h3>
<pre>  my $after = $minion-&gt;missing_after;
  $minion   = $minion-&gt;missing_after(172800);
</pre>
<p>Amount of time in seconds after which workers without a heartbeat will be considered missing and removed from the registry by &quot;repair&quot;, defaults to 1800 (30 minutes).</p> <h3>remove_after</h3>
<pre>  my $after = $minion-&gt;remove_after;
  $minion   = $minion-&gt;remove_after(86400);
</pre>
<p>Amount of time in seconds after which jobs that have reached the state &quot;finished&quot; and have no unresolved dependencies will be removed automatically by &quot;repair&quot;, defaults to 172800 (2 days). It is not recommended to set this value below 2 days.</p> <h3>stuck_after</h3>
<pre>  my $after = $minion-&gt;stuck_after;
  $minion   = $minion-&gt;stuck_after(86400);
</pre>
<p>Amount of time in seconds after which jobs that have not been processed will be considered stuck by &quot;repair&quot; and transition to the &quot;failed&quot; state, defaults to 172800 (2 days).</p> <h3>tasks</h3>
<pre>  my $tasks = $minion-&gt;tasks;
  $minion   = $minion-&gt;tasks({foo =&gt; sub {...}});
</pre>
<p>Registered tasks.</p> <h2>METHODS</h2>
<p>Minion inherits all methods from Mojo::EventEmitter and implements the following new ones.</p> <h3>add_task</h3>
<pre>  $minion = $minion-&gt;add_task(foo =&gt; sub {...});
  $minion = $minion-&gt;add_task(foo =&gt; 'MyApp::Task::Foo');
</pre>
<p>Register a task, which can be a closure or a custom Minion::Job subclass. Note that support for custom task classes is <b>EXPERIMENTAL</b> and might change without warning!</p>

<pre>  # Job with result
  $minion-&gt;add_task(add =&gt; sub ($job, $first, $second) {
    $job-&gt;finish($first + $second);
  });
  my $id = $minion-&gt;enqueue(add =&gt; [1, 1]);
  my $result = $minion-&gt;job($id)-&gt;info-&gt;{result};
</pre> <h3>broadcast</h3>
<pre>  my $bool = $minion-&gt;broadcast('some_command');
  my $bool = $minion-&gt;broadcast('some_command', [@args]);
  my $bool = $minion-&gt;broadcast('some_command', [@args], [$id1, $id2, $id3]);
</pre>
<p>Broadcast remote control command to one or more workers.</p>

<pre>  # Broadcast &quot;stop&quot; command to all workers to kill job 10025
  $minion-&gt;broadcast('stop', [10025]);
  # Broadcast &quot;kill&quot; command to all workers to interrupt job 10026
  $minion-&gt;broadcast('kill', ['INT', 10026]);
  # Broadcast &quot;jobs&quot; command to pause worker 23
  $minion-&gt;broadcast('jobs', [0], [23]);
  # Broadcast &quot;spare&quot; command to disable the feature on all workers
  $minion-&gt;broadcast('spare', [0]);
</pre> <h3>class_for_task</h3>
<pre>  my $class = $minion-&gt;class_for_task('foo');
</pre>
<p>Return job class for task. Note that this method is <b>EXPERIMENTAL</b> and might change without warning!</p> <h3>enqueue</h3>
<pre>  my $id = $minion-&gt;enqueue('foo');
  my $id = $minion-&gt;enqueue(foo =&gt; [@args]);
  my $id = $minion-&gt;enqueue(foo =&gt; [@args] =&gt; {priority =&gt; 1});
</pre>
<p>Enqueue a new job with &quot;inactive&quot; state. Arguments get serialized by the &quot;backend&quot; (often with Mojo::JSON), so you shouldn't send objects and be careful with binary data, nested data structures with hash and array references are fine though.</p>
<p>These options are currently available:</p>
<dl> 
<dt>attempts</dt> 
<dd> <pre>  attempts =&gt; 25
    </pre> <p>Number of times performing this job will be attempted, with a delay based on &quot;backoff&quot; after the first attempt, defaults to 1.</p> </dd> 
<dt>delay</dt> 
<dd> <pre>  delay =&gt; 10
    </pre> <p>Delay job for this many seconds (from now), defaults to 0.</p> </dd> 
<dt>expire</dt> 
<dd> <pre>  expire =&gt; 300
    </pre> <p>Job is valid for this many seconds (from now) before it expires.</p> </dd> 
<dt>lax</dt> 
<dd> <pre>  lax =&gt; 1
    </pre> <p>Existing jobs this job depends on may also have transitioned to the &quot;failed&quot; state to allow for it to be processed, defaults to &quot;false&quot;.</p> </dd> 
<dt>notes</dt> 
<dd> <pre>  notes =&gt; {foo =&gt; 'bar', baz =&gt; [1, 2, 3]}
    </pre> <p>Hash reference with arbitrary metadata for this job that gets serialized by the &quot;backend&quot; (often with Mojo::JSON), so you shouldn't send objects and be careful with binary data, nested data structures with hash and array references are fine though.</p> </dd> 
<dt>parents</dt> 
<dd> <pre>  parents =&gt; [$id1, $id2, $id3]
    </pre> <p>One or more existing jobs this job depends on, and that need to have transitioned to the state &quot;finished&quot; before it can be processed.</p> </dd> 
<dt>priority</dt> 
<dd> <pre>  priority =&gt; 5
    </pre> <p>Job priority, defaults to 0. Jobs with a higher priority get performed first. Priorities can be positive or negative, but should be in the range between 100 and -100.</p> </dd> 
<dt>queue</dt> 
<dd> <pre>  queue =&gt; 'important'
    </pre> <p>Queue to put job in, defaults to &quot;default&quot;.</p> </dd>
</dl> <h3>foreground</h3>
<pre>  my $bool = $minion-&gt;foreground($id);
</pre>
<p>Retry job in &quot;minion_foreground&quot; queue, then perform it right away with a temporary worker in this process, very useful for debugging.</p> <h3>guard</h3>
<pre>  my $guard = $minion-&gt;guard('foo', 3600);
  my $guard = $minion-&gt;guard('foo', 3600, {limit =&gt; 20});
</pre>
<p>Same as &quot;lock&quot;, but returns a scope guard object that automatically releases the lock as soon as the object is destroyed, or &quot;undef&quot; if aquiring the lock failed.</p>

<pre>  # Only one job should run at a time (unique job)
  $minion-&gt;add_task(do_unique_stuff =&gt; sub ($job, @args) {
    return $job-&gt;finish('Previous job is still active')
      unless my $guard = $minion-&gt;guard('fragile_backend_service', 7200);
    ...
  });
  # Only five jobs should run at a time and we try again later if necessary
  $minion-&gt;add_task(do_concurrent_stuff =&gt; sub ($job, @args) {
    return $job-&gt;retry({delay =&gt; 30})
      unless my $guard = $minion-&gt;guard('some_web_service', 60, {limit =&gt; 5});
    ...
  });
</pre> <h3>history</h3>
<pre>  my $history = $minion-&gt;history;
</pre>
<p>Get history information for job queue.</p>
<p>These fields are currently available:</p>
<dl> 
<dt>daily</dt> 
<dd> <pre>  daily =&gt; [{epoch =&gt; 12345, finished_jobs =&gt; 95, failed_jobs =&gt; 2}, ...]
    </pre> <p>Hourly counts for processed jobs from the past day.</p> </dd>
</dl> <h3>is_locked</h3>
<pre>  my $bool = $minion-&gt;is_locked('foo');
</pre>
<p>Check if a lock with that name is currently active.</p> <h3>job</h3>
<pre>  my $job = $minion-&gt;job($id);
</pre>
<p>Get Minion::Job object without making any changes to the actual job or return &quot;undef&quot; if job does not exist.</p>

<pre>  # Check job state
  my $state = $minion-&gt;job($id)-&gt;info-&gt;{state};
  # Get job metadata
  my $progress = $minion-&gt;job($id)-&gt;info-&gt;{notes}{progress};
  # Get job result
  my $result = $minion-&gt;job($id)-&gt;info-&gt;{result};
</pre> <h3>jobs</h3>
<pre>  my $jobs = $minion-&gt;jobs;
  my $jobs = $minion-&gt;jobs({states =&gt; ['inactive']});
</pre>
<p>Return Minion::Iterator object to safely iterate through job information.</p>

<pre>  # Iterate through jobs for two tasks
  my $jobs = $minion-&gt;jobs({tasks =&gt; ['foo', 'bar']});
  while (my $info = $jobs-&gt;next) {
    say &quot;$info-&gt;{id}: $info-&gt;{state}&quot;;
  }
  # Remove all failed jobs from a named queue
  my $jobs = $minion-&gt;jobs({states =&gt; ['failed'], queues =&gt; ['unimportant']});
  while (my $info = $jobs-&gt;next) {
    $minion-&gt;job($info-&gt;{id})-&gt;remove;
  }
  # Count failed jobs for a task
  say $minion-&gt;jobs({states =&gt; ['failed'], tasks =&gt; ['foo']})-&gt;total;
</pre>
<p>These options are currently available:</p>
<dl> 
<dt>ids</dt> 
<dd> <pre>  ids =&gt; ['23', '24']
    </pre> <p>List only jobs with these ids.</p> </dd> 
<dt>notes</dt> 
<dd> <pre>  notes =&gt; ['foo', 'bar']
    </pre> <p>List only jobs with one of these notes.</p> </dd> 
<dt>queues</dt> 
<dd> <pre>  queues =&gt; ['important', 'unimportant']
    </pre> <p>List only jobs in these queues.</p> </dd> 
<dt>states</dt> 
<dd> <pre>  states =&gt; ['inactive', 'active']
    </pre> <p>List only jobs in these states.</p> </dd> 
<dt>tasks</dt> 
<dd> <pre>  tasks =&gt; ['foo', 'bar']
    </pre> <p>List only jobs for these tasks.</p> </dd>
</dl>
<p>These fields are currently available:</p>
<dl> 
<dt>args</dt> 
<dd> <pre>  args =&gt; ['foo', 'bar']
    </pre> <p>Job arguments.</p> </dd> 
<dt>attempts</dt> 
<dd> <pre>  attempts =&gt; 25
    </pre> <p>Number of times performing this job will be attempted.</p> </dd> 
<dt>children</dt> 
<dd> <pre>  children =&gt; ['10026', '10027', '10028']
    </pre> <p>Jobs depending on this job.</p> </dd> 
<dt>created</dt> 
<dd> <pre>  created =&gt; 784111777
    </pre> <p>Epoch time job was created.</p> </dd> 
<dt>delayed</dt> 
<dd> <pre>  delayed =&gt; 784111777
    </pre> <p>Epoch time job was delayed to.</p> </dd> 
<dt>expires</dt> 
<dd> <pre>  expires =&gt; 784111777
    </pre> <p>Epoch time job is valid until before it expires.</p> </dd> 
<dt>finished</dt> 
<dd> <pre>  finished =&gt; 784111777
    </pre> <p>Epoch time job was finished.</p> </dd> 
<dt>id</dt> 
<dd> <pre>  id =&gt; 10025
    </pre> <p>Job id.</p> </dd> 
<dt>lax</dt> 
<dd> <pre>  lax =&gt; 0
    </pre> <p>Existing jobs this job depends on may also have failed to allow for it to be processed.</p> </dd> 
<dt>notes</dt> 
<dd> <pre>  notes =&gt; {foo =&gt; 'bar', baz =&gt; [1, 2, 3]}
    </pre> <p>Hash reference with arbitrary metadata for this job.</p> </dd> 
<dt>parents</dt> 
<dd> <pre>  parents =&gt; ['10023', '10024', '10025']
    </pre> <p>Jobs this job depends on.</p> </dd> 
<dt>priority</dt> 
<dd> <pre>  priority =&gt; 3
    </pre> <p>Job priority.</p> </dd> 
<dt>queue</dt> 
<dd> <pre>  queue =&gt; 'important'
    </pre> <p>Queue name.</p> </dd> 
<dt>result</dt> 
<dd> <pre>  result =&gt; 'All went well!'
    </pre> <p>Job result.</p> </dd> 
<dt>retried</dt> 
<dd> <pre>  retried =&gt; 784111777
    </pre> <p>Epoch time job has been retried.</p> </dd> 
<dt>retries</dt> 
<dd> <pre>  retries =&gt; 3
    </pre> <p>Number of times job has been retried.</p> </dd> 
<dt>started</dt> 
<dd> <pre>  started =&gt; 784111777
    </pre> <p>Epoch time job was started.</p> </dd> 
<dt>state</dt> 
<dd> <pre>  state =&gt; 'inactive'
    </pre> <p>Current job state, usually &quot;active&quot;, &quot;failed&quot;, &quot;finished&quot; or &quot;inactive&quot;.</p> </dd> 
<dt>task</dt> 
<dd> <pre>  task =&gt; 'foo'
    </pre> <p>Task name.</p> </dd> 
<dt>time</dt> 
<dd> <pre>  time =&gt; 78411177
    </pre> <p>Server time.</p> </dd> 
<dt>worker</dt> 
<dd> <pre>  worker =&gt; '154'
    </pre> <p>Id of worker that is processing the job.</p> </dd>
</dl> <h3>lock</h3>
<pre>  my $bool = $minion-&gt;lock('foo', 3600);
  my $bool = $minion-&gt;lock('foo', 3600, {limit =&gt; 20});
</pre>
<p>Try to acquire a named lock that will expire automatically after the given amount of time in seconds. You can release the lock manually with &quot;unlock&quot; to limit concurrency, or let it expire for rate limiting. For convenience you can also use &quot;guard&quot; to release the lock automatically, even if the job failed.</p>

<pre>  # Only one job should run at a time (unique job)
  $minion-&gt;add_task(do_unique_stuff =&gt; sub ($job, @args) {
    return $job-&gt;finish('Previous job is still active')
      unless $minion-&gt;lock('fragile_backend_service', 7200);
    ...
    $minion-&gt;unlock('fragile_backend_service');
  });
  # Only five jobs should run at a time and we wait for our turn
  $minion-&gt;add_task(do_concurrent_stuff =&gt; sub ($job, @args) {
    sleep 1 until $minion-&gt;lock('some_web_service', 60, {limit =&gt; 5});
    ...
    $minion-&gt;unlock('some_web_service');
  });
  # Only a hundred jobs should run per hour and we try again later if necessary
  $minion-&gt;add_task(do_rate_limited_stuff =&gt; sub ($job, @args) {
    return $job-&gt;retry({delay =&gt; 3600})
      unless $minion-&gt;lock('another_web_service', 3600, {limit =&gt; 100});
    ...
  });
</pre>
<p>An expiration time of 0 can be used to check if a named lock could have been acquired without creating one.</p>

<pre>  # Check if the lock &quot;foo&quot; could have been acquired
  say 'Lock could have been acquired' unless $minion-&gt;lock('foo', 0);
</pre>
<p>Or to simply check if a named lock already exists you can also use &quot;is_locked&quot;.</p>
<p>These options are currently available:</p>
<dl> 
<dt>limit</dt> 
<dd> <pre>  limit =&gt; 20
    </pre> <p>Number of shared locks with the same name that can be active at the same time, defaults to 1.</p> </dd>
</dl> <h3>new</h3>
<pre>  my $minion = Minion-&gt;new(Pg =&gt; 'postgresql://postgres@/test');
  my $minion = Minion-&gt;new(Pg =&gt; Mojo::Pg-&gt;new);
</pre>
<p>Construct a new Minion object.</p> <h3>perform_jobs</h3>
<pre>  $minion-&gt;perform_jobs;
  $minion-&gt;perform_jobs({queues =&gt; ['important']});
</pre>
<p>Perform all jobs with a temporary worker, very useful for testing.</p>

<pre>  # Longer version
  my $worker = $minion-&gt;worker;
  while (my $job = $worker-&gt;register-&gt;dequeue(0)) { $job-&gt;perform }
  $worker-&gt;unregister;
</pre>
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
</dl> <h3>perform_jobs_in_foreground</h3>
<pre>  $minion-&gt;perform_jobs_in_foreground;
  $minion-&gt;perform_jobs_in_foreground({queues =&gt; ['important']});
</pre>
<p>Same as &quot;perform_jobs&quot;, but all jobs are performed in the current process, without spawning new processes.</p> <h3>repair</h3>
<pre>  $minion = $minion-&gt;repair;
</pre>
<p>Repair worker registry and job queue if necessary.</p> <h3>reset</h3>
<pre>  $minion = $minion-&gt;reset({all =&gt; 1});
</pre>
<p>Reset job queue.</p>
<p>These options are currently available:</p>
<dl> 
<dt>all</dt> 
<dd> <pre>  all =&gt; 1
    </pre> <p>Reset everything.</p> </dd> 
<dt>locks</dt> 
<dd> <pre>  locks =&gt; 1
    </pre> <p>Reset only locks.</p> </dd>
</dl> <h3>result_p</h3>
<pre>  my $promise = $minion-&gt;result_p($id);
  my $promise = $minion-&gt;result_p($id, {interval =&gt; 5});
</pre>
<p>Return a Mojo::Promise object for the result of a job. The state &quot;finished&quot; will result in the promise being &quot;fullfilled&quot;, and the state &quot;failed&quot; in the promise being &quot;rejected&quot;. This operation can be cancelled by resolving the promise manually at any time.</p>

<pre>  # Enqueue job and receive the result at some point in the future
  my $id = $minion-&gt;enqueue('foo');
  $minion-&gt;result_p($id)-&gt;then(sub ($info) {
    my $result = ref $info ? $info-&gt;{result} : 'Job already removed';
    say &quot;Finished: $result&quot;;
  })-&gt;catch(sub ($info) {
    say &quot;Failed: $info-&gt;{result}&quot;;
  })-&gt;wait;
</pre>
<p>These options are currently available:</p>
<dl> 
<dt>interval</dt> 
<dd> <pre>  interval =&gt; 5
    </pre> <p>Polling interval in seconds for checking if the state of the job has changed, defaults to 3.</p> </dd>
</dl> <h3>stats</h3>
<pre>  my $stats = $minion-&gt;stats;
</pre>
<p>Get statistics for the job queue.</p>

<pre>  # Check idle workers
  my $idle = $minion-&gt;stats-&gt;{inactive_workers};
</pre>
<p>These fields are currently available:</p>
<dl> 
<dt>active_jobs</dt> 
<dd> <pre>  active_jobs =&gt; 100
    </pre> <p>Number of jobs in &quot;active&quot; state.</p> </dd> 
<dt>active_locks</dt> 
<dd> <pre>  active_locks =&gt; 100
    </pre> <p>Number of active named locks.</p> </dd> 
<dt>active_workers</dt> 
<dd> <pre>  active_workers =&gt; 100
    </pre> <p>Number of workers that are currently processing a job.</p> </dd> 
<dt>delayed_jobs</dt> 
<dd> <pre>  delayed_jobs =&gt; 100
    </pre> <p>Number of jobs in &quot;inactive&quot; state that are scheduled to run at specific time in the future or have unresolved dependencies.</p> </dd> 
<dt>enqueued_jobs</dt> 
<dd> <pre>  enqueued_jobs =&gt; 100000
    </pre> <p>Rough estimate of how many jobs have ever been enqueued.</p> </dd> 
<dt>failed_jobs</dt> 
<dd> <pre>  failed_jobs =&gt; 100
    </pre> <p>Number of jobs in &quot;failed&quot; state.</p> </dd> 
<dt>finished_jobs</dt> 
<dd> <pre>  finished_jobs =&gt; 100
    </pre> <p>Number of jobs in &quot;finished&quot; state.</p> </dd> 
<dt>inactive_jobs</dt> 
<dd> <pre>  inactive_jobs =&gt; 100
    </pre> <p>Number of jobs in &quot;inactive&quot; state.</p> </dd> 
<dt>inactive_workers</dt> 
<dd> <pre>  inactive_workers =&gt; 100
    </pre> <p>Number of workers that are currently not processing a job.</p> </dd> 
<dt>uptime</dt> 
<dd> <pre>  uptime =&gt; 1000
    </pre> <p>Uptime in seconds.</p> </dd> 
<dt>workers</dt> 
<dd> <pre>  workers =&gt; 200;
    </pre> <p>Number of registered workers.</p> </dd>
</dl> <h3>unlock</h3>
<pre>  my $bool = $minion-&gt;unlock('foo');
</pre>
<p>Release a named lock that has been previously acquired with &quot;lock&quot;.</p> <h3>worker</h3>
<pre>  my $worker = $minion-&gt;worker;
</pre>
<p>Build Minion::Worker object. Note that this method should only be used to implement custom workers.</p>

<pre>  # Use the standard worker with all its features
  my $worker = $minion-&gt;worker;
  $worker-&gt;status-&gt;{jobs} = 12;
  $worker-&gt;status-&gt;{queues} = ['important'];
  $worker-&gt;run;
  # Perform one job manually in a separate process
  my $worker = $minion-&gt;repair-&gt;worker-&gt;register;
  my $job    = $worker-&gt;dequeue(5);
  $job-&gt;perform;
  $worker-&gt;unregister;
  # Perform one job manually in this process
  my $worker = $minion-&gt;repair-&gt;worker-&gt;register;
  my $job    = $worker-&gt;dequeue(5);
  if (my $err = $job-&gt;execute) { $job-&gt;fail($err) }
  else                         { $job-&gt;finish }
  $worker-&gt;unregister;
  # Build a custom worker performing multiple jobs at the same time
  my %jobs;
  my $worker = $minion-&gt;repair-&gt;worker-&gt;register;
  do {
    for my $id (keys %jobs) {
      delete $jobs{$id} if $jobs{$id}-&gt;is_finished;
    }
    if (keys %jobs &gt;= 4) { sleep 5 }
    else {
      my $job = $worker-&gt;dequeue(5);
      $jobs{$job-&gt;id} = $job-&gt;start if $job;
    }
  } while keys %jobs;
  $worker-&gt;unregister;
</pre> <h3>workers</h3>
<pre>  my $workers = $minion-&gt;workers;
  my $workers = $minion-&gt;workers({ids =&gt; [2, 3]});
</pre>
<p>Return Minion::Iterator object to safely iterate through worker information.</p>

<pre>  # Iterate through workers
  my $workers = $minion-&gt;workers;
  while (my $info = $workers-&gt;next) {
    say &quot;$info-&gt;{id}: $info-&gt;{host}&quot;;
  }
</pre>
<p>These options are currently available:</p>
<dl> 
<dt>ids</dt> 
<dd> <pre>  ids =&gt; ['23', '24']
    </pre> <p>List only workers with these ids.</p> </dd>
</dl>
<p>These fields are currently available:</p>
<dl> 
<dt>id</dt> 
<dd> <pre>  id =&gt; 22
    </pre> <p>Worker id.</p> </dd> 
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
</dl> <h2>API</h2>
<p>This is the class hierarchy of the Minion distribution.</p>
<ul> <li>Minion</li> <li>Minion::Backend</li>
</ul> <dl> 
<dt>•</dt> 
<dd>Minion::Backend::Pg</dd>
</dl> 
<ul> <li>Minion::Command::minion</li> <li>Minion::Command::minion::job</li> <li>Minion::Command::minion::worker</li> <li>Minion::Iterator</li> <li>Minion::Job</li> <li>Minion::Worker</li> <li>Mojolicious::Plugin::Minion</li> <li>Mojolicious::Plugin::Minion::Admin</li>
</ul> <h2>BUNDLED FILES</h2>
<p>The Minion distribution includes a few files with different licenses that have been bundled for internal use.</p> <h3>Minion Artwork</h3>
<pre>  Copyright (C) 2017, Sebastian Riedel.
</pre>
<p>Licensed under the CC-SA License, Version 4.0 &lt;http://creativecommons.org/licenses/by-sa/4.0&gt;.</p> <h3>Bootstrap</h3>
<pre>  Copyright (C) 2011-2021 The Bootstrap Authors.
</pre>
<p>Licensed under the MIT License, &lt;http://creativecommons.org/licenses/MIT&gt;.</p> <h3>jQuery</h3>
<pre>  Copyright (C) jQuery Foundation.
</pre>
<p>Licensed under the MIT License, &lt;http://creativecommons.org/licenses/MIT&gt;.</p> <h3>D3.js</h3>
<pre>  Copyright (C) 2010-2016, Michael Bostock.
</pre>
<p>Licensed under the 3-Clause BSD License, &lt;https://opensource.org/licenses/BSD-3-Clause&gt;.</p> <h3>epoch.js</h3>
<pre>  Copyright (C) 2014 Fastly, Inc.
</pre>
<p>Licensed under the MIT License, &lt;http://creativecommons.org/licenses/MIT&gt;.</p> <h3>Font Awesome</h3>
<pre>  Copyright (C) Dave Gandy.
</pre>
<p>Licensed under the MIT License, &lt;http://creativecommons.org/licenses/MIT&gt;, and the SIL OFL 1.1, &lt;http://scripts.sil.org/OFL&gt;.</p> <h3>moment.js</h3>
<pre>  Copyright (C) JS Foundation and other contributors.
</pre>
<p>Licensed under the MIT License, &lt;http://creativecommons.org/licenses/MIT&gt;.</p> <h2>AUTHORS</h2> <h3>Project Founder</h3>
<p>Sebastian Riedel, &quot;sri@cpan.org&quot;.</p> <h3>Contributors</h3>
<p>In alphabetical order:</p>

<p>Andrey Khozov</p><p>Andrii Nikitin</p>
<p>Brian Medley</p>
<p>Franz Skale</p>
<p>Henrik Andersen</p>
<p>Hubert &quot;depesz&quot; Lubaczewski</p>
<p>Joel Berger</p>
<p>Paul Williams</p>
<p>Russell Shingleton</p>
<p>Stefan Adams</p>
<p>Stuart Skelton</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2014-2024, Sebastian Riedel and others.</p>
<p>This program is free software, you can redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p> <h2>SEE ALSO</h2>
<p>&lt;https://github.com/mojolicious/minion&gt;, Minion::Guide, &lt;https://minion.pm&gt;, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
