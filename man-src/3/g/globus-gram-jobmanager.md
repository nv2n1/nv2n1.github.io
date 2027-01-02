---
title: "Globus::GRAM::JobManager(3)"
name: "globus-gram-jobmanager"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus-gram-jobmanager/"
description: "Globus::GRAM::JobManager – Base class for all Job Manager scripts"
---

<p>Globus::GRAM::JobManager – Base class for all Job Manager scripts</p> <h2>SYNOPSIS</h2>
<pre><code> $manager = new Globus::GRAM::JobManager($job_description);
 $manager-&gt;log("Starting new operation");
 $manager-&gt;nfssync($fileobj,$createflag);
 $manager-&gt;respond($hashref);
 $hashref = $manager-&gt;submit();
 $hashref = $manager-&gt;poll();
 $hashref = $manager-&gt;cancel();
 $hashref = $manager-&gt;signal();
 $hashref = $manager-&gt;make_scratchdir();
 $hashref = $manager-&gt;remove_scratchdir();
 $hashref = $manager-&gt;rewrite_urls();
 $hashref = $manager-&gt;stage_in();
 $hashref = $manager-&gt;stage_out();
 $hashref = $manager-&gt;cache_cleanup();
 $hashref = $manager-&gt;remote_io_file_create();
 $hashref = $manager-&gt;proxy_relocate();
 $hashref = $manager-&gt;proxy_update();
 $scalar  = $manager-&gt;pipe_out_cmd(@arglist);
 ($stderr, $rc) = $manager-&gt;pipe_err_cmd(@arglist);
 $status  = $manager-&gt;fork_and_exec_cmd(@arglist);
 $manager-&gt;append_path($hash, $variable, $path);
 $scalar = $manager-&gt;setup_softenv();</code></pre><h2>DESCRIPTION</h2>
<p>The Globus::GRAM::JobManager module implements the base behavior for a Job Manager script interface. Scheduler-specific job manager scripts must inherit from this module in order to be used by the job manager.</p> <h3>Methods</h3>
<dl> 
<dt>$manager = Globus::GRAM::JobManager-&gt;new($JobDescription)</dt> 
<dd>Each Globus::GRAM::JobManager object is created by calling the constructor with a single argument, a Globus::GRAM::JobDescription object containing the information about the job request which the script will be modifying. Modules which subclass Globus::GRAM::JobManager MUST call the super-class's constructor, as in this code fragment:  <pre>     my $proto = shift;
     my $class = ref($proto) || $proto;
     my $self = $class-&gt;SUPER::new(@_);
     bless $self, $class;
    </pre> </dd> 
<dt>$manager-&gt;log($string)</dt> 
<dd>Log a message to the job manager log file. The message is preceded by a timestamp.</dd> 
<dt>$manager-&gt;nfssync($object,$create)</dt> 
<dd>Send an NFS update by touching the file (or directory) in question. If the $create is true, a file will be created. If it is false, the $object will not be created.</dd> 
<dt>$manager-&gt;respond($message)</dt> 
<dd>Send a response to the job manager program. The response may either be a hash reference consisting of a hash of (variable, value) pairs, which will be returned to the job manager, or an already formatted string. This only needs to be directly called by a job manager implementation when the script wants to send a partial response while processing one of the scheduler interface methods (for example, to indicate that a file has been staged). <p>The valid keys for a response are defined in the RESPONSES section.</p> </dd> 
<dt>$manager-&gt;<i>submit()</i></dt> 
<dd>Submit a job request to the scheduler. The default implementation returns with the Globus::GRAM::Error::UNIMPLEMENTED error. Scheduler specific subclasses should reimplement this method to submit the job to the scheduler. <p>A scheduler which implements this method should return a hash reference containing a scheduler-specific job identifier as the value of the hash's JOB_ID key, and optionally, the a GRAM job state as the value of the hash's JOB_STATE key if the job submission was successful; otherwise a Globus::GRAM::Error value should be returned. The job state values are defined in the Globus::GRAM::JobState module. The job parameters (as found in the job rsl) are defined in Globus::GRAM::Jobdescription object in $self-&gt;{JobDescription}.</p> <p>For example:</p>  <pre>    return {JOB_STATE =&gt; Globus::GRAM::JobState::PENDING,
            JOB_ID =&gt; $job_id};
    </pre> </dd> 
