---
title: "Minion::Job(3)"
name: "minion-job"
section: "3"
letter: "m"
url: "/docs/linux/man/3-minion-job/"
description: "Minion::Job – Minion job"
---

<p>Minion::Job – Minion job</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyApp::Task::Foo;
  use Mojo::Base 'Minion::Job', -signatures;
  sub run ($self, @args) {
    # Magic here! :)
  }</code></pre><h2>DESCRIPTION</h2>
<p>Minion::Job is a container for Minion jobs.</p> <h2>EVENTS</h2>
<p>Minion::Job inherits all events from Mojo::EventEmitter and can emit the following new ones.</p> <h3>cleanup</h3>
<pre>  $job-&gt;on(cleanup =&gt; sub ($job) {
    ...
  });
</pre>
<p>Emitted in the process performing this job right before the process will exit.</p>

<pre>  $job-&gt;on(cleanup =&gt; sub ($job) {
    $job-&gt;app-&gt;log-&gt;debug(&quot;Process $$ is about to exit&quot;);
  });
</pre> <h3>failed</h3>
<pre>  $job-&gt;on(failed =&gt; sub ($job, $err) {
    ...
  });
</pre>
<p>Emitted in the worker process managing this job or the process performing it, after it has transitioned to the &quot;failed&quot; state.</p>

<pre>  $job-&gt;on(failed =&gt; sub ($job, $err) {
    say &quot;Something went wrong: $err&quot;;
  });
</pre> <h3>finish</h3>
<pre>  $job-&gt;on(finish =&gt; sub ($job) {
    ...
  });
</pre>
<p>Emitted in the process performing this job if the task was successful.</p>

<pre>  $job-&gt;on(finish =&gt; sub ($job) {
    my $id   = $job-&gt;id;
    my $task = $job-&gt;task;
    $job-&gt;app-&gt;log-&gt;debug(qq{Job &quot;$id&quot; was performed with task &quot;$task&quot;});
  });
</pre> <h3>finished</h3>
<pre>  $job-&gt;on(finished =&gt; sub ($job, $result) {
    ...
  });
</pre>
<p>Emitted in the worker process managing this job or the process performing it, after it has transitioned to the &quot;finished&quot; state.</p>

<pre>  $job-&gt;on(finished =&gt; sub ($job, $result) {
    my $id = $job-&gt;id;
    say &quot;Job $id is finished.&quot;;
  });
</pre> <h3>reap</h3>
<pre>  $job-&gt;on(reap =&gt; sub ($job, $pid) {
    ...
  });
</pre>
<p>Emitted in the worker process managing this job, after the process performing it has exited.</p>

<pre>  $job-&gt;on(reap =&gt; sub ($job, $pid) {
    my $id = $job-&gt;id;
    say &quot;Job $id ran in process $pid&quot;;
  });
</pre> <h3>spawn</h3>
<pre>  $job-&gt;on(spawn =&gt; sub ($job, $pid) {
    ...
  });
</pre>
<p>Emitted in the worker process managing this job, after a new process has been spawned for processing.</p>

<pre>  $job-&gt;on(spawn =&gt; sub ($job, $pid) {
    my $id = $job-&gt;id;
    say &quot;Job $id running in process $pid&quot;;
  });
</pre> <h3>start</h3>
<pre>  $job-&gt;on(start =&gt; sub ($job) {
    ...
  });
</pre>
<p>Emitted in the process performing this job, after it has been spawned.</p>

<pre>  $job-&gt;on(start =&gt; sub ($job) {
    $0 = $job-&gt;id;
  });
</pre> <h2>ATTRIBUTES</h2>
<p>Minion::Job implements the following attributes.</p> <h3>args</h3>
<pre>  my $args = $job-&gt;args;
  $job     = $job-&gt;args([]);
</pre>
<p>Arguments passed to task.</p> <h3>id</h3>
<pre>  my $id = $job-&gt;id;
  $job   = $job-&gt;id($id);
</pre>
<p>Job id.</p> <h3>minion</h3>
<pre>  my $minion = $job-&gt;minion;
  $job       = $job-&gt;minion(Minion-&gt;new);
</pre>
<p>Minion object this job belongs to.</p> <h3>retries</h3>
<pre>  my $retries = $job-&gt;retries;
  $job        = $job-&gt;retries(5);
</pre>
<p>Number of times job has been retried.</p> <h3>task</h3>
<pre>  my $task = $job-&gt;task;
  $job     = $job-&gt;task('foo');
</pre>
<p>Task name.</p> <h2>METHODS</h2>
<p>Minion::Job inherits all methods from Mojo::EventEmitter and implements the following new ones.</p> <h3>app</h3>
<pre>  my $app = $job-&gt;app;
</pre>
<p>Get application from &quot;app&quot; in Minion.</p>

<pre>  # Longer version
  my $app = $job-&gt;minion-&gt;app;
</pre> <h3>execute</h3>
<pre>  my $err = $job-&gt;execute;
</pre>
<p>Perform job in this process and return &quot;undef&quot; if the task was successful or an exception otherwise. Note that this method should only be used to implement custom workers.</p>

