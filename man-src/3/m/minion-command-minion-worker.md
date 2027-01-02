---
title: "Minion::Command::minion::worker(3)"
name: "minion-command-minion-worker"
section: "3"
letter: "m"
url: "/docs/linux/man/3-minion-command-minion-worker/"
description: "Minion::Command::minion::worker – Minion worker command"
---

<p>Minion::Command::minion::worker – Minion worker command</p> <h2>SYNOPSIS</h2>
<pre><code>  Usage: APPLICATION minion worker [OPTIONS]
    ./myapp.pl minion worker
    ./myapp.pl minion worker -m production -I 15 -C 5 -R 3600 -j 10
    ./myapp.pl minion worker -q important -q default
    ./myapp.pl minion worker -L foo=2 -L bar=5
  Options:
    -C, --command-interval &lt;seconds&gt;     Worker remote control command interval,
                                         defaults to 10
    -D, --dequeue-timeout &lt;seconds&gt;      Maximum amount of time to wait for
                                         jobs, defaults to 5
    -h, --help                           Show this summary of available options
        --home &lt;path&gt;                    Path to home directory of your
                                         application, defaults to the value of
                                         MOJO_HOME or auto-detection
    -I, --heartbeat-interval &lt;seconds&gt;   Heartbeat interval, defaults to 300
    -j, --jobs &lt;number&gt;                  Maximum number of jobs to perform
                                         parallel in forked worker processes
                                         (not including spare processes),
                                         defaults to 4
    -L, --limit &lt;name&gt;=&lt;number&gt;          Limit number of jobs for a specific
                                         task
    -m, --mode &lt;name&gt;                    Operating mode for your application,
                                         defaults to the value of
                                         MOJO_MODE/PLACK_ENV or "development"
    -q, --queue &lt;name&gt;                   One or more queues to get jobs from,
                                         defaults to "default"
    -R, --repair-interval &lt;seconds&gt;      Repair interval, up to half of this
                                         value can be subtracted randomly to
                                         make sure not all workers repair at the
                                         same time, defaults to 21600 (6 hours)
    -s, --spare &lt;number&gt;                 Number of spare worker processes to
                                         reserve for high priority jobs,
                                         defaults to 1
    -S, --spare-min-priority &lt;number&gt;    Minimum priority of jobs to use spare
                                         worker processes for, defaults to 1</code></pre><h2>DESCRIPTION</h2>
<p>Minion::Command::minion::worker starts a Minion worker. You can have as many workers as you like.</p> <h2>WORKER SIGNALS</h2>
<p>The Minion::Command::minion::worker process can be controlled at runtime with the following signals.</p> <h3>INT, TERM</h3>
<p>Stop gracefully after finishing the current jobs.</p> <h3>QUIT</h3>
<p>Stop immediately without finishing the current jobs.</p> <h2>JOB SIGNALS</h2>
<p>The job processes spawned by the Minion::Command::minion::worker process can be controlled at runtime with the following signals.</p> <h3>INT, TERM</h3>
<p>This signal starts out with the operating system default and allows for jobs to install a custom signal handler to stop gracefully.</p> <h3>USR1, USR2</h3>
<p>These signals start out being ignored and allow for jobs to install custom signal handlers.</p> <h2>REMOTE CONTROL COMMANDS</h2>
<p>The Minion::Command::minion::worker process can be controlled at runtime through Minion::Command::minion::job, from anywhere in the network, by broadcasting the following remote control commands.</p> <h3>jobs</h3>
<pre>  $ ./myapp.pl minion job -b jobs -a '[10]'
  $ ./myapp.pl minion job -b jobs -a '[10]' 23
</pre>
<p>Instruct one or more workers to change the number of jobs to perform concurrently. Setting this value to 0 will effectively pause the worker. That means all current jobs will be finished, but no new ones accepted, until the number is increased again. Note that &quot;spare&quot; might need to be adjusted if high priority jobs should be paused as well.</p> <h3>kill</h3>
<pre>  $ ./myapp.pl minion job -b kill -a '[&quot;INT&quot;, 10025]'
  $ ./myapp.pl minion job -b kill -a '[&quot;INT&quot;, 10025]' 23
</pre>
<p>Instruct one or more workers to send a signal to a job that is currently being performed. This command will be ignored by workers that do not have a job matching the id. That means it is safe to broadcast this command to all workers.</p> <h3>spare</h3>
<pre>  $ ./myapp.pl minion job -b spare -a '[1]'
  $ ./myapp.pl minion job -b spare -a '[1]' 23
</pre>
<p>Instruct one or more workers to change the number of spare worker processes to reserve for high priority jobs. Setting this value to 0 will effectively disable the feature, this is required to pause the worker. That means all current high priority jobs will be finished, but no new ones accepted, until the number is increased again.</p> <h3>stop</h3>
<pre>  $ ./myapp.pl minion job -b stop -a '[10025]'
  $ ./myapp.pl minion job -b stop -a '[10025]' 23
</pre>
<p>Instruct one or more workers to stop a job that is currently being performed immediately. This command will be ignored by workers that do not have a job matching the id. That means it is safe to broadcast this command to all workers.</p> <h2>ATTRIBUTES</h2>
<p>Minion::Command::minion::worker inherits all attributes from Mojolicious::Command and implements the following new ones.</p> <h3>description</h3>
<pre>  my $description = $worker-&gt;description;
  $worker         = $worker-&gt;description('Foo');
</pre>
<p>Short description of this command, used for the command list.</p> <h3>usage</h3>
<pre>  my $usage = $worker-&gt;usage;
  $worker   = $worker-&gt;usage('Foo');
</pre>
<p>Usage information for this command, used for the help screen.</p> <h2>METHODS</h2>
<p>Minion::Command::minion::worker inherits all methods from Mojolicious::Command and implements the following new ones.</p> <h3>run</h3>
<pre>  $worker-&gt;run(@ARGV);
</pre>
<p>Run this command.</p> <h2>SEE ALSO</h2>
<p>Minion, Minion::Guide, &lt;https://minion.pm&gt;, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
