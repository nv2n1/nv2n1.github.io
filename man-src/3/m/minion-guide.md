---
title: "Minion::Guide(3)"
name: "minion-guide"
section: "3"
letter: "m"
url: "/docs/linux/man/3-minion-guide/"
description: "Minion::Guide – An introduction to Minion"
---

<p>Minion::Guide – An introduction to Minion</p> <h2>OVERVIEW</h2>
<p>This document contains an introduction to Minion and explains the most important features it has to offer.</p> <h2>INTRODUCTION</h2>
<p>Essentials every Minion developer should know.</p> <h3>Job queue</h3>
<p>Job queues allow you to process time and/or computationally intensive tasks in background processes, outside of the request/response lifecycle of web applications. Among those tasks you'll commonly find image resizing, spam filtering, HTTP downloads, building tarballs, warming caches and basically everything else you can imagine that's not super fast.</p>

<pre>  Mojo::Server::Prefork                              +--------------+                     Minion::Worker
  |- Mojo::Server::Daemon [1]       enqueue job -&gt;   |              |   -&gt; dequeue job    |- Minion::Job [1]
  |- Mojo::Server::Daemon [2]                        |  PostgreSQL  |                     |- Minion::Job [2]
  |- Mojo::Server::Daemon [3]   retrieve result &lt;-   |              |   &lt;- store result   |- Minion::Job [3]
  +- Mojo::Server::Daemon [4]                        +--------------+                     |- Minion::Job [4]
                                                                                          +- Minion::Job [5]
</pre>
<p>They are not to be confused with time based job schedulers, such as cron or systemd timers. Both serve very different purposes, and cron jobs are in fact commonly used to enqueue Minion jobs that need to follow a schedule. For example to perform regular maintenance tasks.</p> <h3>Mojolicious</h3>
<p>You can use Minion as a standalone job queue or integrate it into Mojolicious applications with the plugin Mojolicious::Plugin::Minion.</p>

<pre>  use Mojolicious::Lite -signatures;
  plugin Minion =&gt; {Pg =&gt; 'postgresql://sri:s3cret@localhost/test'};
  # Slow task
  app-&gt;minion-&gt;add_task(poke_mojo =&gt; sub ($job, @args) {
    $job-&gt;app-&gt;ua-&gt;get('mojolicious.org');
    $job-&gt;app-&gt;log-&gt;debug('We have poked mojolicious.org for a visitor');
  });
  # Perform job in a background worker process
  get '/' =&gt; sub ($c) {
    $c-&gt;minion-&gt;enqueue('poke_mojo');
    $c-&gt;render(text =&gt; 'We will poke mojolicious.org for you soon.');
  };
  app-&gt;start;
</pre>
<p>Background worker processes are usually started with the command Minion::Command::minion::worker, which becomes automatically available when an application loads Mojolicious::Plugin::Minion.</p>

<pre>  $ ./myapp.pl minion worker
</pre>
<p>The worker process will fork a new process for every job that is being processed. This allows for resources such as memory to be returned to the operating system once a job is finished. Perl fork is very fast, so don't worry about the overhead.</p>

<pre>  Minion::Worker
  |- Minion::Job [1]
  |- Minion::Job [2]
  +- ...
</pre>
<p>By default up to four jobs will be processed in parallel, but that can be changed with configuration options or on demand with signals.</p>

<pre>  $ ./myapp.pl minion worker -j 12
</pre>
<p>Jobs can be managed right from the command line with Minion::Command::minion::job.</p>

<pre>  $ ./myapp.pl minion job
</pre>
<p>You can also add an admin ui to your application by loading the plugin Mojolicious::Plugin::Minion::Admin. Just make sure to secure access before making your application publicly accessible.</p>

<pre>  # Make admin ui available under &quot;/minion&quot;
  plugin 'Minion::Admin';
</pre> <h3>Deployment</h3>
<p>To manage background worker processes with systemd, you can use a unit configuration file like this.</p>

<pre>  [Unit]
  Description=My Mojolicious application workers
  After=postgresql.service
  [Service]
  Type=simple
  ExecStart=/home/sri/myapp/myapp.pl minion worker -m production
  KillMode=process
  [Install]
  WantedBy=multi-user.target
</pre> <h3>Consistency</h3>
<p>Every new job starts out as &quot;inactive&quot;, then progresses to &quot;active&quot; when it is dequeued by a worker, and finally ends up as &quot;finished&quot; or &quot;failed&quot;, depending on its result. Every &quot;failed&quot; job can then be retried to progress back to the &quot;inactive&quot; state and start all over again.</p>

<pre>                                                      +----------+
                                                      |          |
                                             +-----&gt;  | finished |
   +----------+            +--------+        |        |          |
   |          |            |        |        |        +----------+
   | inactive |  -------&gt;  | active |  ------+
   |          |            |        |        |        +----------+
   +----------+            +--------+        |        |          |
                                             +-----&gt;  |  failed  |  -----+
        ^                                             |          |       |
        |                                             +----------+       |
        |                                                                |
        +----------------------------------------------------------------+
