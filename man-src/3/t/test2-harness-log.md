---
title: "Test2::Harness::Log(3)"
name: "test2-harness-log"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-harness-log/"
description: "Test2::Harness::Log – Documentation about the Test2::Harness log file."
---

<p>Test2::Harness::Log – Documentation about the Test2::Harness log file.</p> <h2>DESCRIPTION</h2>
<p>Test2::Harness aka App::Yath produces a rich/complete log when asked to do so. This module documents the log format.</p> <h2>COMPRESSION</h2>
<p>Test2::Harness can output log files uncompressed, compressed in gzip, or compressed in bzip2.</p> <h2>FORMAT</h2>
<p>The log file is in jsonl format. Each line of the log can be indepentantly parsed as json. Each line represents a single event Test2::Harness processed during a run. These events will be in the original order Test2::Harness processed them in (may not be chronological to when they were generated as generation, collection, processing, and rendering are handled in different processes. A complete log will be terminated by the string &quot;null&quot;, which is also valid json. If a log is missing this terminator it is considered an incomplete log.</p> <h3>EVENTS</h3>
<p><b>Please note:</b> Older versions of Test2::Harness produced less complete events, this covers all current fields, if you are attempting to handle very old logs some of these fields may be missing.</p>
<p>Each event will have the following fields:</p>

<pre>    {
       &quot;event_id&quot; : &quot;CD01CD30-D535-11EA-9B6A-D90F9664FE12&quot;,
       &quot;job_id&quot;   : 0,
       &quot;job_try&quot;  : null,
       &quot;run_id&quot;   : &quot;CCF98E54-D535-11EA-915A-D70F9664FE12&quot;,
       &quot;stamp&quot;    : 1596423763.76517,
       &quot;facet_data&quot; : {
          &quot;harness&quot; : {
             &quot;event_id&quot; : &quot;CD01CD30-D535-11EA-9B6A-D90F9664FE12&quot;,
             &quot;job_id&quot; : 0,
             &quot;job_try&quot; : null,
             &quot;run_id&quot; : &quot;CCF98E54-D535-11EA-915A-D70F9664FE12&quot;
          },
          ...
       }
    }
</pre>
<dl> 
<dt>event_id : &quot;UUID_OR_STRING&quot;</dt> 
<dd>Typically this will be a UUID, but when UUIDs cannot be generated it may have a different unique identifier. This will always be a string. This may never be NULL, if it is NULL then that is a bug and should be reported.</dd> 
<dt>job_id : &quot;0_OR_UUID_OR_STRING&quot;</dt> 
<dd>ID 0 is special in that it represents the test harness itself, and not an actual test being run. Normally the job_id will be a UUID, but may be another unique string if UUID generation is disabled or not available.</dd> 
<dt>job_try : INTEGER_OR_NULL</dt> 
<dd>For &quot;job_id =&gt; 0&quot; this will be &quot;NULL&quot; for any other job this will be an intgeger of 0 or greater. This is 0 for the first time a test job is run, if a job is re-run due to failure (or any other reason) this will be incremented to tell you what run it is. When a job is re-run it keeps the same job ID, you can use this to distinguish events from each run of the job.</dd> 
<dt>run_id : &quot;UUID_OR_STRING&quot;</dt> 
<dd>This is the run_id of the entire yath test run. This should be the same for every event in any given log.</dd> 
<dt>stamp : UNIX_TIME_STAMP</dt> 
<dd>Timestamp of the event. This is NORMALLY set when an event is generated, however if an event does not have its own time stamp yath will give it a timestamp upon collection. Events without timestamps happen if the test outputs TAP instead of Test2::Event objects, or if a tool misbehaves in some way.</dd> 
<dt>facet_data : HASH</dt> 
<dd>This contains all the the data of the event, such as if an assertion was made, what file name and line number generated it, etc. <p>In addition to the original facets of the event, Test2::Harness may inject the following facets (or generate completely new events to convey these facets).</p> </dd>
</dl> <dl> 
<dt>harness_final</dt> 
<dd>This will contain the final summary data from the end of the test run.  <pre>    {
        # Was the test run a success, or were there failures?
        pass =&gt; $BOOL,
        # What tests failed?
        failed =&gt; [
            [
                $job_id,    # Job id of the job that failed
                $file,      # Test filename
            ],
            ...
        ],
        # What tests had to be retried, and did they eventually pass?
        retried =&gt; [
            [
                $job_id,            # Job id of the job that was retied
                $tries,             # Number of tries attempted
                $file,              # Test filename
                $eventually_passed, # 'YES' if it eventually passed, 'NO' if no try ever passed.
            ],
            ...
        ],
        # What tests setn a halt event (such as bail-out, or skip the rest)
        halted =&gt; [
            [
                $job_id,    # Job id of the test
                $file,      # Test filename
                $halt,      # Halt code
            ],
            ...
        ],
        # What tests were never run (maybe because of a bail-out, or an internal error)
        unseen =&gt; [
            [
                $job_id,    # Job id of the test
                $file,      # Test filename
            ],
            ...
        ],
    }
    </pre> </dd> 
<dt>harness_watcher</dt> 
<dd>Internal use only, subject to change, do not rely on it.</dd> 
<dt>harness_job</dt> 
<dd>A hash representation of an Test2::Harness::Runner::Job object. <p><b>Note:</b> This is done via a transformation, several methods have their values stored in this hash when the original object does not directly store them.</p> </dd> 
<dt>harness_job_end</dt> 
<dd> <pre>    {
        file     =&gt; $provided_path_to_test_file,
        rel_file =&gt; $relative_path_to_test_file,
        abs_file =&gt; $absolute_path_to_test_file,
        fail  =&gt; $BOOL,
        retry =&gt; $INTEGER,         # Number of retries left
        stamp =&gt; $UNIX_TIMESTAMP,  # Timestamp of when the test completed
        # May not be present
        skip  =&gt; $STRING,          # Reason test was skipped (if it was skipped)
        times =&gt; $TIMING_DATA,     # See below
    }
    </pre> <p>The &quot;times&quot; field is populated by calling data_dump() on an Test2::Harness::Auditor::TimeTracker Object.</p> </dd> 
<dt>harness_job_exit</dt> 
<dd>This represents when the test job exited.  <pre>    {
        exit  =&gt; $WSTAT,
        retry =&gt; $INTEGER
        stamp =&gt; $UNIX_TIMESTAMP
    }
    </pre> </dd> 
<dt>harness_job_fields</dt> 
<dd>Extra data attached to the harness job, usually from an Test2::Harness::Plugin via inject_run_data().</dd> 
<dt>harness_job_launch</dt> 
<dd>This facet is almost always in the same event as the &quot;harness_job_start&quot; facet. <i>NOTE:</i> While writing these docs the author wonders if this facet is unnecessary...  <pre>    {
        stamp =&gt; $UNIX_TIMESTAMP,
        rety  =&gt; $INTEGER,
    }
    </pre> </dd> 
<dt>harness_job_queued</dt> 
<dd>This data is produced by the &quot;queue_item&quot; method in Test2::Harness::TestFile. <p>This contains the data about a test job conveyed by the queue. This usually contains data that will later be used by Test2::Harness::Runner::Job. It is better to use the &quot;harness_job&quot; facet, which contains the final data used to run the job.</p> <p>The following 3 fields are the only ones likely to be useful to most people:</p>  <pre>    {
        file   =&gt; $ORIGINAL_PATH_TO_FILE,
        job_id =&gt; $UUID_OR_STRING,
        stamp  =&gt; $UNIX_TIMESTAMP,
    }
    </pre> </dd> 
<dt>harness_job_start</dt> 
<dd>This facet is sent in an event as soon as a job starts. The data in this facet is mainly intended to convey necessary information to a renderer so that it can render the fact that a job started.  <pre>    {
        file     =&gt; $provided_path_to_test_file,
        rel_file =&gt; $relative_path_to_test_file,
        abs_file =&gt; $absolute_path_to_test_file,
        stamp =&gt; $UNIX_TIMESTAMP,  # Timestamp of when the test completed
        job_id =&gt; $UUID_OR_STRING,
        details =&gt; &quot;Job UUID_OR_STRING started at $UNIX_TIMESTAMP&quot;,
    }
    </pre> </dd> 
<dt>harness_run</dt> 
<dd>A hash representation of an Test2::Harness::Run object.</dd>
</dl>  <h2>SOURCE</h2>
<p>The source code repository for Test2-Harness can be found at <i>http://github.com/Test-More/Test2-Harness/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2020 Chad Granum &lt;exodist7@gmail.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
