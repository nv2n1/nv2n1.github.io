---
title: "Test2::Harness::Runner::Resource(3)"
name: "test2-harness-runner-resource"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-harness-runner-resource/"
description: "Test2::Harness::Runner::Resource – Base class for resource management classes"
---

<p>Test2::Harness::Runner::Resource – Base class for resource management classes</p> <h2>DESCRIPTION</h2>
<p>Sometimes you have limited resources that must be shared/divided between tests that run concurrently. Resource classes give you a way to leverage the IPC system used by Test2::Harness to manage resource assignment and recovery.</p> <h2>SYNOPSIS</h2>
<p>Here is a resource class that simply assigns an integer to each test. It would be possible to re-use integers, but since there are infinite integers this example is kept simple and just always grabs the next one.</p><pre><code>    package Test2::Harness::Runner::Resource::Foo;
    use strict;
    use warnings;
    use parent 'Test2::Harness::Runner::Resource';
    sub setup {
        my $class = shift; # NOT AN INSTANCE
        ...
    }
    sub available {
        my $self = shift;
        my ($task) = @_;
        # There are an infinite amount of integers, so we always return true
        return 1;
    }
    sub assign {
        my $self = shift;
        my ($task, $state) = @_;
        # Next ID, do not record the state change yet!
        my $id = 1 + ($self-&gt;{ID} //= 0);
        print "ASSIGN: $id = $task-&gt;{job_id}\n";
        # 'record' should get whatever we need to record the resource, whatever you
        # pass in will become the argument to the record() sub below. This may be a
        # scalar, a hash, an array, etc. It will be serialized to JSON before
        # record() sees it.
        $state-&gt;{record} = $id;
        # Pass the resource into the test, this can be done as envronment variables
        # and/or arguments to the test (@ARGV).
        $state-&gt;{env_vars}-&gt;{FOO_ID} = $id;
        push @{$state-&gt;{args}} =&gt; $id;
        # The return is ignored.
        return;
    }
    sub record {
        my $self = shift;
        my ($job_id, $record_arg_from_assign) = @_;
        # The ID from $state-&gt;{record}-&gt;{$pkg} in assign.
        my $id = $record_arg_from_assign;
        # Update our internal state to reflect the new ID.
        $self-&gt;{ID} = $id;
        # Add a mapping of what job ID gets what integer ID.
        $self-&gt;{ID_TO_JOB_ID}-&gt;{$id}     = $job_id;
        $self-&gt;{JOB_ID_TO_ID}-&gt;{$job_id} = $id;
        print "RECORD: $id = $job_id\n";
        # The return is ignored
    }
    sub tick {
        my $self = shift;
        # This is called by only 1 process at a time and gives you a way to do
        # extra stuff at a regular interval without other processes trying to
        # do the same work at the same time.
        # For example, if a database is left in a dirty state after it is
        # released, you can fire off a cleanup action here knowing no other
        # process will run it at the same time. You can also be sure no record
        # messages will be sent while this sub is running as the process it
        # runs in has a lock.
        ...
    }
    sub release {
        my $self = shift;
        my ($job_id) = @_;
        # Clear the internal mapping, the integer ID is now free. Theoretically it
        # can be reused, but this example is not that complex.
        my $id = delete $self-&gt;{JOB_ID_TO_ID}-&gt;{$job_id};
        # This is called for all tests that complete, even if they did not use
        # this resource, so we return if the job_id is not applicable.
        return unless defined $id;
        delete $self-&gt;{ID_TO_JOB_ID}-&gt;{$id};
        print "  FREE: $id = $job_id\n";
        # The return is ignored
    }
    sub cleanup {
        my $self = shift;
        print "CLEANUP!\n";
    }
    1;</code></pre><p>The print statements generated will look like this when running 2 tests concurrently:</p><pre><code>    yath test -R Foo -j2 t/testA.t t/testB.t
    [...]
    (INTERNAL)     ASSIGN: 1 = 4F7CF5F6-E43F-11EA-9199-24FCBF610F44
    (INTERNAL)     RECORD: 1 = 4F7CF5F6-E43F-11EA-9199-24FCBF610F44
    (INTERNAL)     ASSIGN: 2 = E19CD98C-E436-11EA-8469-8DF0BF610F44
    (INTERNAL)     RECORD: 2 = E19CD98C-E436-11EA-8469-8DF0BF610F44
    (INTERNAL)       FREE: 1 = 4F7CF5F6-E43F-11EA-9199-24FCBF610F44
    (INTERNAL)       FREE: 2 = E19CD98C-E436-11EA-8469-8DF0BF610F44
    (INTERNAL)     CLEANUP!
    [...]</code></pre><p>Depending on the tests run the 'FREE' prints may be out of order.</p><h2>WORKFLOW</h2> <h3>HOW STATE IS MANAGED</h3>
<p>Depending on your preload configuration, yath may have several runners launching tests. If a runner has nothing to do it will lock the queue and try to find the next test that should be run. Only 1 of the runners will be in control of the queue at any given time, but the control of the queue may pass between runners. To manage this there is a mechanism to record messages that allow each runner to maintain a copy of the current state.</p> <h3>CHECK IF RESOURCES ARE AVAILABLE</h3>
<p>Each runner will have an instance of your resource class. When the runner is in control of the queue, and wants to designate the next test to run, it will check with the resource classes to make sure the correct resources are available. To do that it will call available($task) on each resource instance.</p>
<p>The $task will contain the specification for the test, it is a hashref, and you <b>SHOULD NOT</b> modify it. The only key most people care about is the 'file' key, which has the test file that will be run if resources are available.</p>
<p>If resources are available, or if the specific file does not need the resource, the available() method should return true. If the file does need your resource(s), and none are available, this should return false. If any resource class returns false it means the test cannot be run yet and the runner will look for another test to run.</p>
<p>If available() returns a negative value (e.g. -1), the resource is considered permanently unavailable. By default the test will be skipped. If the &quot;--fail-on-resource-skip&quot; runner option is enabled, the test will be marked as a failure instead.</p> <h3>ASSIGN A RESOURCE</h3>
<p>If the runner has determined the test can be run, and all necessary resources are available, it will then call &quot;assign($task, $state)&quot; on all resource class instances. At this time the resource class should decide what resource(s) to assign to the class.</p>
<p><b>CRITICAL NOTE:</b> the assing() method <b>MUST NOT</b> alter any internal state on the resource class instance. State modification must wait for the record() method to be called. This is because the assign() method is only called in one runner process, the record() method call will happen in every runner process to insure they all have the same internal state.</p>
<p>The <b>assign()</b> sub should modify the $state hash, which has 3 keys:</p>
<dl> 
<dt>env_vars =&gt; {}</dt> 
<dd>Env vars to set for the test</dd> 
<dt>args =&gt; []</dt> 
<dd>Arguments to pass to the test</dd> 
<dt>record =&gt; ...</dt> 
<dd>Data needed to record the state change for resource classes. Can be a scalar, hashref, arrayref, etc. It will be serialized to JSON to be passed between processes.</dd>
</dl> <h3>RECORD A RESOURCE</h3>
<p>Once a resource is assigned, a message will be sent to all runner processes <b>INCLUDING THE ONE THAT DID THE ASSIGN</b> that says it should call &quot;record($job_id, $record_val)&quot; on your resource class instance. Your resource class instance must use this to update the state so that once done ALL processes will have the proper internal state.</p>
<p>The $record_val is whatever you put into &quot;$state-&gt;{record}&quot; in the assign() method above.</p> <h3>QUEUE MANAGEMENT IS UNLOCKED</h3>
<p>Once the above has been done, queue management will be unlocked. You can be guarenteed that only one process will be run the available(), and assign() sequence at a time, and that they will be called in order, though assign() may not be called if another resource was not available. If assign() is called, you can be guarenteed that all processes, including the one that called assign() will have their record() called with the proper argument <b>BEFORE</b> they try to manage the queue (which is the only place resources are checked or assigned).</p> <h3>RELEASE A RESOURCE</h3>
<p>Whenever a process that is using a resource exits, the runner that waits on that process will <i>eventually</i> send an IPC message announcing that the job_id has completed. Every time a job_id completes the release($job_id) method will be called on your resource class in all runner processes. This allows the state to be updated to reflect the freed resource.</p>
<p>You can be guarenteed that any process that locks the queue to run a new test will eventually see the message. The message may come in during a loop that is checking for resources, in which case the state will not reflect the resource being available, however in such cases the loop will end and be called again later with the message having been receieved. There will be no deadlock due to a queue manager waiting for the message.</p>
<p>There are no guarentees about what order resources will be released in.</p> <h2>METHODS</h2>
<dl> 
<dt>$class-&gt;setup($settings)</dt> 
<dd>This will be called once before the runner forks or initialized per-process instances. If you have any &quot;setup once&quot; tasks to initialize resources before tests run this is a good place to do it. <p>This runs immedietly after plugin <b>setup()</b> methods are called.</p> <p><b>NOTE:</b> Do not rely on recording any global state here, the runner and per-process instances may not be forked from the process that calls <b>setup()</b>.</p> </dd> 
<dt>$res = $class-&gt;new(settings =&gt; $settings);</dt> 
<dd>A default new method, returns a blessed hashref with the settings key set to the Test2::Harness::Settings instance.</dd> 
<dt>$val = $res-&gt;available(\%task)</dt> 
<dd><b>DO NOT MODIFY ANY INTERNAL STATE IN THIS METHOD</b> <p><b>DO NOT MODIFY THE TASK HASHREF</b></p> <p>Returns a positive true value if the resource is available.</p> <p>Returns false if the resource is not available, but will be in the future (IE in use by another test, but will be free when that test is done).</p> <p>Returns a negative value if the resource is not available and never will be. This will cause any tests dependent on the resource to be skipped. If the &quot;--fail-on-resource-skip&quot; flag is set, these tests will be marked as failures instead of skips.</p> <p>The only key in &quot;\%task&quot; hashref that most resources will care about is the 'file' key, which contains the test file to be run.</p> </dd> 
<dt>$res-&gt;assign(\%task, \%state)</dt> 
<dd><b>DO NOT MODIFY THE TASK HASHREF</b> <p><b>DO NOT MODIFY ANY INTERNAL STATE IN THIS METHOD</b></p> <p>If the task does not need any resources you may simply return.</p> <p>If resources are needed you should deduce what resources to assign.</p> <p>You should put any data needed to update the internal state of your resource instance in the &quot;$state-&gt;{record}&quot; hash key. It <b>WILL</b> be serialized to JSON before being used as an argument to record().</p>  <pre>    $state-&gt;{record} = $id;
    </pre> <p>If you do not set the 'record' key, or set it to undef, then the record() method will not be called.</p> <p>If your tests need to know what resources to use, you may set environment variables and/or command line arguments to pass into the test (@ARGV).</p>  <pre>    $state-&gt;{env_vars}-&gt;{FOO_ID} = $id;
    push @{$state-&gt;{args}} =&gt; $id;
    </pre> <p>The &quot;\%state&quot; hashref is used only by your instance, you are free to fully replace the 'env_vars' and 'args' keys. They will eventually be merged into a master state along with those of other resources, but this ref is exclusive to you in this method.</p> </dd> 
<dt>$inst-&gt;record($job_id, $record_arg_from_assign)</dt> 
<dd><b>NOTE: THIS MAY BE CALLED IN MUTLIPLE PROCESSES CONCURRENTLY</b>. <p>This will be called in all processes so that your instance can update any internal state.</p> <p>The $job_id variable contains the id for the job to which the resource was assigned. You should use this to record any internal state. The $job_id will be passed to release() when the job completes and no longer needs the resource.</p> <p>This is intended only for modifying internal state, you should not do anything in this sub that will explode if it is also done in another process at the same time with the same arguments. For example creating a database should not be done here, multiple processes will fight to do the create. The creation, if necessary should be done in assign() which will be called in only one process.</p> </dd> 
<dt>$inst-&gt;release($job_id)</dt> 
<dd><b>NOTE: THIS MAY BE CALLED IN MUTLIPLE PROCESSES CONCURRENTLY</b>. <p>This will be called for every test job that completes, even if it did not use this resource. If the job_id did not use the resource you may simply return, otherwise update the internal state to reflect that the resource is no longer in use.</p> <p>This is intended only for modifying internal state, you should not do anything in this sub that will explode if it is also done in another process at the same time with the same arguments. For example deleting a database should not be done here, multiple processes will fight to do the delete. assign() is the only method that will be run in a single process, so if a database needs to be cleaned before it can be used you should clean it there. Any final cleanup should be done in cleanup() which will only be called by one process at the very end.</p> </dd> 
<dt>$inst-&gt;<b>cleanup()</b></dt> 
<dd>This will be called once by the parent runner process just before it exits. This is your chance to do any final cleanup tasks such as deleting databases that are no longer going to be used by tests as no more will be run.</dd> 
<dt>$inst-&gt;<b>tick()</b></dt> 
<dd>This is called by only 1 process at a time and gives you a way to do extra stuff at a regular interval without other processes trying to do the same work at the same time. <p>For example, if a database is left in a dirty state after it is released, you can fire off a cleanup action here knowing no other process will run it at the same time. You can also be sure no record messages will be sent while this sub is running as the process it runs in has a lock.</p> </dd> 
<dt>$inst-&gt;<b>refresh()</b></dt> 
<dd>Called once before each resource-request loop. This is your chance to do things between each set of requests for resources.</dd> 
<dt>$bool = $inst-&gt;<b>job_limiter()</b></dt> 
<dd>True if your resource is intended as a job limiter (IE alternative to specifying -jN at the command line).</dd> 
<dt>$int = $inst-&gt;<b>job_limiter_max()</b></dt> 
<dd>Max number of jobs this will allow at the moment, if this resource is a job limiter.</dd> 
<dt>$bool = $inst-&gt;<b>job_limiter_at_max()</b></dt> 
<dd>True if the limiter has reached its maximum number of running jobs. This is used to avoid a resource-allocation loop as an optimization.</dd> 
<dt>$number = $inst-&gt;<b>sort_weight()</b></dt> 
<dd>Used to sort resources if you want them to be checked in a specific order. For most resources this defaults to 50. For job_limiter resources this defaults to 100. Lower numbers are sorted to the front of the list, IE they are aquired first, before other resources. <p>Job slots are sorted later (100) so that we do not try to grab a job slot if other resources are not available.</p> <p>Most of the time order will not matter, however with Shared job slots we have a race with other test runs to get slots, and checking availability is enough to consume a slot, even if other resources are not available.</p> </dd> 
<dt>$string = $inst-&gt;<b>status_lines()</b></dt> 
<dd>Get a (multi-line) string with status info for this resource. This is used to populate the output for the &quot;yath resources&quot; command. <p>The default implementation will build a string from the data provided by the status_data() method.</p> </dd> 
<dt>$arrayref = $inst-&gt;<b>status_data()</b></dt> 
<dd>The default implementation returns an empty list. <p>This should return status data that looks like this:</p>  <pre>    return [
        {
            title  =&gt; &quot;Resource Group Title&quot;,
            tables =&gt; [
                {
                    header =&gt; \@columns,
                    rows   =&gt; [
                        \@row1,
                        \@row2,
                    ],
                    # Optional fields
                    ##################
                    # formatting for fields in rows
                    format =&gt; [undef, undef, 'duration', ...],
                    # Title for the table
                    title =&gt; &quot;Table Title&quot;,
                    # Options to pass to Term::Table if/when it the data is used in Term::Table
                    term_table_opts =&gt; {...},
                },
                # Any number of tables is ok
                {...},
            ],
        },
        # Any number of groups is ok
        {...},
    ];
    </pre> <p>Currently the only supported formats are 'default' (undef), and 'duration'. Duration takes a stamp and tells you how much time has passed since the stamp.</p> </dd>
</dl> <h2>SOURCE</h2>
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