</pre>
<p>The system is eventually consistent and will preserve job results for as long as you like, depending on &quot;remove_after&quot; in Minion. But be aware that &quot;failed&quot; results are preserved indefinitely, and need to be manually removed by an administrator if they are out of automatic retries.</p>
<p>While individual workers can fail in the middle of processing a job, the system will detect this and ensure that no job is left in an uncertain state, depending on &quot;missing_after&quot; in Minion. Jobs that do not get processed after a certain amount of time, depending on &quot;stuck_after&quot; in Minion, will be considered stuck and fail automatically. So an admin can take a look and resolve the issue.</p> <h2>FEATURES</h2>
<p>Minion has many great features. This section is still very incomplete, but will be expanded over time.</p> <h3>Priorities</h3>
<p>Every job enqueued with &quot;enqueue&quot; in Minion has a priority. Jobs with a higher priority get performed first, the default priority is 0. Priorities can be positive or negative, but should be in the range between 100 and -100.</p>

<pre>  # Default priority
  $minion-&gt;enqueue('check_links', ['https://mojolicious.org']);
  # High priority
  $minion-&gt;enqueue('check_links', ['https://mojolicious.org'], {priority =&gt; 30});
  # Low priority
  $minion-&gt;enqueue('check_links', ['https://mojolicious.org'], {priority =&gt; -30});
</pre>
<p>You can use &quot;retry&quot; in Minion::Job to raise or lower the priority of a job.</p>

<pre>  $job-&gt;retry({priority =&gt; 50});
</pre> <h3>Job results</h3>
<p>The result of a job has two parts. First there is its state, which can be &quot;finished&quot; for a successfully processed job, and &quot;failed&quot; for the opposite. And second there's a &quot;result&quot; data structure, that may be &quot;undef&quot;, a scalar, a hash reference, or an array reference. You can check both at any time in the life cycle of a job with &quot;job&quot; in Minion, all you need is the job id.</p>

<pre>  # Check job state
  my $state = $minion-&gt;job($job_id)-&gt;info-&gt;{state};
  # Get job result
  my $result = $minion-&gt;job($job_id)-&gt;info-&gt;{result};
</pre>
<p>While the &quot;state&quot; will be assigned automatically by Minion, the &quot;result&quot; for &quot;finished&quot; jobs is usually assigned manually with &quot;finish&quot; in Minion::Job.</p>

<pre>  $minion-&gt;add_task(job_with_result =&gt; sub ($job) {
    sleep 5;
    $job-&gt;finish({message =&gt; 'This job should have taken about 5 seconds'});
  });
</pre>
<p>For jobs that &quot;failed&quot; due to an exception, that exception will be assigned as &quot;result&quot;.</p>

<pre>  $minion-&gt;add_task(job_that_fails =&gt; sub ($job) {
    sleep 5;
    die 'This job should always fail after 5 seconds';
  });
</pre>
<p>But jobs can also fail manually with &quot;fail&quot; in Minion::Job.</p>

<pre>  $minion-&gt;add_task(job_that_fails_with_result =&gt; sub ($job) {
    sleep 5;
    $job-&gt;fail({errors =&gt; ['This job should fail after 5 seconds']});
  });
</pre>
<p>Retrieving job results is of course completely optional, and it is very common to have jobs where the result is unimportant.</p> <h3>Named queues</h3>
<p>Each job can be enqueued with &quot;enqueue&quot; in Minion into arbitrarily named queues, independent of all their other properties. This is commonly used to have separate classes of workers, for example to ensure that free customers of your web service do not negatively affect your service level agreements with paying customers. The default named queue is &quot;default&quot;, but aside from that it has no special properties.</p>

<pre>  # Use &quot;default&quot; queue
  $minion-&gt;enqueue('check_links', ['https://mojolicious.org']);
  # Use custom &quot;important&quot; queue
  $minion-&gt;enqueue('check_links', ['https://mojolicious.org'], {queue =&gt; 'important'});
</pre>
<p>For every named queue you can start as many workers as you like with the command Minion::Command::minion::worker. And each worker can process jobs from multiple named queues. So your workers can have overlapping responsibilities.</p>

<pre>  $ ./myapp.pl minion worker -q default -q important
</pre>
<p>There is one special named queue called &quot;minion_foreground&quot; that you should avoid using directly. It is reserved for debugging jobs with &quot;foreground&quot; in Minion.</p> <h3>Job progress</h3>
<p>Progress information and other job metadata can be stored in notes at any time during the life cycle of a job with &quot;note&quot; in Minion::Job. The metadata can be arbitrary data structures constructed with scalars, hash references and array references.</p>

<pre>  $minion-&gt;add_task(job_with_progress =&gt; sub ($job) {
    sleep 1;
    $job-&gt;note(progress =&gt; '25%');
    sleep 1;
    $job-&gt;note(progress =&gt; '50%');
    sleep 1;
    $job-&gt;note(progress =&gt; '75%');
    sleep 1;
    $job-&gt;note(progress =&gt; '100%');
  });
</pre>
<p>Notes, similar to job results, can be retrieved with &quot;job&quot; in Minion, all you need is the job id.</p>

