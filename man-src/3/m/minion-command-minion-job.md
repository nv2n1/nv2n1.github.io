---
title: "Minion::Command::minion::job(3)"
name: "minion-command-minion-job"
section: "3"
letter: "m"
url: "/docs/linux/man/3-minion-command-minion-job/"
description: "Minion::Command::minion::job – Minion job command"
---

<p>Minion::Command::minion::job – Minion job command</p> <h2>SYNOPSIS</h2>
<pre><code>  Usage: APPLICATION minion job [OPTIONS] [IDS]
    ./myapp.pl minion job
    ./myapp.pl minion job 10023
    ./myapp.pl minion job -w
    ./myapp.pl minion job -w 23
    ./myapp.pl minion job -s
    ./myapp.pl minion job -f 10023
    ./myapp.pl minion job -q important -t foo -t bar -S inactive
    ./myapp.pl minion job -q 'host:localhost' -S inactive
    ./myapp.pl minion job -e foo -a '[23, "bar"]'
    ./myapp.pl minion job -e foo -x 1 -P 10023 -P 10024 -p 5 -q important
    ./myapp.pl minion job -e 'foo' -n '{"test":123}'
    ./myapp.pl minion job -R -d 10 -E 300 10023
    ./myapp.pl minion job --remove 10023
    ./myapp.pl minion job --retry-failed
    ./myapp.pl minion job -n '["test"]'
    ./myapp.pl minion job -L
    ./myapp.pl minion job -L some_lock some_other_lock
    ./myapp.pl minion job -b jobs -a '[12]'
    ./myapp.pl minion job -b jobs -a '[12]' 23 24 25
  Options:
    -A, --attempts &lt;number&gt;     Number of times performing this new job will be
                                attempted, defaults to 1
    -a, --args &lt;JSON array&gt;     Arguments for new job or worker remote control
                                command in JSON format
    -b, --broadcast &lt;command&gt;   Broadcast remote control command to one or more
                                workers
    -d, --delay &lt;seconds&gt;       Delay new job for this many seconds
    -E, --expire &lt;seconds&gt;      New job is valid for this many seconds before
                                it expires
    -e, --enqueue &lt;task&gt;        New job to be enqueued
    -f, --foreground            Retry job in "minion_foreground" queue and
                                perform it right away in the foreground (very
                                useful for debugging)
    -H, --history               Show queue history
    -h, --help                  Show this summary of available options
        --home &lt;path&gt;           Path to home directory of your application,
                                defaults to the value of MOJO_HOME or
                                auto-detection
    -L, --locks                 List active named locks
    -l, --limit &lt;number&gt;        Number of jobs/workers to show when listing
                                them, defaults to 100
    -m, --mode &lt;name&gt;           Operating mode for your application, defaults to
                                the value of MOJO_MODE/PLACK_ENV or
                                "development"
    -n, --notes &lt;JSON&gt;          Notes in JSON format for new job or list only
                                jobs with one of these notes
    -o, --offset &lt;number&gt;       Number of jobs/workers to skip when listing
                                them, defaults to 0
    -P, --parent &lt;id&gt;           One or more jobs the new job depends on
    -p, --priority &lt;number&gt;     Priority of new job, defaults to 0
    -q, --queue &lt;name&gt;          Queue to put new job in, defaults to "default",
                                or list only jobs in these queues
    -R, --retry                 Retry job
        --retry-failed          Retry all failed jobs at once
        --remove                Remove job
        --remove-failed         Remove all failed jobs at once
    -S, --state &lt;name&gt;          List only jobs in these states
    -s, --stats                 Show queue statistics
    -T, --tasks                 List available tasks
    -t, --task &lt;name&gt;           List only jobs for these tasks
    -U, --unlock &lt;name&gt;         Release named lock
    -w, --workers               List workers instead of jobs, or show
                                information for a specific worker
    -x, --lax &lt;bool&gt;            Jobs this job depends on may also have failed
                                to allow for it to be processed</code></pre><h2>DESCRIPTION</h2>
<p>Minion::Command::minion::job manages the Minion job queue.</p> <h2>ATTRIBUTES</h2>
<p>Minion::Command::minion::job inherits all attributes from Mojolicious::Command and implements the following new ones.</p> <h3>description</h3>
<pre>  my $description = $job-&gt;description;
  $job            = $job-&gt;description('Foo');
</pre>
<p>Short description of this command, used for the command list.</p> <h3>usage</h3>
<pre>  my $usage = $job-&gt;usage;
  $job      = $job-&gt;usage('Foo');
</pre>
<p>Usage information for this command, used for the help screen.</p> <h2>METHODS</h2>
<p>Minion::Command::minion::job inherits all methods from Mojolicious::Command and implements the following new ones.</p> <h3>run</h3>
<pre>  $job-&gt;run(@ARGV);
</pre>
<p>Run this command.</p> <h2>SEE ALSO</h2>
<p>Minion, Minion::Guide, &lt;https://minion.pm&gt;, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
