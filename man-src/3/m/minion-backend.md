---
title: "Minion::Backend(3)"
name: "minion-backend"
section: "3"
letter: "m"
url: "/docs/linux/man/3-minion-backend/"
description: "Minion::Backend – Backend base class"
---

<p>Minion::Backend – Backend base class</p> <h2>SYNOPSIS</h2>
<pre><code>  package Minion::Backend::MyBackend;
  use Mojo::Base 'Minion::Backend';
  sub broadcast         {...}
  sub dequeue           {...}
  sub enqueue           {...}
  sub fail_job          {...}
  sub finish_job        {...}
  sub history           {...}
  sub list_jobs         {...}
  sub list_locks        {...}
  sub list_workers      {...}
  sub lock              {...}
  sub note              {...}
  sub receive           {...}
  sub register_worker   {...}
  sub remove_job        {...}
  sub repair            {...}
  sub reset             {...}
  sub retry_job         {...}
  sub stats             {...}
  sub unlock            {...}
  sub unregister_worker {...}</code></pre><h2>DESCRIPTION</h2>
<p>Minion::Backend is an abstract base class for Minion backends, like Minion::Backend::Pg.</p> <h2>ATTRIBUTES</h2>
<p>Minion::Backend implements the following attributes.</p> <h3>minion</h3>
<pre>  my $minion = $backend-&gt;minion;
  $backend   = $backend-&gt;minion(Minion-&gt;new);
</pre>
<p>Minion object this backend belongs to. Note that this attribute is weakened.</p> <h2>METHODS</h2>
<p>Minion::Backend inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>auto_retry_job</h3>
<pre>  my $bool = $backend-&gt;auto_retry_job($job_id, $retries, $attempts);
</pre>
<p>Automatically &quot;retry&quot; job with &quot;backoff&quot; in Minion if there are attempts left, used to implement backends like Minion::Backend::Pg.</p> <h3>broadcast</h3>
<pre>  my $bool = $backend-&gt;broadcast('some_command');
  my $bool = $backend-&gt;broadcast('some_command', [@args]);
  my $bool = $backend-&gt;broadcast('some_command', [@args], [$id1, $id2, $id3]);
</pre>
<p>Broadcast remote control command to one or more workers. Meant to be overloaded in a subclass.</p> <h3>dequeue</h3>
<pre>  my $job_info = $backend-&gt;dequeue($worker_id, 0.5);
  my $job_info = $backend-&gt;dequeue($worker_id, 0.5, {queues =&gt; ['important']});
</pre>
<p>Wait a given amount of time in seconds for a job, dequeue it and transition from &quot;inactive&quot; to &quot;active&quot; state, or return &quot;undef&quot; if queues were empty. Meant to be overloaded in a subclass.</p>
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
    </pre> <p>One or more tasks to dequeue jobs for, defaults to all.</p> </dd>
</dl>
<p>These fields are currently available:</p>
<dl> 
<dt>args</dt> 
<dd> <pre>  args =&gt; ['foo', 'bar']
    </pre> <p>Job arguments.</p> </dd> 
<dt>id</dt> 
<dd> <pre>  id =&gt; '10023'
    </pre> <p>Job ID.</p> </dd> 
<dt>retries</dt> 
<dd> <pre>  retries =&gt; 3
    </pre> <p>Number of times job has been retried.</p> </dd> 
<dt>task</dt> 
<dd> <pre>  task =&gt; 'foo'
    </pre> <p>Task name.</p> </dd>
</dl> <h3>enqueue</h3>
<pre>  my $job_id = $backend-&gt;enqueue('foo');
  my $job_id = $backend-&gt;enqueue(foo =&gt; [@args]);
  my $job_id = $backend-&gt;enqueue(foo =&gt; [@args] =&gt; {priority =&gt; 1});
</pre>
<p>Enqueue a new job with &quot;inactive&quot; state. Meant to be overloaded in a subclass.</p>
<p>These options are currently available:</p>
<dl> 
<dt>attempts</dt> 
<dd> <pre>  attempts =&gt; 25
    </pre> <p>Number of times performing this job will be attempted, with a delay based on &quot;backoff&quot; in Minion after the first attempt, defaults to 1.</p> </dd> 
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
    </pre> <p>Hash reference with arbitrary metadata for this job.</p> </dd> 
<dt>parents</dt> 
<dd> <pre>  parents =&gt; [$id1, $id2, $id3]
    </pre> <p>One or more existing jobs this job depends on, and that need to have transitioned to the state &quot;finished&quot; before it can be processed.</p> </dd> 
<dt>priority</dt> 
<dd> <pre>  priority =&gt; 5
    </pre> <p>Job priority, defaults to 0. Jobs with a higher priority get performed first. Priorities can be positive or negative, but should be in the range between 100 and -100.</p> </dd> 
<dt>queue</dt> 
<dd> <pre>  queue =&gt; 'important'
    </pre> <p>Queue to put job in, defaults to &quot;default&quot;.</p> </dd>
