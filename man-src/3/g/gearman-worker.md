---
title: "Gearman::Worker(3)"
name: "gearman-worker"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gearman-worker/"
description: "Gearman::Worker – Worker for gearman distributed job system"
---

<p>Gearman::Worker – Worker for gearman distributed job system</p> <h2>SYNOPSIS</h2>
<pre><code>    use Gearman::Worker;
    my $worker = Gearman::Worker-&gt;new;
    $worker-&gt;job_servers(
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
    $worker-&gt;register_function($funcname =&gt; sub {
        ...
      }
    );
    $worker-&gt;work(
      on_start =&gt; sub {
        my ($jobhandle) = @_;
        ...
      },
      on_complete =&gt; sub {
        my ($jobhandle, $result) = @_;
        ...
      },
      on_fail =&gt; sub {
        my ($jobhandle, $err) = @_;
        ..
      },
      stop_if =&gt; sub {
        my ($is_idle, $last_job_time) = @_;
        # stop idle worker
        return $is_idle;
      },
    );</code></pre><h2>DESCRIPTION</h2>
<p><i>Gearman::Worker</i> is a worker class for the Gearman distributed job system, providing a framework for receiving and serving jobs from a Gearman server.</p>
<p>Callers instantiate a <i>Gearman::Worker</i> object, register a list of functions and capabilities that they can handle, then enter an event loop, waiting for the server to send jobs.</p>
<p>The worker can send a return value back to the server, which then gets sent back to the client that requested the job; or it can simply execute silently.</p> <h2>USAGE</h2> <h3>Gearman::Worker-&gt;new(%options)</h3>
<p>Creates a new <i>Gearman::Worker</i> object, and returns the object.</p>
<p>If <i>%options</i><i></i> is provided, initializes the new worker object with the settings in <i></i><i>%options</i><i></i>, which can contain:</p>
<p><i>Gearman::Worker</i> is derived from Gearman::Objects</p>
<ul> <li>job_servers <p>List of job servers. Value should be an array reference, hash reference or scalar. It will be ignored if this worker is running as a child process of a gearman server.</p> </li> <li>prefix <p>Calls <i>prefix</i> (see below) to set the prefix / namespace.</p> </li> <li>client_id <p>Unique worker identifier for &quot;job_servers&quot;.</p> </li>
</ul> <h3>$worker-&gt;prefix($prefix)</h3>
<p>Sets the namespace / prefix for the function names. This is useful for sharing job servers between different applications or different instances of the same application (different development sandboxes for example).</p>
<p>The namespace is currently implemented as a simple tab separated concatenation of the prefix and the function name.</p> <h2>EXAMPLES</h2> <h3>Summation</h3>
<p>This is an example worker that receives a request to sum up a list of integers.</p>

<pre>    use Gearman::Worker;
    use Storable qw( thaw );
    use List::Util qw( sum );
    my $worker = Gearman::Worker-&gt;new;
    $worker-&gt;job_servers('127.0.0.1');
    $worker-&gt;register_function(sum =&gt; sub { sum @{ thaw($_[0]-&gt;arg) } });
    $worker-&gt;work while 1;
</pre>
<p>See the Gearman::Client documentation for a sample client sending the <i>sum</i> job.</p> <h2>NOTE</h2>
<p>If you intend to send or receive UTF-8 data over SSL connections, beware that there is no UTF-8 support in the underlying Net::SSLeay. &quot;Forcing-Unicode-in-Perl-(Or-Unforcing-Unicode-in-Perl)&quot; in perlunicode describes proper workarounds.</p> <h2>METHODS</h2> <h3>reset_abilities</h3>
<p>This tells all the job servers that this worker can no longer do any tasks.</p>
<p><b>return</b> true if &quot;reset_abilities&quot; request successfully transmitted to &quot;job_servers&quot;</p> <h3>work(%opts)</h3>
<p>This endlessly loops. It takes an applicable job, if available, does the job, and then waits for the next one. You can pass &quot;stop_if&quot;, &quot;on_start&quot;, &quot;on_complete&quot; and &quot;on_fail&quot; callbacks in <i>%opts</i><i></i>. See &quot;SYNOPSIS&quot;</p> <h3>$worker-&gt;register_function($funcname, $subref)</h3> <h3>$worker-&gt;register_function($funcname, $timeout, $subref)</h3>
<p>Registers the function $funcname as being provided by the worker $worker, and advertises these capabilities to all of the job servers defined in this worker.</p>
<p>$subref must be a subroutine reference that will be invoked when the worker receives a request for this function. It will be passed a Gearman::Job object representing the job that has been received by the worker.</p>
<p>$timeout is an optional parameter specifying how long the jobserver will wait for your subroutine to give an answer. Exceeding this time will result in the jobserver reassigning the task and ignoring your result. This prevents a gimpy worker from ruining the 'user experience' in many situations.</p>
<p><b>return</b> true if $funcname registration successfully transmitted to &quot;job_servers&quot;</p> <h3>unregister_function($funcname)</h3>
<p>send cant_do $funcname request to job_servers</p>
<p><b>return</b> true if CANT_DO $funcname request successfully transmitted to &quot;job_servers&quot;</p> <h3>job_servers(@servers)</h3>
<p>Override Gearman::Objects method to skip job server initialization if working with Gearman::Server.</p>
<p>Calling this method will do nothing in a worker that is running as a child process of a gearman server.</p> <h3>send_work_complete($job, $v)</h3>
<p>notify the server (and listening clients) that job completed successfully</p> <h3>send_work_data($job, $data)</h3>
<p>Use this method to update the client with data from a running job.</p> <h3>send_work_warning($job, $message)</h3>
<p>Use this method to send a warning $message to the server (and any listening clients) with regard to the running &quot;job&quot;.</p> <h3>send_work_exception($job, $exception)</h3>
<p>Use this method to notify the server (and any listening clients) that the &quot;job&quot; failed with the given $exception.</p>
<p>If you are using Gearman::Client, you have to set parameter exceptions properly to get worker exception notifications.</p> <h3>send_work_fail($job)</h3>
<p>Use this method to notify the server (and any listening clients) that the job failed.</p> <h3>send_work_status($job, $numerator, $denominator)</h3>
<p>Use this method to send periodically to the server status update for long running jobs to update the percentage complete.</p> <h3>_uncache_sock($js, $reason)</h3>
<p>close TCP connection</p> <h2>WORKERS AS CHILD PROCESSES</h2>
<p>Gearman workers can be run as child processes of a parent process which embeds Gearman::Server. When such a parent process fork/execs a worker, it sets the environment variable GEARMAN_WORKER_USE_STDIO to true before launching the worker. If this variable is set to true, then the job_servers function and option for <b>new()</b> are ignored and the unix socket bound to STDIN/OUT are used instead as the IO path to the gearman server.</p>