<dt>$manager-&gt;<i>poll()</i></dt> 
<dd>Poll a job's status. The default implementation returns with the Globus::GRAM::Error::UNIMPLEMENTED error. Scheduler specific subclasses should reimplement this method to poll the scheduler. <p>A scheduler which implements this method should return a hash reference containing the JOB_STATE value. The job's ID can be accessed by calling the $self-&gt;{JobDescription}-&gt;<i>jobid()</i> method.</p> </dd> 
<dt>$manager-&gt;<i>cancel()</i></dt> 
<dd>Cancel a job. The default implementation returns with the Globus::GRAM::Error::UNIMPLEMENTED error. Scheduler specific subclasses should reimplement this method to remove the job from the scheduler. <p>A scheduler which implements this method should return a hash reference containing the JOB_STATE value. The job's ID can be accessed by calling the $self-&gt;{JobDescription}-&gt;<i>jobid()</i> method.</p> </dd> 
<dt>$manager-&gt;<i>signal()</i></dt> 
<dd>Signal a job. The default implementation returns with the Globus::GRAM::Error::UNIMPLEMENTED error. Scheduler specific subclasses should reimplement this method to remove the job from the scheduler. The JobManager module can determine the job's ID, the signal number, and the (optional) signal arguments from the Job Description by calling it's <i>job_id()</i>, <i>signal()</i>, and and <i>signal_arg()</i> methods, respectively. <p>Depending on the signal, it may be appropriate for the JobManager object to return a hash reference containing a JOB_STATE update.</p> </dd> 
<dt>$manager-&gt;<i>make_scratchdir()</i></dt> 
<dd>Create a scratch directory for a job. The scratch directory location is based on the JobDescription's <i>scratch_dir_base()</i> and <i>scratch_dir()</i> methods. <p>If the <i>scratch_dir()</i> value is a relative path, then a directory will be created as a subdirectory of <i>scratch_dir_base()</i>/<i>scratch_dir()</i>, otherwise, it will be created as a subdirectory of <i>scratch_dir()</i>. This method will return a hash reference containing mapping SCRATCH_DIR to the absolute path of newly created scratch directory if successful.</p> </dd> 
<dt>$manager-&gt;<i>make_scratchdir()</i></dt> 
<dd>Delete a job's scratch directory. All files and subdirectories of the JobDescription's <i>scratch_directory()</i> will be deleted.</dd> 
<dt>$manager-&gt;<i>make_scratchdir()</i></dt> 
<dd>Delete some job-related files. All files listed in the JobDescription's <i>file_cleanup()</i> array will be deleted.</dd> 
<dt>$manager-&gt;<i>rewrite_urls()</i></dt> 
<dd>Looks up URLs listed in the JobDescription's <i>stdin()</i> and <i>executable()</i>, and replaces them with paths to locally cached copies.</dd> 
<dt>$manager-&gt;<i>stage_in()</i></dt> 
<dd>Stage input files need for the job from remote storage. The files to be staged are defined by the array of [URL, path] pairs in the job description's <i>file_stage_in()</i> and <i>file_stage_in_shared()</i> methods. The Globus::GRAM::JobManager module provides an implementation of this functionality using the globus-url-copy and globus-gass-cache programs. Files which are staged in are not automatically removed when the job terminates. <p>This function returns intermediate responses using the <i>Globus::GRAM::JobManager::response()</i> method to let the job manager know when each individual file has been staged.</p> </dd> 
<dt>$manager-&gt;<i>stage_out()</i></dt> 
<dd>Stage output files generated by this job to remote storage. The files to be staged are defined by the array of [URL, destination] pairs in the job description's <i>file_stage_out()</i> method. The Globus::GRAM::JobManager module provides an implementation of this functionality using the globus-url-copy program. Files which are staged out are not removed by this method.</dd> 
<dt>$manager-&gt;<i>cache_cleanup()</i></dt> 
<dd>Clean up cache references in the GASS which match this job's cache tag .</dd> 
<dt>$manager-&gt;<i>remote_io_file_create()</i></dt> 
<dd>Create the remote I/O file in the job dir which will contain the remote_io_url RSL attribute's value.</dd> 
<dt>$manager-&gt;<i>proxy_relocate()</i></dt> 
<dd>Relocate the delegated proxy for job execution. Job Managers need to override the default if they intend to relocate the proxy into some common file system other than the cache. The job manager program does not depend on the new location of the proxy. Job Manager modules must not remove the default proxy.</dd> 
<dt>$hashref = $manager-&gt;<i>proxy_update()</i>;</dt> 
 