</dl> <h3>fail_job</h3>
<pre>  my $bool = $backend-&gt;fail_job($job_id, $retries);
  my $bool = $backend-&gt;fail_job($job_id, $retries, 'Something went wrong!');
  my $bool = $backend-&gt;fail_job(
    $job_id, $retries, {whatever =&gt; 'Something went wrong!'});
</pre>
<p>Transition from &quot;active&quot; to &quot;failed&quot; state with or without a result, and if there are attempts remaining, transition back to &quot;inactive&quot; with a delay based on &quot;backoff&quot; in Minion. Meant to be overloaded in a subclass.</p> <h3>finish_job</h3>
<pre>  my $bool = $backend-&gt;finish_job($job_id, $retries);
  my $bool = $backend-&gt;finish_job($job_id, $retries, 'All went well!');
  my $bool = $backend-&gt;finish_job(
    $job_id, $retries, {whatever =&gt; 'All went well!'});
</pre>
<p>Transition from &quot;active&quot; to &quot;finished&quot; state with or without a result. Meant to be overloaded in a subclass.</p> <h3>history</h3>
<pre>  my $history = $backend-&gt;history;
</pre>
<p>Get history information for job queue. Meant to be overloaded in a subclass.</p>
<p>These fields are currently available:</p>
<dl> 
<dt>daily</dt> 
<dd> <pre>  daily =&gt; [{epoch =&gt; 12345, finished_jobs =&gt; 95, failed_jobs =&gt; 2}, ...]
    </pre> <p>Hourly counts for processed jobs from the past day.</p> </dd>
</dl> <h3>list_jobs</h3>
<pre>  my $results = $backend-&gt;list_jobs($offset, $limit);
  my $results = $backend-&gt;list_jobs($offset, $limit, {states =&gt; ['inactive']});
</pre>
<p>Returns the information about jobs in batches. Meant to be overloaded in a subclass.</p>

<pre>  # Get the total number of results (without limit)
  my $num = $backend-&gt;list_jobs(0, 100, {queues =&gt; ['important']})-&gt;{total};
  # Check job state
  my $results = $backend-&gt;list_jobs(0, 1, {ids =&gt; [$job_id]});
  my $state = $results-&gt;{jobs}[0]{state};
  # Get job result
  my $results = $backend-&gt;list_jobs(0, 1, {ids =&gt; [$job_id]});
  my $result  = $results-&gt;{jobs}[0]{result};
</pre>
<p>These options are currently available:</p>
<dl> 
<dt>before</dt> 
<dd> <pre>  before =&gt; 23
    </pre> <p>List only jobs before this id.</p> </dd> 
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
</dl> <h3>list_locks</h3>
<pre>  my $results = $backend-&gt;list_locks($offset, $limit);
  my $results = $backend-&gt;list_locks($offset, $limit, {names =&gt; ['foo']});
</pre>
<p>Returns information about locks in batches. Meant to be overloaded in a subclass.</p>

<pre>  # Get the total number of results (without limit)
  my $num = $backend-&gt;list_locks(0, 100, {names =&gt; ['bar']})-&gt;{total};
  # Check expiration time
  my $results = $backend-&gt;list_locks(0, 1, {names =&gt; ['foo']});
  my $expires = $results-&gt;{locks}[0]{expires};
</pre>
<p>These options are currently available:</p>
<dl> 
<dt>names</dt> 
<dd> <pre>  names =&gt; ['foo', 'bar']
    </pre> <p>List only locks with these names.</p> </dd>
</dl>
<p>These fields are currently available:</p>
<dl> 
<dt>expires</dt> 
<dd> <pre>  expires =&gt; 784111777
    </pre> <p>Epoch time this lock will expire.</p> </dd> 
<dt>id</dt> 
<dd> <pre>  id =&gt; 1
    </pre> <p>Lock id.</p> </dd> 
<dt>name</dt> 
<dd> <pre>  name =&gt; 'foo'
    </pre> <p>Lock name.</p> </dd>
</dl> <h3>list_workers</h3>
<pre>  my $results = $backend-&gt;list_workers($offset, $limit);
  my $results = $backend-&gt;list_workers($offset, $limit, {ids =&gt; [23]});
</pre>
<p>Returns information about workers in batches. Meant to be overloaded in a subclass.</p>

<pre>  # Get the total number of results (without limit)
  my $num = $backend-&gt;list_workers(0, 100)-&gt;{total};
  # Check worker host
  my $results = $backend-&gt;list_workers(0, 1, {ids =&gt; [$worker_id]});
  my $host    = $results-&gt;{workers}[0]{host};
</pre>
<p>These options are currently available:</p>
<dl> 
<dt>before</dt> 
<dd> <pre>  before =&gt; 23
    </pre> <p>List only workers before this id.</p> </dd> 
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
</dl> <h3>lock</h3>
<pre>  my $bool = $backend-&gt;lock('foo', 3600);
  my $bool = $backend-&gt;lock('foo', 3600, {limit =&gt; 20});
