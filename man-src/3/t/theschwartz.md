---
title: "TheSchwartz(3)"
name: "theschwartz"
section: "3"
letter: "t"
url: "/docs/linux/man/3-theschwartz/"
description: "TheSchwartz – reliable job queue"
---

<p>TheSchwartz – reliable job queue</p> <h2>SYNOPSIS</h2>
<pre><code>    # MyApp.pm
    package MyApp;
    sub work_asynchronously {
        my %args = @_;
        my $client = TheSchwartz-&gt;new( databases =&gt; $DATABASE_INFO );
        $client-&gt;insert('MyWorker', \%args);
    }
    # myworker.pl
    package MyWorker;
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
<p>TheSchwartz is a reliable job queue system. Your application can put jobs into the system, and your worker processes can pull jobs from the queue atomically to perform. Failed jobs can be left in the queue to retry later.</p>
<p><i>Abilities</i> specify what jobs a worker process can perform. Abilities are the names of &quot;TheSchwartz::Worker&quot; sub-classes, as in the synopsis: the &quot;MyWorker&quot; class name is used to specify that the worker script can perform the job. When using the &quot;TheSchwartz&quot; client's &quot;work&quot; functions, the class-ability duality is used to automatically dispatch to the proper class to do the actual work.</p>
<p>TheSchwartz clients will also prefer to do jobs for unused abilities before reusing a particular ability, to avoid exhausting the supply of one kind of job while jobs of other types stack up.</p>
<p>Some jobs with high setup times can be performed more efficiently if a group of related jobs are performed together. TheSchwartz offers a facility to <i>coalesce</i> jobs into groups, which a properly constructed worker can find and perform at once. For example, if your worker were delivering email, you might store the domain name from the recipient's address as the coalescing value. The worker that grabs that job could then batch deliver all the mail for that domain once it connects to that domain's mail server.</p> <h2>USAGE</h2> <h3>&quot;TheSchwartz-&gt;new( %args )&quot;</h3>
<p>Optional members of %args are:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;databases&quot; <p>An arrayref of database information. TheSchwartz workers can use multiple databases, such that if any of them are unavailable, the worker will search for appropriate jobs in the other databases automatically.</p> <p>Each member of the &quot;databases&quot; value should be a hashref containing either:</p> </dd>
</dl> <ul> <li>&quot;dsn&quot; <p>The database DSN for this database.</p> </li> <li>&quot;user&quot; <p>The user name to use when connecting to this database.</p> </li> <li>&quot;pass&quot; <p>The password to use when connecting to this database.</p> </li>
</ul> <p>or</p>
<dl> 
<dt>•</dt> 
<dd>&quot;driver&quot; <p>A &quot;Data::ObjectDriver::Driver::DBI&quot; object.</p> <p>See note below.</p> </dd>
</dl> 
<ul> <li>&quot;verbose&quot; <p>A value indicating whether to log debug messages. If &quot;verbose&quot; is a coderef, it is called to log debug messages. If &quot;verbose&quot; is not a coderef but is some other true value, debug messages will be sent to &quot;STDERR&quot;. Otherwise, debug messages will not be logged.</p> </li> <li>&quot;prioritize&quot; <p>A value indicating whether to utilize the job 'priority' field when selecting jobs to be processed. If unspecified, jobs will always be executed in a randomized order.</p> </li> <li>&quot;floor&quot; <p>A value indicating the minimum priority a job needs to be for this worker to perform. If unspecified all jobs are considered.</p> </li> <li>&quot;batch_size&quot; <p>A value indicating how many jobs should be fetched from the DB for consideration.</p> </li> <li>&quot;driver_cache_expiration&quot; <p>Optional value to control how long database connections are cached for in seconds. By default, connections are not cached. To re-use the same database connection for five minutes, pass driver_cache_expiration =&gt; 300 to the constructor. Improves job throughput in cases where the work to process a job is small compared to the database connection set-up and tear-down time.</p> </li> <li>&quot;retry_seconds&quot; <p>The number of seconds after which to try reconnecting to apparently dead databases. If not given, TheSchwartz will retry connecting to databases after 30 seconds.</p> </li> <li>&quot;strict_remove_ability&quot; <p>By default when work_once does not find a job it will reset current_abilities to all_abilities and look for a job. Setting this option will prevent work_once from resetting abilities if it can't find a job for the current capabilities.</p> </li>
</ul> <h3>&quot;$client-&gt;list_jobs( %args )&quot;</h3>
<p>Returns a list of &quot;TheSchwartz::Job&quot; objects matching the given arguments. The required members of %args are:</p>
<ul> <li>&quot;funcname&quot; <p>the name of the function or a reference to an array of functions</p> </li> <li>&quot;run_after&quot; <p>the value you want to check &lt;= against on the run_after column</p> </li> <li>&quot;grabbed_until&quot; <p>the value you want to check &lt;= against on the grabbed_until column</p> </li> <li>&quot;coalesce_op&quot; <p>defaults to '=', set it to whatever you want to compare the coalesce field too if you want to search, you can use 'LIKE'</p> </li> <li>&quot;coalesce&quot; <p>coalesce value to search for, if you set op to 'LIKE' you can use '%' here, do remember that '%' searches anchored at the beginning of the string are much faster since it is can do a btree index lookup</p> </li> <li>&quot;want_handle&quot; <p>if you want all your jobs to be set up using a handle. defaults to true. this option might be removed, as you should always have this on a Job object.</p> </li> <li>&quot;jobid&quot; <p>if you want a specific job you can pass in it's ID and if it's available it will be listed.</p> </li>
</ul>
<p>It is important to remember that this function does not lock anything, it just returns as many jobs as there is up to amount of databases * $client-&gt;{batch_size}</p> <h3>&quot;$client-&gt;lookup_job( $handle_id )&quot;</h3>
<p>Returns a &quot;TheSchwartz::Job&quot; corresponding to the given handle ID.</p> <h3>&quot;$client-&gt;set_verbose( $verbose )&quot;</h3>
<p>Sets the current logging function to $verbose if it's a coderef. If not a coderef, enables debug logging to &quot;STDERR&quot; if $verbose is true; otherwise, disables logging.</p> <h2>POSTING JOBS</h2>
<p>The methods of TheSchwartz clients used by applications posting jobs to the queue are:</p> <h3>&quot;$client-&gt;insert( $job )&quot;</h3>
<p>Adds the given &quot;TheSchwartz::Job&quot; to one of the client's job databases.</p> <h3>&quot;$client-&gt;insert( $funcname, $arg )&quot;</h3>
<p>Adds a new job with function name $funcname and arguments $arg to the queue.</p> <h3>&quot;$client-&gt;insert_jobs( @jobs )&quot;</h3>
<p>Adds the given &quot;TheSchwartz::Job&quot; objects to one of the client's job databases. All the given jobs are recorded in <i>one</i> job database.</p> <h3>&quot;$client-&gt;set_prioritize( $prioritize )&quot;</h3>
<p>Set the &quot;prioritize&quot; value as described in the constructor.</p> <h3>&quot;$client-&gt;set_floor( $floor )&quot;</h3>
<p>Set the &quot;floor&lt;gt&quot; value as described in the constructor.</p> <h3>&quot;$client-&gt;set_batch_size( $batch_size )&quot;</h3>
<p>Set the &quot;batch_size&lt;gt&quot; value as described in the constructor.</p> <h3>&quot;$client-&gt;set_strict_remove_ability( $strict_remove_ability )&quot;</h3>
<p>Set the &quot;strict_remove_ability&lt;gt&quot; value as described in the constructor.</p> <h2>WORKING</h2>
<p>The methods of TheSchwartz clients for use in worker processes are:</p> <h3>&quot;$client-&gt;can_do( $ability )&quot;</h3>
<p>Adds $ability to the list of abilities $client is capable of performing. Subsequent calls to that client's &quot;work&quot; methods will find jobs requiring the given ability.</p> <h3>&quot;$client-&gt;work_once()&quot;</h3>
<p>Find and perform one job $client can do.</p> <h3>&quot;$client-&gt;work_until_done()&quot;</h3>
<p>Find and perform jobs $client can do until no more such jobs are found in any of the client's job databases.</p> <h3>&quot;$client-&gt;work( [$delay] )&quot;</h3>
<p>Find and perform any jobs $client can do, forever. When no job is available, the working process will sleep for $delay seconds (or 5, if not specified) before looking again.</p> <h3>&quot;$client-&gt;work_on($handle)&quot;</h3>
<p>Given a job handle (a scalar string) <i></i><i>$handle</i><i></i>, runs the job, then returns.</p> <h3>&quot;$client-&gt;grab_and_work_on($handle)&quot;</h3>
<p>Similar to $client-&gt;work_on($handle), except that the job will be grabbed before being run. It guarantees that only one worker will work on it (at least in the &quot;grab_for&quot; interval).</p>
<p>Returns false if the worker could not grab the job, and true if the worker worked on it.</p> <h3>&quot;$client-&gt;find_job_for_workers( [$abilities] )&quot;</h3>
<p>Returns a &quot;TheSchwartz::Job&quot; for a random job that the client can do. If specified, the job returned matches one of the abilities in the arrayref $abilities, rather than $client's abilities.</p> <h3>&quot;$client-&gt;find_job_with_coalescing_value( $ability, $coval )&quot;</h3>
<p>Returns a &quot;TheSchwartz::Job&quot; for a random job for a worker capable of $ability and with a coalescing value of $coval.</p> <h3>&quot;$client-&gt;find_job_with_coalescing_prefix( $ability, $coval )&quot;</h3>
<p>Returns a &quot;TheSchwartz::Job&quot; for a random job for a worker capable of $ability and with a coalescing value beginning with $coval.</p>
<p>Note the &quot;TheSchwartz&quot; implementation of this function uses a &quot;LIKE&quot; query to find matching jobs, with all the attendant performance implications for your job databases.</p> <h3>&quot;$client-&gt;get_server_time( $driver )&quot;</h3>
<p>Given an open driver <i></i><i>$driver</i><i></i> to a database, gets the current server time from the database.</p> <h2>THE SCOREBOARD</h2>
<p>The scoreboards can be used to monitor what the TheSchwartz::Worker sub-classes are currently working on. Once the scoreboard has been enabled in the workers with &quot;set_scoreboard&quot; method the &quot;thetop&quot; utility (shipped with TheSchwartz distribution in the &quot;extras&quot; directory) can be used to list all current jobs being worked on.</p> <h3>&quot;$client-&gt;set_scoreboard( $dir )&quot;</h3>
<p>Enables the scoreboard. Setting this to 1 or &quot;on&quot; will cause TheSchwartz to create a scoreboard file in a location it determines is optimal.</p>
<p>Passing in any other option sets the directory the TheSchwartz scoreboard directory should be created in. For example, if you set this to &quot;/tmp&quot; then this would create a directory called &quot;/tmp/theschwartz&quot; and a scoreboard file &quot;/tmp/theschwartz/scoreboard.pid&quot; in it (where pid is the current process pid.)</p> <h3>&quot;$client-&gt;scoreboard()&quot;</h3>
<p>Returns the path to the current scoreboard file.</p> <h3>&quot;$client-&gt;start_scoreboard()&quot;</h3>
<p>Writes the current job information to the scoreboard file (called by the worker in work_safely before it actually starts working)</p> <h3>&quot;$client-&gt;end_scoreboard()&quot;</h3>
<p>Appends the current job duration to the end of the scoreboard file (called by the worker in work_safely once work has been completed)</p> <h3>&quot;$client-&gt;clean_scoreboard()&quot;</h3>
<p>Removes the scoreboard file (but not the scoreboard directory.) Automatically called by TheSchwartz during object destruction (i.e. when the instance goes out of scope)</p> <h2>PASSING IN AN EXISTING DRIVER</h2>
<p>You can pass in a existing &quot;Data::Object::Driver::DBI&quot; object which also allows you to reuse exist Database handles like so:</p>

<pre>        my $dbh = DBI-&gt;connect( $dsn, &quot;root&quot;, &quot;&quot;, {
                RaiseError =&gt; 1,
                PrintError =&gt; 0,
                AutoCommit =&gt; 1,
            } ) or die $DBI::errstr;
        my $driver = Data::ObjectDriver::Driver::DBI-&gt;new( dbh =&gt; $dbh);
        return TheSchwartz-&gt;new(databases =&gt; [{ driver =&gt; $driver }]);
</pre>
<p><b>Note</b>: it's important that the &quot;RaiseError&quot; and &quot;AutoCommit&quot; flags are set on the handle for various bits of functionality to work.</p> <h2>COPYRIGHT, LICENSE &amp; WARRANTY</h2>
<p>This software is Copyright 2007, Six Apart Ltd, cpan@sixapart.com. All rights reserved.</p>
<p>TheSchwartz is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>TheSchwartz comes with no warranty of any kind.</p>
