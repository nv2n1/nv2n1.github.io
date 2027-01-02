---
title: "TheSchwartz::Worker(3)"
name: "theschwartz-worker"
section: "3"
letter: "t"
url: "/docs/linux/man/3-theschwartz-worker/"
description: "TheSchwartz::Worker – superclass for defining task behavior"
---

<p>TheSchwartz::Worker – superclass for defining task behavior</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyWorker;
    use base qw( TheSchwartz::Worker );
    sub work {
        my $class = shift;
        my TheSchwartz::Job $job = shift;
        print "Workin' hard or hardly workin'? Hyuk!!\n";
        $job-&gt;completed();
    }
    package main;
    
    my $client = TheSchwartz-&gt;new( databases =&gt; $DATABASE_INFO );
    $client-&gt;can_do('MyWorker');
    $client-&gt;work();</code></pre><h2>DESCRIPTION</h2>
<p><i>TheSchwartz::Worker</i> objects are the salt of the reliable job queuing earth. The behavior required to perform posted jobs are defined in sub-classes of <i>TheSchwartz::Worker</i>. These sub-classes are named for the ability required of a &quot;TheSchwartz&quot; client to do the job, so that the clients can dispatch automatically to the appropriate worker routine.</p>
<p>Because jobs can be performed by any machine running code for capable worker classes, &quot;TheSchwartz::Worker&quot;s are generally stateless. All mutable state is stored in the &quot;TheSchwartz::Job&quot; objects. This means all &quot;TheSchwartz::Worker&quot; methods are <i>class</i> methods, and &quot;TheSchwartz::Worker&quot; classes are generally never instantiated.</p> <h2>SUBCLASSING</h2>
<p>Define and customize how a job is performed by overriding these methods in your subclass:</p> <h3>&quot;$class-&gt;work( $job )&quot;</h3>
<p>Performs the job that required ability $class. Override this method to define how to do the job you're defining.</p>
<p>Note that will need to call &quot;$job-&gt;completed()&quot; or &quot;$job-&gt;failed()&quot; as appropriate to indicate success or failure. See TheSchwartz::Job.</p> <h3>&quot;$class-&gt;max_retries( $job )&quot;</h3>
<p>Returns the number of times workers should attempt the given job. After this many tries, the job is marked as completed with errors (that is, a &quot;TheSchwartz::ExitStatus&quot; is recorded for it) and removed from the queue. By default, returns 0.</p> <h3>&quot;$class-&gt;retry_delay( $num_failures )&quot;</h3>
<p>Returns the number of seconds after a failure workers should wait until reattempting a job that has already failed $num_failures times. By default, returns 0.</p> <h3>&quot;$class-&gt;keep_exit_status_for()&quot;</h3>
<p>Returns the number of seconds to allow a &quot;TheSchwartz::ExitStatus&quot; record for a job performed by this worker class to exist. By default, returns 0.</p> <h3>&quot;$class-&gt;grab_for()&quot;</h3>
<p>Returns the number of seconds workers of this class will claim a grabbed a job. That is, returns the length of the <i>timeout</i> after which other workers will decide a worker that claimed a job has crashed or faulted without marking the job failed. Jobs that are marked as failed by a worker are also marked for immediate retry after a delay indicated by &quot;retry_delay()&quot;.</p> <h2>USAGE</h2> <h3>&quot;$class-&gt;grab_job( $client )&quot;</h3>
<p>Finds and claims a job for workers with ability $class, using &quot;TheSchwartz&quot; client $client. This job can then be passed to &quot;work()&quot; or &quot;work_safely()&quot; to perform it.</p> <h3>&quot;$class-&gt;work_safely( $job )&quot;</h3>
<p>Performs the job associated with the worker's class name. If an error is thrown while doing the job, the job is appropriately marked as failed, unlike when calling &quot;work()&quot; directly.</p>