</pre>
<p>Try to acquire a named lock that will expire automatically after the given amount of time in seconds. An expiration time of 0 can be used to check if a named lock already exists without creating one. Meant to be overloaded in a subclass.</p>
<p>These options are currently available:</p>
<dl> 
<dt>limit</dt> 
<dd> <pre>  limit =&gt; 20
    </pre> <p>Number of shared locks with the same name that can be active at the same time, defaults to 1.</p> </dd>
</dl> <h3>note</h3>
<pre>  my $bool = $backend-&gt;note($job_id, {mojo =&gt; 'rocks', minion =&gt; 'too'});
</pre>
<p>Change one or more metadata fields for a job. Setting a value to &quot;undef&quot; will remove the field. Meant to be overloaded in a subclass.</p> <h3>receive</h3>
<pre>  my $commands = $backend-&gt;receive($worker_id);
</pre>
<p>Receive remote control commands for worker. Meant to be overloaded in a subclass.</p> <h3>register_worker</h3>
<pre>  my $worker_id = $backend-&gt;register_worker;
  my $worker_id = $backend-&gt;register_worker($worker_id);
  my $worker_id = $backend-&gt;register_worker(
    $worker_id, {status =&gt; {queues =&gt; ['default', 'important']}});
</pre>
<p>Register worker or send heartbeat to show that this worker is still alive. Meant to be overloaded in a subclass.</p>
<p>These options are currently available:</p>
<dl> 
<dt>status</dt> 
<dd> <pre>  status =&gt; {queues =&gt; ['default', 'important']}
    </pre> <p>Hash reference with whatever status information the worker would like to share.</p> </dd>
</dl> <h3>remove_job</h3>
<pre>  my $bool = $backend-&gt;remove_job($job_id);
</pre>
<p>Remove &quot;failed&quot;, &quot;finished&quot; or &quot;inactive&quot; job from queue. Meant to be overloaded in a subclass.</p> <h3>repair</h3>
<pre>  $backend-&gt;repair;
</pre>
<p>Repair worker registry and job queue if necessary. Meant to be overloaded in a subclass.</p> <h3>reset</h3>
<pre>  $backend-&gt;reset({all =&gt; 1});
</pre>
<p>Reset job queue. Meant to be overloaded in a subclass.</p>
<p>These options are currently available:</p>
<dl> 
<dt>all</dt> 
<dd> <pre>  all =&gt; 1
    </pre> <p>Reset everything.</p> </dd> 
<dt>locks</dt> 
<dd> <pre>  locks =&gt; 1
    </pre> <p>Reset only locks.</p> </dd>
</dl> <h3>retry_job</h3>
<pre>  my $bool = $backend-&gt;retry_job($job_id, $retries);
  my $bool = $backend-&gt;retry_job($job_id, $retries, {delay =&gt; 10});
</pre>
<p>Transition job back to &quot;inactive&quot; state, already &quot;inactive&quot; jobs may also be retried to change options. Meant to be overloaded in a subclass.</p>
<p>These options are currently available:</p>
<dl> 
<dt>attempts</dt> 
<dd> <pre>  attempts =&gt; 25
    </pre> <p>Number of times performing this job will be attempted.</p> </dd> 
<dt>delay</dt> 
<dd> <pre>  delay =&gt; 10
    </pre> <p>Delay job for this many seconds (from now), defaults to 0.</p> </dd> 
<dt>expire</dt> 
<dd> <pre>  expire =&gt; 300
    </pre> <p>Job is valid for this many seconds (from now) before it expires.</p> </dd> 
<dt>lax</dt> 
<dd> <pre>  lax =&gt; 1
    </pre> <p>Existing jobs this job depends on may also have transitioned to the &quot;failed&quot; state to allow for it to be processed, defaults to &quot;false&quot;.</p> </dd> 
<dt>parents</dt> 
<dd> <pre>  parents =&gt; [$id1, $id2, $id3]
    </pre> <p>Jobs this job depends on.</p> </dd> 
<dt>priority</dt> 
<dd> <pre>  priority =&gt; 5
    </pre> <p>Job priority.</p> </dd> 
<dt>queue</dt> 
<dd> <pre>  queue =&gt; 'important'
    </pre> <p>Queue to put job in.</p> </dd>
</dl> <h3>stats</h3>
<pre>  my $stats = $backend-&gt;stats;
</pre>
<p>Get statistics for the job queue. Meant to be overloaded in a subclass.</p>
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
<pre>  my $bool = $backend-&gt;unlock('foo');
</pre>
<p>Release a named lock. Meant to be overloaded in a subclass.</p> <h3>unregister_worker</h3>
<pre>  $backend-&gt;unregister_worker($worker_id);
</pre>
<p>Unregister worker. Meant to be overloaded in a subclass.</p> <h2>SEE ALSO</h2>
<p>Minion, Minion::Guide, &lt;https://minion.pm&gt;, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
