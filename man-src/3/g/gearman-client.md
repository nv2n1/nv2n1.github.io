---
title: "Gearman::Client(3)"
name: "gearman-client"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gearman-client/"
description: "Gearman::Client – Client for gearman distributed job system"
---

<p>Gearman::Client – Client for gearman distributed job system</p> <h2>SYNOPSIS</h2>
<pre><code>    use Gearman::Client;
    my $client = Gearman::Client-&gt;new;
    $client-&gt;job_servers(
      '127.0.0.1',
      {
        host      =&gt; '10.0.0.1',
        port      =&gt; 4730,
        socket_cb =&gt; sub {...},
        use_ssl   =&gt; 1,
        ca_file   =&gt; ...,
        cert_file =&gt; ...,
        key_file  =&gt; ...,
      }
    );
    # running a single task
    my $result_ref = $client-&gt;do_task("add", "1+2", {
      on_fail =&gt; sub {...},
      on_complete =&gt; sub {...}
    });
    print "1 + 2 = $$result_ref\n";
    # waiting on a set of tasks in parallel
    my $taskset = $client-&gt;new_task_set;
    $taskset-&gt;add_task( "add" =&gt; "1+2", {
       on_complete =&gt; sub { ... }
    });
    $taskset-&gt;add_task( "divide" =&gt; "5/0", {
       on_fail =&gt; sub { print "divide by zero error!\n"; },
    });
    $taskset-&gt;wait;</code></pre><h2>DESCRIPTION</h2>
<p><i>Gearman::Client</i> is a client class for the Gearman distributed job system, providing a framework for sending jobs to one or more Gearman servers. These jobs are then distributed out to a farm of workers.</p>
<p>Callers instantiate a <i>Gearman::Client</i> object and from it dispatch single tasks, sets of tasks, or check on the status of tasks.</p>
<p><i>Gearman::Client</i> is derived from Gearman::Objects</p> <h2>USAGE</h2> <h3>Gearman::Client-&gt;new(%options)</h3>
<p>Creates a new <i>Gearman::Client</i> object, and returns the object.</p>
<p>If <i>%options</i><i></i> is provided, initializes the new client object with the settings in <i></i><i>%options</i><i></i>, which can contain:</p>
<ul> <li>exceptions <p>If true, the client sends an OPTION_REQ exceptions &lt;http://gearman.org/protocol/&gt; request for each connection to the job server. This causes job server to forward WORK_EXCEPTION packets to the client.</p> </li> <li>job_servers <p>List of job servers. Value should be an array reference, hash reference or scalar.</p> <p>Calls Gearman::Objects to set <i>job_servers</i></p> </li> <li>prefix <p>Calls <i>prefix</i> (see Gearman::Objects) to set the prefix / namespace.</p> </li> <li>command_timeout <p>Maximum time a gearman command should take to get a result (not a job timeout)</p> <p>default: 30 seconds</p> </li> <li>backoff_max <p>Max number of failed connection attempts before an job server will be temporary disabled</p> <p>default: 90</p> </li>
</ul> <h2>EXAMPLES</h2> <h3>Summation</h3>
<p>This is an example client that sends off a request to sum up a list of integers.</p>

<pre>    use Gearman::Client;
    use Storable qw( freeze );
    my $client = Gearman::Client-&gt;new;
    $client-&gt;job_servers('127.0.0.1');
    my $tasks = $client-&gt;new_task_set;
    my $handle = $tasks-&gt;add_task(sum =&gt; freeze([ 3, 5 ]), {
        on_complete =&gt; sub { print ${ $_[0] }, &quot;\n&quot; }
    });
    $tasks-&gt;wait;
</pre>
<p>See the Gearman::Worker documentation for the worker for the <i>sum</i> function.</p> <h2>NOTE</h2>
<p>If you intend using UTF-8 data with SSL based connection, beware there is no UTF-8 support in underlying Net::SSLeay. &quot;Forcing-Unicode-in-Perl-(Or-Unforcing-Unicode-in-Perl)&quot; in perlunicode describes proper workarounds.</p> <h2>METHODS</h2> <h3><b>new_task_set()</b></h3>
<p>Creates and returns a new Gearman::Taskset object.</p> <h3><b>get_job_server_status()</b></h3>
<p><b>return</b> &quot;{job_server =&gt; {job =&gt; {capable, queued, running}}}&quot;</p> <h3><b>get_job_server_jobs()</b></h3>
<p>supported only by Gearman::Server</p>
<p><b>return</b> &quot;{job-server =&gt; {job =&gt; {address, listeners, key}}}&quot;</p> <h3><b>get_job_server_clients()</b></h3>
<p>supported only by Gearman::Server</p> <h3>do_task($task)</h3> <h3>do_task($funcname, $arg, \%options)</h3>
<p>Dispatches a task and waits on the results. May either provide a Gearman::Task object, or the 3 arguments that the Gearman::Task constructor takes.</p>
<p><b>return</b> scalarref of WORK_COMPLETE result, or undef on failure.</p> <h3>dispatch_background($func, $arg_p, $options_hr)</h3> <h3>dispatch_background($task)</h3>
<p>Dispatches a &quot;task&quot; and doesn't wait for the result. Return value is an opaque scalar that can be used to refer to the task with get_status.</p>
<p><b>It is strongly recommended to set</b> Gearman::Task &quot;uniq&quot; <b>option</b> to insure gearmand does not squash jobs if it store background jobs in a persistence backend. See the issue #87 &lt;https://github.com/gearman/gearmand/issues/87#issuecomment-291119785&gt;</p>
<p><b>return</b> the handle from the jobserver, or undef on failure</p> <h3>run_hook($name)</h3>
<p>run a hook callback if defined</p> <h3>add_hook($name, $cb)</h3>
<p>add a hook</p> <h3>get_status($handle)</h3>
<p>The Gearman Server will assign a scalar job handle when you request a background job with dispatch_background. Save this scalar, and use it later in order to request the status of this job.</p>
<p><b>return</b> Gearman::JobStatus on success</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006-2007 Six Apart, Ltd.</p>
<p>License granted to use/distribute under the same terms as Perl itself.</p> <h2>WARRANTY</h2>
<p>This is free software. This comes with no warranty whatsoever.</p> <h2>AUTHORS</h2>
<pre> Brad Fitzpatrick (&lt;brad at danga dot com&gt;)
 Jonathan Steinert (&lt;hachi at cpan dot org&gt;)
 Alexei Pastuchov (&lt;palik at cpan dot org&gt;) co-maintainer
</pre> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/p-alik/perl-Gearman.git&gt;</p>