<dt>$manager-&gt;append_path($ref, $var, $path)</dt> 
<dd>Append $path to the value of $ref-&gt;{$var}, dealing with the case where $ref-&gt;{$var} is not yet defined.</dd> 
<dt>$manager-&gt;pipe_out_cmd(@arg)</dt> 
<dd>Create a new process to run the first argument application with the remaining arguments (which may be empty). No shell metacharacter will be evaluated, avoiding a shell invocation. Stderr is redirected to /dev/null and stdout is being captured by the parent process, which is also the result returned. In list mode, all lines are returned, in scalar mode, only the first line is being returned. The line termination character is already cut off. Use this function as more efficient backticks, if you do not need shell metacharacter evaluation. <p>Caution: This function deviates in two manners from regular backticks. Firstly, it chomps the line terminator from the output. Secondly, it returns only the first line in scalar context instead of a multiline concatinated string. As with regular backticks, the result may be undefined in scalar context, if no result exists.</p> <p>A child error code with an exit code of 127 indicates that the application could not be run. The scalar result returned by this function is usually undef'ed in this case.</p> </dd> 
<dt>($stder, $rc) = $manager-&gt;pipe_err_cmd(@arg)</dt> 
<dd>Create a new process to run the first argument application with the remaining arguments (which may be empty). No shell metacharacter will be evaluated, avoiding a shell invocation. <p>This method returns a list of two items, the standard error of the program, and the exit code of the program. If the error code is 127, then the application could not be run. Standard output is discarded.</p> </dd> 
<dt>$manager-&gt;fork_and_exec_cmd(@arg)</dt> 
<dd>Fork off a child to run the first argument in the list. Remaining arguments will be passed, but shell interpolation is avoided. Signals SIGINT and SIGQUIT are ignored in the child process. Stdout is appended to /dev/null, and stderr is dup2 from stdout. The parent waits for the child to finish, and returns the value for the CHILD_ERROR variable as result. Use this function as more efficient <i>system()</i> call, if you can do not need shell metacharacter evaluation. <p>Note that the inability to execute the program will result in a status code of 127.</p> </dd> 
<dt>$manager-&gt;<i>job_dir()</i></dt> 
<dd>Return the temporary directory to store job-related files, which have no need for file caching.</dd> 
<dt>$manager-&gt;<i>setup_softenv()</i></dt> 
<dd>Either add a line to the specified command script file handle to load the user's default SoftEnv configuration, or create a custom SoftEnv script and add commands to the specified command script file handle to load it.</dd>
</dl> <h2>RESPONSES</h2>
<p>When returning from a job interface method, or when sending an intermediate response via the <i>response</i>() method, the following hash keys are valid:</p>
<ul> <li>JOB_STATE <p>An integer job state value. These are enumerated in the Globus::GRAM::JobState module.</p> </li> <li>ERROR <p>An integer error code. These are enumerated in the Globus::GRAM::Error module.</p> </li> <li>JOB_ID <p>A string containing a job identifier, which can be used to poll, cancel, or signal a job in progress. This response should only be returned by the <i>submit</i> method.</p> </li> <li>SCRATCH_DIR <p>A string containing the path to a newly-created scratch directory. This response should only be returned by the <i>make_scratchdir</i> method.</p> </li> <li>STAGED_IN <p>A string containing the (URL, path) pair for a file which has now been staged in. This response should only be returned by the <i>stage_in</i> method.</p> </li> <li>STAGED_IN_SHARED <p>A string containing the (URL, path) pair for a file which has now been staged in and symlinked from the cache. This response should only be returned by the <i>stage_in_shared</i> method.</p> </li> <li>STAGED_OUT <p>A string containing the (path, URL) pair for a file which has now been staged out by the script. This response should only be returned by the <i>stage_out</i> method.</p> </li>
</ul>