<pre>  # Perform job in foreground
  if (my $err = $job-&gt;execute) { $job-&gt;fail($err) }
  else                         { $job-&gt;finish }
</pre> <h3>fail</h3>
<pre>  my $bool = $job-&gt;fail;
  my $bool = $job-&gt;fail('Something went wrong!');
  my $bool = $job-&gt;fail({whatever =&gt; 'Something went wrong!'});
</pre>
<p>Transition from &quot;active&quot; to &quot;failed&quot; state with or without a result, and if there are attempts remaining, transition back to &quot;inactive&quot; with a delay based on &quot;backoff&quot; in Minion.</p> <h3>finish</h3>
<pre>  my $bool = $job-&gt;finish;
  my $bool = $job-&gt;finish('All went well!');
  my $bool = $job-&gt;finish({whatever =&gt; 'All went well!'});
</pre>
<p>Transition from &quot;active&quot; to &quot;finished&quot; state with or without a result.</p> <h3>info</h3>
<pre>  my $info = $job-&gt;info;
</pre>
<p>Get job information.</p>

<pre>  # Check job state
  my $state = $job-&gt;info-&gt;{state};
  # Get job metadata
  my $progress = $job-&gt;info-&gt;{notes}{progress};
  # Get job result
  my $result = $job-&gt;info-&gt;{result};
</pre>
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
<dd> <pre>  time =&gt; 784111777
    </pre> <p>Server time.</p> </dd> 
<dt>worker</dt> 
<dd> <pre>  worker =&gt; '154'
    </pre> <p>Id of worker that is processing the job.</p> </dd>
</dl> <h3>is_finished</h3>
<pre>  my $bool = $job-&gt;is_finished;
</pre>
<p>Check if job performed with &quot;start&quot; is finished. Note that this method should only be used to implement custom workers.</p> <h3>kill</h3>
<pre>  $job-&gt;kill('INT');
</pre>
<p>Send a signal to job performed with &quot;start&quot;. Note that this method should only be used to implement custom workers.</p> <h3>note</h3>
<pre>  my $bool = $job-&gt;note(mojo =&gt; 'rocks', minion =&gt; 'too');
</pre>
<p>Change one or more metadata fields for this job. Setting a value to &quot;undef&quot; will remove the field. The new values will get serialized by &quot;backend&quot; in Minion (often with Mojo::JSON), so you shouldn't send objects and be careful with binary data, nested data structures with hash and array references are fine though.</p>

<pre>  # Share progress information
  $job-&gt;note(progress =&gt; 95);
  # Share stats
  $job-&gt;note(stats =&gt; {utime =&gt; '0.012628', stime =&gt; '0.002429'});
</pre> <h3>parents</h3>
<pre>  my $parents = $job-&gt;parents;
</pre>
<p>Return a Mojo::Collection object containing all jobs this job depends on as Minion::Job objects.</p>

<pre>  # Check parent state
  for my $parent ($job-&gt;parents-&gt;each) {
    my $info = $parent-&gt;info;
    say &quot;$info-&gt;{id}: $info-&gt;{state}&quot;;
  }
</pre> <h3>perform</h3>
<pre>  $job-&gt;perform;
</pre>
<p>Perform job in new process and wait for it to finish. Note that this method should only be used to implement custom workers.</p> <h3>pid</h3>
<pre>  my $pid = $job-&gt;pid;
</pre>
<p>Process id of the process spawned by &quot;start&quot; if available. Note that this method should only be used to implement custom workers.</p> <h3>remove</h3>
<pre>  my $bool = $job-&gt;remove;
</pre>
<p>Remove &quot;failed&quot;, &quot;finished&quot; or &quot;inactive&quot; job from queue.</p> <h3>retry</h3>
<pre>  my $bool = $job-&gt;retry;
  my $bool = $job-&gt;retry({delay =&gt; 10});
</pre>
<p>Transition job back to &quot;inactive&quot; state, already &quot;inactive&quot; jobs may also be retried to change options.</p>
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
</dl> <h3>run</h3>
<pre>  $job-&gt;run(@args);
</pre>
<p>Task to perform by this job. Meant to be overloaded in a subclass to create a custom task class. Note that this method is <b>EXPERIMENTAL</b> and might change without warning!</p> <h3>start</h3>
<pre>  $job = $job-&gt;start;
</pre>
<p>Perform job in new process, but do not wait for it to finish. Note that this method should only be used to implement custom workers.</p>

<pre>  # Perform two jobs concurrently
  $job1-&gt;start;
  $job2-&gt;start;
  my ($first, $second);
  sleep 1
    until $first ||= $job1-&gt;is_finished and $second ||= $job2-&gt;is_finished;
</pre> <h3>stop</h3>
<pre>  $job-&gt;stop;
</pre>
<p>Stop job performed with &quot;start&quot; immediately. Note that this method should only be used to implement custom workers.</p> <h2>SEE ALSO</h2>
<p>Minion, Minion::Guide, &lt;https://minion.pm&gt;, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