<pre>  # Get job metadata
  my $progress = $minion-&gt;job($job_id)-&gt;info-&gt;{notes}{progress};
</pre>
<p>You can also use notes to store arbitrary metadata with new jobs when you create them with &quot;enqueue&quot; in Minion.</p>

<pre>  # Create job with metadata
  $minion-&gt;enqueue('job_with_progress', [], {notes =&gt; {progress =&gt; 0, something_else =&gt; [1, 2, 3]}});
</pre>
<p>The admin ui provided by Mojolicious::Plugin::Minion::Admin allows searching for jobs containing a certain note, so you can also use them to tag jobs.</p> <h3>Delayed jobs</h3>
<p>The &quot;delay&quot; option of &quot;enqueue&quot; in Minion can be used to delay the processing of a job by a certain amount of seconds (from now).</p>

<pre>  # Job will not be processed for 60 seconds
  $minion-&gt;enqueue('check_links', ['https://mojolicious.org'], {delay =&gt; 20});
</pre>
<p>You can use &quot;retry&quot; in Minion::Job to change the delay.</p>

<pre>  $job-&gt;retry({delay =&gt; 10});
</pre> <h3>Expiring jobs</h3>
<p>The &quot;expire&quot; option of &quot;enqueue&quot; in Minion can be used to limit for how many seconds (from now) a job should be valid before it expires and gets deleted from the queue.</p>

<pre>  # Job will vanish if it is not dequeued within 60 seconds
  $minion-&gt;enqueue('check_links', ['https://mojolicious.org'], {expire =&gt; 60});
</pre>
<p>You can use &quot;retry&quot; in Minion::Job to reset the expiration time.</p>

<pre>  $job-&gt;retry({expire =&gt; 30});
</pre> <h3>Custom workers</h3>
<p>In cases where you don't want to use Minion together with Mojolicious, you can just skip the plugins and write your own worker scripts.</p>

<pre>  #!/usr/bin/perl
  use strict;
  use warnings;
  use Minion;
  # Connect to backend
  my $minion = Minion-&gt;new(Pg =&gt; 'postgresql://postgres@/test');
  # Add tasks
  $minion-&gt;add_task(something_slow =&gt; sub ($job, @args) {
    sleep 5;
    say 'This is a background worker process.';
  });
  # Start a worker to perform up to 12 jobs concurrently
  my $worker = $minion-&gt;worker;
  $worker-&gt;status-&gt;{jobs} = 12;
  $worker-&gt;run;
</pre>
<p>The method &quot;run&quot; in Minion::Worker contains all features you would expect from a Minion worker and can be easily configured with &quot;status&quot; in Minion::Worker. For even more customization options Minion::Worker also has a very rich low level API you could for example use to build workers that do not fork at all.</p> <h3>Task plugins</h3>
<p>As your Mojolicious application grows, you can move tasks into application specific plugins.</p>

<pre>  package MyApp::Task::PokeMojo;
  use Mojo::Base 'Mojolicious::Plugin', -signatures;
  sub register ($self, $app, $config) {
    $app-&gt;minion-&gt;add_task(poke_mojo =&gt; sub ($job, @args) {
      $job-&gt;app-&gt;ua-&gt;get('mojolicious.org');
      $job-&gt;app-&gt;log-&gt;debug('We have poked mojolicious.org for a visitor');
    });
  }
  1;
</pre>
<p>Which are loaded like any other plugin from your application.</p>

<pre>  # Mojolicious
  $app-&gt;plugin('MyApp::Task::PokeMojo');
  # Mojolicious::Lite
  plugin 'MyApp::Task::PokeMojo';
</pre> <h3>Task classes</h3>
<p>For more flexibility, or if you are using Minion as a standalone job queue, you can also move tasks into dedicated classes. Allowing the use of Perl features such as inheritance and roles. But be aware that support for task classes is still <b>EXPERIMENTAL</b> and might change without warning!</p>

<pre>  package MyApp::Task::PokeMojo;
  use Mojo::Base 'Minion::Job', -signatures;
  sub run ($self, @args) {
    $self-&gt;app-&gt;ua-&gt;get('mojolicious.org');
    $self-&gt;app-&gt;log-&gt;debug('We have poked mojolicious.org for a visitor');
  }
  1;
</pre>
<p>Task classes are registered just like any other task with &quot;add_task&quot; in Minion and you can even register the same class with multiple names.</p>

<pre>  $minion-&gt;add_task(poke_mojo =&gt; 'MyApp::Task::PokeMojo');
</pre> <h2>MORE</h2>
<p>You can continue with Mojolicious::Guides now or take a look at the Mojolicious wiki &lt;https://github.com/mojolicious/mojo/wiki&gt;, which contains a lot more documentation and examples by many different authors.</p> <h2>SUPPORT</h2>
<p>If you have any questions the documentation might not yet answer, don't hesitate to ask in the Forum &lt;https://forum.mojolicious.org&gt; or the official IRC channel &quot;#mojo&quot; on &quot;irc.libera.chat&quot; (chat now! &lt;https://web.libera.chat/#mojo&gt;).</p>
