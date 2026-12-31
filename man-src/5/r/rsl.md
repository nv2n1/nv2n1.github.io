---
title: "rsl(5)"
name: "rsl"
section: "5"
letter: "r"
url: "/docs/linux/man/5-rsl/"
description: "rsl – GRAM5 RSL Attributes"
---

<p>rsl – GRAM5 RSL Attributes</p> <h2>DESCRIPTION</h2>
<p><b>arguments</b></p>
<p>The command line arguments for the executable. Use quotes, if a space is required in a single argument.</p>
<p><b>count</b></p>
<p>The number of executions of the executable. [Default: &lt;literal&gt;1&lt;/literal&gt;]</p>
<p><b>directory</b></p>
<p>Specifies the path of the directory the jobmanager will use as the default directory for the requested job. [Default: &lt;literal&gt;$(HOME)&lt;/literal&gt;]</p>
<p><b>dry_run</b></p>
<p>If dryrun = yes then the jobmanager will not submit the job for execution and will return success. [Default: &lt;literal&gt;no&lt;/literal&gt;]</p>
<p><b>environment</b></p>
<p>The environment variables that will be defined for the executable in addition to default set that is given to the job by the jobmanager.</p>
<p><b>executable</b></p>
<p>The name of the executable file to run on the remote machine. If the value is a GASS URL, the file is transferred to the remote gass cache before executing the job and removed after the job has terminated.</p>
<p><b>expiration</b></p>
<p>Time (in seconds) after a a job fails to receive a two-phase commit end signal before it is cleaned up. [Default: &lt;literal&gt;14400&lt;/literal&gt;]</p>
<p><b>file_clean_up</b></p>
<p>Specifies a list of files which will be removed after the job is completed.</p>
<p><b>file_stage_in</b></p>
<p>Specifies a list of (&quot;remote URL&quot; &quot;local file&quot;) pairs which indicate files to be staged to the nodes which will run the job.</p>
<p><b>file_stage_in_shared</b></p>
<p>Specifies a list of (&quot;remote URL&quot; &quot;local file&quot;) pairs which indicate files to be staged into the cache. A symlink from the cache to the &quot;local file&quot; path will be made.</p>
<p><b>file_stage_out</b></p>
<p>Specifies a list of (&quot;local file&quot; &quot;remote URL&quot;) pairs which indicate files to be staged from the job to a GASS-compatible file server.</p>
<p><b>gass_cache</b></p>
<p>Specifies location to override the GASS cache location.</p>
<p><b>gram_my_job</b></p>
<p>Obsolete and ignored. [Default: &lt;literal&gt;collective&lt;/literal&gt;]</p>
<p><b>host_count</b></p>
<p>Only applies to clusters of SMP computers, such as newer IBM SP systems. Defines the number of nodes (&quot;pizza boxes&quot;) to distribute the &quot;count&quot; processes across.</p>
<p><b>job_type</b></p>
<p>This specifies how the jobmanager should start the job. Possible values are single (even if the count &gt; 1, only start 1 process or thread), multiple (start count processes or threads), mpi (use the appropriate method (e.g. mpirun) to start a program compiled with a vendor-provided MPI library. Program is started with count nodes), and condor (starts condor jobs in the &quot;condor&quot; universe.) [Default: &lt;literal&gt;multiple&lt;/literal&gt;]</p>
<p><b>library_path</b></p>
<p>Specifies a list of paths to be appended to the system-specific library path environment variables. [Default: &lt;literal&gt;$(GLOBUS_LOCATION)/lib&lt;/literal&gt;]</p>
<p><b>loglevel</b></p>
<p>Override the default log level for this job. The value of this attribute consists of a combination of the strings FATAL, ERROR, WARN, INFO, DEBUG, TRACE joined by the | character</p>
<p><b>logpattern</b></p>
<p>Override the default log path pattern for this job. The value of this attribute is a string (potentially containing RSL substitutions) that is evaluated to the path to write the log to. If the resulting string contains the string $(DATE) (or any other RSL substitution), it will be reevaluated at log time.</p>
<p><b>max_cpu_time</b></p>
<p>Explicitly set the maximum cputime for a single execution of the executable. The units is in minutes. The value will go through an atoi() conversion in order to get an integer. If the GRAM scheduler cannot set cputime, then an error will be returned.</p>
<p><b>max_memory</b></p>
<p>Explicitly set the maximum amount of memory for a single execution of the executable. The units is in Megabytes. The value will go through an atoi() conversion in order to get an integer. If the GRAM scheduler cannot set maxMemory, then an error will be returned.</p>
<p><b>max_time</b></p>
<p>The maximum walltime or cputime for a single execution of the executable. Walltime or cputime is selected by the GRAM scheduler being interfaced. The units is in minutes. The value will go through an atoi() conversion in order to get an integer.</p>
<p><b>max_wall_time</b></p>
<p>Explicitly set the maximum walltime for a single execution of the executable. The units is in minutes. The value will go through an atoi() conversion in order to get an integer. If the GRAM scheduler cannot set walltime, then an error will be returned.</p>
<p><b>min_memory</b></p>
<p>Explicitly set the minimum amount of memory for a single execution of the executable. The units is in Megabytes. The value will go through an atoi() conversion in order to get an integer. If the GRAM scheduler cannot set minMemory, then an error will be returned.</p>
<p><b>project</b></p>
<p>Target the job to be allocated to a project account as defined by the scheduler at the defined (remote) resource.</p>
<p><b>proxy_timeout</b></p>
<p>Obsolete and ignored. Now a job-manager-wide setting.</p>
<p><b>queue</b></p>
<p>Target the job to a queue (class) name as defined by the scheduler at the defined (remote) resource.</p>
<p><b>remote_io_url</b></p>
<p>Writes the given value (a URL base string) to a file, and adds the path to that file to the environment through the GLOBUS_REMOTE_IO_URL environment variable. If this is specified as part of a job restart RSL, the job manager will update the file’s contents. This is intended for jobs that want to access files via GASS, but the URL of the GASS server has changed due to a GASS server restart.</p>
<p><b>restart</b></p>
<p>Start a new job manager, but instead of submitting a new job, start managing an existing job. The job manager will search for the job state file created by the original job manager. If it finds the file and successfully reads it, it will become the new manager of the job, sending callbacks on status and streaming stdout/err if appropriate. It will fail if it detects that the old jobmanager is still alive (via a timestamp in the state file). If stdout or stderr was being streamed over the network, new stdout and stderr attributes can be specified in the restart RSL and the jobmanager will stream to the new locations (useful when output is going to a GASS server started by the client that’s listening on a dynamic port, and the client was restarted). The new job manager will return a new contact string that should be used to communicate with it. If a jobmanager is restarted multiple times, any of the previous contact strings can be given for the restart attribute.</p>
<p><b>rsl_substitution</b></p>
<p>Specifies a list of values which can be substituted into other rsl attributes' values through the $(SUBSTITUTION) mechanism.</p>
<p><b>save_state</b></p>
<p>Causes the jobmanager to save it’s job state information to a persistent file on disk. If the job manager exits or is suspended, the client can later start up a new job manager which can continue monitoring the job.</p>
<p><b>savejobdescription</b></p>
<p>Save a copy of the job description to $HOME [Default: &lt;literal&gt;no&lt;/literal&gt;]</p>
<p><b>scratch_dir</b></p>
<p>Specifies the location to create a scratch subdirectory in. A SCRATCH_DIRECTORY RSL substitution will be filled with the name of the directory which is created.</p>
<p><b>stderr</b></p>
<p>The name of the remote file to store the standard error from the job. If the value is a GASS URL, the standard error from the job is transferred dynamically during the execution of the job. There are two accepted forms of this value. It can consist of a single destination: stderr = URL, or a sequence of destinations: stderr = (DESTINATION) (DESTINATION). In the latter case, the DESTINATION may itself be a URL or a sequence of an x-gass-cache URL followed by a cache tag. [Default: &lt;literal&gt;/dev/null&lt;/literal&gt;]</p>
<p><b>stderr_position</b></p>
<p>Specifies where in the file remote standard error streaming should be restarted from. Must be 0.</p>
<p><b>stdin</b></p>
<p>The name of the file to be used as standard input for the executable on the remote machine. If the value is a GASS URL, the file is transferred to the remote gass cache before executing the job and removed after the job has terminated. [Default: &lt;literal&gt;/dev/null&lt;/literal&gt;]</p>
<p><b>stdout</b></p>
<p>The name of the remote file to store the standard output from the job. If the value is a GASS URL, the standard output from the job is transferred dynamically during the execution of the job. There are two accepted forms of this value. It can consist of a single destination: stdout = URL, or a sequence of destinations: stdout = (DESTINATION) (DESTINATION). In the latter case, the DESTINATION may itself be a URL or a sequence of an x-gass-cache URL followed by a cache tag. [Default: &lt;literal&gt;/dev/null&lt;/literal&gt;]</p>
<p><b>stdout_position</b></p>
<p>Specifies where in the file remote output streaming should be restarted from. Must be 0.</p>
<p><b>two_phase</b></p>
<p>Use a two-phase commit for job submission and completion. The job manager will respond to the initial job request with a WAITING_FOR_COMMIT error. It will then wait for a signal from the client before doing the actual job submission. The integer supplied is the number of seconds the job manager should wait before timing out. If the job manager times out before receiving the commit signal, or if a client issues a cancel signal, the job manager will clean up the job’s files and exit, sending a callback with the job status as GLOBUS_GRAM_PROTOCOL_JOB_STATE_FAILED. After the job manager sends a DONE or FAILED callback, it will wait for a commit signal from the client. If it receives one, it cleans up and exits as usual. If it times out and save_state was enabled, it will leave all of the job’s files in place and exit (assuming the client is down and will attempt a job restart later). The timeoutvalue can be extended via a signal. When one of the following errors occurs, the job manager does not delete the job state file when it exits: GLOBUS_GRAM_PROTOCOL_ERROR_COMMIT_TIMED_OUT, GLOBUS_GRAM_PROTOCOL_ERROR_TTL_EXPIRED, GLOBUS_GRAM_PROTOCOL_ERROR_JM_STOPPED, GLOBUS_GRAM_PROTOCOL_ERROR_USER_PROXY_EXPIRED. In these cases, it can not be restarted, so the job manager will not wait for the commit signal after sending the FAILED callback</p>
<p><b>username</b></p>
<p>Verify that the job is running as this user.</p> <h2>AUTHOR</h2>
<p>Copyright © 1999-2016 University of Chicago</p>
