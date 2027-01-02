---
title: "TheSchwartz::Job(3)"
name: "theschwartz-job"
section: "3"
letter: "t"
url: "/docs/linux/man/3-theschwartz-job/"
description: "TheSchwartz::Job – jobs for the reliable job queue"
---

<p>TheSchwartz::Job – jobs for the reliable job queue</p> <h2>SYNOPSIS</h2>
<pre><code>    my $client = TheSchwartz-&gt;new( databases =&gt; $DATABASE_INFO );
    my $job = TheSchwartz::Job-&gt;new_from_array('MyWorker', [ foo =&gt; 'bar' ]);
    $client-&gt;insert($job);
    $job = TheSchwartz::Job-&gt;new(
        funcname =&gt; 'MyWorker',
        uniqkey  =&gt; 7,
        arg      =&gt; [ foo =&gt; 'bar' ],
    );
    $client-&gt;insert($job);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;TheSchwartz::Job&quot; models the jobs that are posted to the job queue by your application, then grabbed and performed by your worker processes.</p>
<p>&quot;TheSchwartz::Job&quot; is a &quot;Data::ObjectDriver&quot; model class. See Data::ObjectDriver::BaseObject.</p> <h2>FIELDS</h2>
<p>&quot;TheSchwartz::Job&quot; objects have these possible fields:</p> <h3>&quot;jobid&quot;</h3>
<p>The unique numeric identifier for this job. Set automatically when saved.</p> <h3>&quot;funcid&quot;</h3>
<p>The numeric identifier for the type of job to perform. &quot;TheSchwartz&quot; clients map function names (also known as abilities and worker class names) to these numbers using &quot;TheSchwartz::FuncMap&quot; records.</p> <h3>&quot;arg&quot;</h3>
<p>Arbitrary state data to supply to the worker process for this job. If specified as a reference, the data is frozen to a blob with the &quot;Storable&quot; module.</p> <h3>&quot;uniqkey&quot;</h3>
<p>An arbitrary string identifier used to prevent applications from posting duplicate jobs. At most one with the same &quot;uniqkey&quot; value can be posted to a single &quot;TheSchwartz&quot; database.</p> <h3>&quot;insert_time&quot;</h3>
<p>The &quot;insert_time&quot; field is not used.</p> <h3>&quot;run_after&quot;</h3>
<p>The UNIX system time after which the job can next be attempted by a worker process. This time stamp is set when a job is first created or is released after a failure.</p> <h3>&quot;grabbed_until&quot;</h3>
<p>The UNIX system time after which the job can next be available by a worker process. This time stamp is set when a job is grabbed by a worker process, and reset to 0 when is released due to failure to complete the job.</p> <h3>&quot;priority&quot;</h3>
<p>An integer value to specify the priority of the job to be executed; larger numbers mean higher priority. See &quot;prioritize&quot; property of TheSchwartz for details.</p> <h3>&quot;coalesce&quot;</h3>
<p>A string used to discover jobs that can be efficiently pipe-lined with a given job due to some shared resource. For example, for email delivery jobs, the domain of an email address could be used as the &quot;coalesce&quot; value. A worker process could then deliver all the mail queued for a given mail host after connecting to it once.</p> <h2>USAGE</h2> <h3>&quot;TheSchwartz::Job-&gt;new( %args )&quot;</h3>
<p>Returns a new job object with the given data. Members of %args can be keyed on any of the fields described above, or &quot;funcname&quot;.</p> <h3>&quot;TheSchwartz::Job-&gt;new_from_array( $funcname, $arg )&quot;</h3>
<p>Returns a new job with the given function name (also called <i>ability</i> or <i>worker class</i>), and the scalar or reference $arg for an argument.</p> <h3>&quot;$job-&gt;funcname([ $funcname ])&quot;</h3>
<p>Returns the function name for the given job, after setting it to $funcname, if specified.</p> <h3>&quot;$job-&gt;handle([ $handle ])&quot;</h3>
<p>Returns the &quot;TheSchwartz::JobHandle&quot; object describing this job, after setting it to $handle, if specified. A <i>job handle</i> is a convenience class for accessing other records related to jobs; as its convenience methods are also available directly from &quot;TheSchwartz::Job&quot; instances, you will usually not need to work directly with job handles.</p> <h3>&quot;$job-&gt;driver()&quot;</h3>
<p>Returns the &quot;Data::ObjectDriver&quot; object driver for accessing the database in which $job is stored. See Data::ObjectDriver.</p> <h3>&quot;$job-&gt;add_failure( $msg )&quot;</h3>
<p>Records and returns a new &quot;TheSchwartz::Error&quot; object representing a failure to perform $job, for reason $msg.</p> <h3>&quot;$job-&gt;exit_status()&quot;</h3>
<p>Returns the <i>exit status</i> specified by the worker that either completed the job or declared it failed permanently. The exit status for a job will be available for a period of time after the job has exited the queue. That time is defined in the job's worker class's &quot;keep_exit_status_for()&quot; method.</p> <h3>&quot;$job-&gt;failure_log()&quot;</h3>
<p>Returns a list of the error messages specified to &quot;add_failure()&quot; when a worker failed to perform the given job.</p> <h3>&quot;$job-&gt;failures()&quot;</h3>
<p>Returns the number of times a worker has grabbed this job, only to fail to complete it.</p> <h3>&quot;$job-&gt;set_exit_status( $status )&quot;</h3>
<p>Records the exit status of the given job as $status.</p> <h3>&quot;$job-&gt;did_something([ $value ])&quot;</h3>
<p>Returns whether the given job has been completed or failed since it was created or loaded, setting whether it has to $value first, if specified.</p> <h3>&quot;$job-&gt;was_declined()&quot;</h3>
<p>Sets (if given an argument) and returns the value of the was_declined flag for a job object. See also &quot;$job-&gt;declined()&quot;</p> <h3>&quot;$job-&gt;debug( $msg )&quot;</h3>
<p>Sends the given message to the job's &quot;TheSchwartz&quot; client as debug output.</p> <h3>&quot;$job-&gt;set_as_current()&quot;</h3>
<p>Set $job as the current job being performed by its associated &quot;TheSchwartz&quot; client.</p> <h2>WORKING</h2>
<p>&quot;TheSchwartz::Worker&quot; classes should use these methods to update the status of their jobs:</p> <h3>&quot;$job-&gt;completed()&quot;</h3>
<p>Records that the given job has been fully performed and removes it from the job queue. Completing a job records its exit status as 0.</p> <h3>&quot;$job-&gt;failed( $msg, $exit_status )&quot;</h3>
<p>Records that the worker performing this job failed to complete it, for reason $msg.</p>
<p>If workers have not failed to complete the job more times than the maximum number of retries for that type of job, the job will be reattempted after its retry delay has elapsed. The maximum number of retries and the delay before a retry are defined in the job's worker class definition as &quot;max_retries()&quot; and &quot;retry_delay()&quot; respectively.</p>
<p>If workers <i>have</i> exceeded the maximum number of reattempts for this job, the job's exit status is recorded as $exit_status, and the job is removed from the queue. If $exit_status is not defined or 0, the job will be recorded with an exit status of 1, to indicate a failure.</p> <h3>&quot;$job-&gt;permanent_failure( $msg, $exit_status )&quot;</h3>
<p>Records that the worker performing this job failed to complete it, as in &quot;failed()&quot;, but that the job should <i>not</i> be reattempted, no matter how many times the job has been attempted before. The job's exit status is thus recorded as $exit_status (or 1), and the job is removed from the queue.</p> <h3>&quot;$job-&gt;declined([ $run_after ])&quot;</h3>
<p>Report that the job has been declined for handling at this time, which means that the job will be retried after the next grabbed_until interval, and does not count against the max_retries count.</p>
<p>If $run_after is set then the job will be grabbed_until will be reset and the job will be reconsidered at $run_after, and does not count against the max_retries count.</p> <h3>&quot;$job-&gt;replace_with( @jobs )&quot;</h3>
<p>Atomically replaces the single job $job with the given set of jobs.</p>
<p>This can be used to decompose one &quot;meta job&quot; posted by your application into a set of jobs workers can perform, or to post a job or jobs required to complete the process already partly performed.</p> <h2>SEE ALSO</h2>
<p>Data::ObjectDriver, Data::ObjectDriver::BaseObject, Storable</p>
