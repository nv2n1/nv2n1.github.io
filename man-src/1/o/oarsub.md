---
title: "oarsub(1)"
name: "oarsub"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oarsub/"
description: "oarsub – OAR job submission command."
---

<p>oarsub – OAR job submission command.</p> <h2>SYNOPSIS</h2>
<p>oarsub [OPTIONS] &lt;command&gt;</p><p>oarsub [OPTIONS] -I</p><p>oarsub [OPTIONS] -r "&lt;START DATE|now&gt;[, &lt;END DATE&gt;]" [&lt;command&gt;]</p><p>oarsub [OPTIONS] -C [&lt;JOB ID&gt;]</p><h2>DESCRIPTION</h2>
<p>One uses <b>oarsub</b> to submit a job to the <b>OAR resources and jobs management system</b>. A job is defined by a command to run and optionally the description of a set of wanted resources to execute a task. The <i>command</i> can be any executable program or script file, or a script command line.</p>
<p>The OAR scheduler is in charge of providing a set of resources which matches the <b>oarsub</b> resource request (see the <i>-l</i> option). Once scheduled and launched, the job executes the command on the first node (machine) of the assigned resources, with some environment variables set (e.g. the assigned resources list, the job duration a.k.a walltime, ...). If many nodes (machines) are assigned to the job, it is let to the user's command to dispatch an execution on all nodes.</p>
<p>OAR defines two kinds of jobs: <i>batch jobs</i> and <i>advance reservation jobs</i>.</p> <h3>BATCH JOBS</h3>
<p>A batch job lets the OAR scheduler decide when to execute the job, depending on when the requested resources are available. If not using the <i>-I</i> option, <b>oarsub</b> returns immediately: the job is queued (use the <b>oarstat</b> command to list the queued jobs). When using the <b>-I</b> option, <b>oarsub</b> waits until the job can start then opens a interactive shell on the first of the assigned nodes.</p> <h3>ADVANCE RESERVATION JOBS</h3>
<p>Calling <b>oarsub</b> with the <i>-r</i> option creates an advance reservation job instead of a batch job. An advance reservation job lets the user decide when the job should start (and optionally end). <b>oarsub</b> waits for a validation of the resources availability. Whether a set of resources matching the resource request of the job is available, an <i>OK</i> or <i>KO</i> message is returned. <i>OK</i> means that the job will run at the requested date. <i>KO</i> means that the job is refused.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-I, --interactive</b></dt> 
<dd>Request an interactive job.</dd> 
<dt><b>-C, --connect</b> [&lt;JOB ID&gt;]</dt> 
<dd>Connect to a running job. Job id may be omitted if only one job is running.</dd> 
<dt><b>-l, --resource</b> &lt;DESCRIPTION&gt;[,&lt;WALLTIME&gt;]</dt> 
<dd>Set the <i>description</i> of the requested resources for the job and a <i>walltime</i> which specifies an estimation of the maximum duration of the job (the job process can terminate earlier). The walltime format is <i>hours</i>:<i>minutes</i>:<i>seconds</i> (seconds and minutes can be omitted).  <pre>  oarsub -l /host=4/cpu=1,walltime=2:00:00
    </pre> <p>Multiple <i>-l</i> options can be given to define a moldable job: a job accepting different combination of resource definitions. Example:</p>  <pre>  oarsub -l cpu=2,walltime=20:00:00 -l cpu=4,walltime=10:00:00 -l cpu=8,walltime=5:00:00 ./script.sh
    </pre> <p>OAR will allocate resources to the job accordingly to one of the 3 given definitions depending of the load of the cluster, and preferring earliest possible start.</p> <p>One can also request different groups of resources, for example:</p>  <pre>  oarsub -l &quot;{mem &gt; 64}/host=1+{mem &lt; 48}/host=3&quot;,walltime=1:00:00 -I
    </pre> <p>The job requests to run on 1 host with the property &quot;mem&quot; &gt; 64 and 3 hosts with property &quot;mem&quot; &lt; 48. The syntax between braces, {...}, is the same as the one used for <i>-p</i> option.</p> </dd> 
<dt><b>--array</b> &lt;NUMBER&gt;</dt> 
<dd>Submit an array job containing &quot;NUMBER&quot; subjobs. All the subjobs share the same array_id but each subjob is independent and has its own job_id. All the subjobs have the same characteristics (script, requirements) and can be identified by an environment variable $OAR_ARRAY_INDEX. <p>Array jobs can neither be Interactive (-I) nor a reservation (-r).</p> </dd> 
<dt><b>--array-param-file</b> &lt;FILE&gt;</dt> 
<dd>Submit a parametric array job. Each non-empty line of &quot;FILE&quot; defines the parameters for a subjob. All the subjobs have the same characteristics (script, requirements) and can be identified by an environment variable $OAR_ARRAY_INDEX. '#' is the comment sign. <p>Parameters are given as arguments to the command.</p> <p>Parametric array jobs can neither be Interactive (-I) nor a reservation (-r).</p> </dd> 
<dt><b>-S, --scanscript</b></dt> 
<dd>Request <i>oarsub</i> to scan the script file given as the job command, for extra options to apply to the job (lines starting with #OAR)</dd> 
<dt><b>-q, --queue</b> &lt;QUEUE&gt;</dt> 
<dd>Set the queue to submit the job to.</dd> 
<dt><b>-p, --property</b> &quot;&lt;SQL WHERE CLAUSE&gt;&quot;</dt> 
<dd>Add constraints to the wanted resource for the job, using the resources properties. Constraints use the SQL WHERE CLAUSE syntax.</dd> 
<dt><b>-r, --reservation</b> &quot;&lt;START DATE|now&gt;[, &lt;END DATE&gt;]&quot;</dt> 
<dd>Request that the job starts (and optionally ends) at a specified time. Using this option, the job is called an <i>advance reservation</i>. <p>Start and end dates use the <i>YYYY-MM-DD hh:mm:ss</i> format. If <i>YYYY-MM-DD</i> is omitted, it defaults to the current day. In <i>hh:mm:ss</i>, <i>ss</i> and <i>mm</i> can be omitted. Quotes are only required when spaces are present. When an end date is provided the job <i>walltime</i> is inferred, unless provided in the <i>-l</i> resources request which prevails. The special keyword <b>now</b> can be used as the start date to request an advance reservation job that starts just now.</p> </dd> 
<dt><b>--checkpoint</b> &lt;DELAY&gt;</dt> 
<dd>Enable the checkpointing mechanism for the job. A signal will be sent DELAY seconds before the walltime to the first processus of the job (on the first node of the job resources).</dd> 
<dt><b>--signal</b> &lt;#SIG&gt;</dt> 
<dd>Specify the signal to used to trigger the checkpointing. Use signal numbers (see kill -l), default is <i>12</i> (SIGUSR2).</dd> 
<dt><b>-t, --type</b> &lt;TYPE&gt;</dt> 
<dd>Specify a specific type (<i>besteffort</i>, <i>timesharing</i>, <i>idempotent</i>, <i>cosystem</i>, <i>deploy</i>, <i>noop</i>, <i>container</i>, <i>inner</i>, <i>token:xxx=yy</i>,... ) <p>Notes: <br/> - a job with the <b>besteffort</b> type will be scheduled with the lowest priority and will be killed if a &quot;normal&quot; job needs its resources. <br/> - a job with the <b>idempotent</b> type will be automatically resubmitted if its exit code is 99 and its duration &gt; 60s. <br/> - a job with the <b>idempotent</b> and <b>besteffort</b> types but with no <b>checkpoint</b> delay will automatically be resubmitted whenever killed by OAR before its normal termination to execute a non-besteffort jobs. <br/> - a job with the <b>idempotent</b> and <b>besteffort</b> types with a <b>checkpoint</b> delay will be automatically resubmitted if its exit code is 99 and its duration &gt; 60s (that is, as if only <b>idempotent</b> was present). <br/> - a job with the <b>noop</b> type does nothing except reserving the resources. It is ended at the end of it walltime or when using the oardel command.</p> <p>The <i>-t</i> option can be used several times to provide different job types to the job.</p> </dd> 
<dt><b>-d, --directory</b> &lt;DIR&gt;</dt> 
<dd>Specify the directory where to launch the command (default is current directory)</dd> 
<dt><b>--project</b> &lt;TXT&gt;</dt> 
<dd>Specify a name of a project the job belongs to.</dd> 
<dt><b>-n, --name</b> &lt;TXT&gt;</dt> 
<dd>Specify an arbitrary name for the job.</dd> 
<dt><b>-a, --anterior</b> &lt;OAR JOB ID&gt;</dt> 
<dd>Previously submitted job that the new job execution must depend on. The new job will only start upon the end of the previous one.</dd> 
<dt><b>--notify</b> &lt;TXT&gt;</dt> 
<dd>Specify a notification method (email or command to execute). Ex: <br/> --notify &quot;mail:name@domain.com&quot; <br/> --notify &quot;exec:/path/to/script args&quot; <p>Arguments are job_id, job_name, TAG, comment</p> <p>TAG can be: <br/> - RUNNING: when the job is launched <br/> - END: when the job is finished normally <br/> - ERROR: when the job is finished abnormally <br/> - INFO: used when oardel is called on the job <br/> - SUSPENDED: when the job is suspended <br/> - RESUMING: when the job is resumed</p> <p>By default all TAGs are triggered. It is possible to specify which TAGs must be triggered. Ex: <br/> --notify &quot;[END,ERROR]mail:name@domain.com&quot; <br/> --notify &quot;[RUNNING]mail:name@domain.com&quot; <br/> --notify &quot;[RUNNING,END,ERROR]exec:/path/to/script args&quot;</p> </dd> 
<dt><b>--resubmit</b> &lt;OAR JOB ID&gt;</dt> 
<dd>Resubmit the given job as a new one.</dd> 
<dt><b>-k, --use-job-key</b></dt> 
<dd>Activate the job-key mechanism: a job-key will be generated for the job, which can be used my the <b>oarsh</b> command in place of the <b>OAR_JOB_ID</b>. That job-key also allows one to connect to a job from a machine which is outside the OAR cluster the job belong to (e.g. in a grid of OAR clusters), given the job-key is available on that machine. <p>The job-key mechanism may be activated by default in the configuration of your OAR cluster. In that case, the -k option is useless.</p> <p>Please note that this option is mostly useful when used together with the -e option or the -i option (see below).</p> </dd> 
<dt><b>-e, --export-job-key-to-file</b></dt> 
<dd>Export the job-key to a file (the %jobid% pattern is automatically replaced in the filename). <i>Warning</i>: the file will be overwritten, whenever it already exists.</dd> 
<dt><b>-i, --import-job-key-from-file</b></dt> 
<dd>Import the job-key to use (you may reuse an exported job-key from a previous job for instance) from a file, instead of generating a new one. One may also use the <b>OAR_JOB_KEY_FILE</b> environment variable to set the job-key file.</dd> 
<dt><b>--import-job-key-inline</b></dt> 
<dd>Import the job-key to use inline (as text in the command line), instead of generating a new one.</dd> 
<dt><b>-O</b> &lt;FILE&gt;</dt> 
<dd>Specify the file that will store the standard output stream of the job. The %jobid% and %jobname% patterns are automatically replaced.</dd> 
<dt><b>-E</b> &lt;FILE&gt;</dt> 
<dd>Specify the file that will store the standard error stream of the job. The %jobid% and %jobname% patterns are automatically replaced.</dd> 
<dt><b>--hold</b></dt> 
<dd>Set the job state into Hold instead of Waiting, so that it is not scheduled as long as not resumed (the <i>oarresume</i> command allows one to turn it back into the Waiting state).</dd> 
<dt><b>-D, --dumper</b></dt> 
<dd>Print the command results in Perl's Data::Dumper format.</dd> 
<dt><b>-X, --xml</b></dt> 
<dd>Print the command results in the XML format.</dd> 
<dt><b>-Y, --yaml</b></dt> 
<dd>Print the command results in the YAML format.</dd> 
<dt><b>-J, --json</b></dt> 
<dd>Print the command results in the JSON format.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Print this help message.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Print the version of OAR.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose mode, oarsub and admissions rules (if compatible) will print more information on terminal. Multiple -v can be used to increase the level of verbosity (max: 2).</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>OAR_FILE_NODES</b> or <b>OAR_NODE_FILE</b> or <b>OAR_NODEFILE</b></dt> 
<dd>Pathname to the file containing the list of the nodes that are assigned to the job.</dd> 
<dt><b>OAR_JOB_NAME</b></dt> 
<dd>Name of the job as given using the <b>-n</b> option.</dd> 
<dt><b>OAR_JOB_ID</b> or <b>OAR_JOBID</b></dt> 
<dd>Id of the job. Each job get a unique job identifier. This identifier can be use to retrieve information about the job using <b>oarstat</b>, or to connect to a running job using <b>oarsub -C</b> or <b>oarsh</b> for instance.</dd> 
<dt><b>OAR_ARRAY_ID</b> or <b>OAR_ARRAYID</b></dt> 
<dd>Array Id of the job. Every array job gets an unique array identifier that is shared by all the subjobs of the array job. This identifier can be used to identify the different subjobs pertaining to a same array job. Array Id can also be used to deal with all the subjobs of a given array at once (by means of the --array option in the case of oarstat, oarhold, oarresume and oardel). NB: regular jobs are array jobs with only one subjob.</dd> 
<dt><b>OAR_JOB_INDEX</b> or <b>OAR_JOBINDEX</b></dt> 
<dd>Array Index of the job: within an array job, each subjob gets a unique (for a given array) index, starting from 0, which can be used to identify the subjob.</dd> 
<dt><b>OAR_JOB_WALLTIME</b> and <b>OAR_JOB_WALLTIME_SECONDS</b></dt> 
<dd>Walltime of the job in the hh:mm:ss format and in seconds.</dd> 
<dt><b>OAR_RESOURCE_PROPERTIES_FILE</b></dt> 
<dd>Pathname to the file containing the list of all resources assigned for the job, and their value. See <i>oarprint</i> also.</dd> 
<dt><b>OAR_PROJECT_NAME</b></dt> 
<dd>Name of the project the job is part of, as given using the <b>--project</b> option.</dd> 
<dt><b>OAR_STDOUT</b> and <b>OAR_STDERR</b></dt> 
<dd>Pathname to the files storing the standard output and standard error of the job executable, if not running in interactive mode.</dd> 
<dt><b>OAR_WORKING_DIRECTORY</b> aka <b>OAR_WORKDIR</b> aka <b>OAR_O_WORKDIR</b></dt> 
<dd>Working directory for the job. The job executable will be executed in that directory, on the first node which is allocated to the job.</dd> 
<dt><b>OAR_JOB_KEY_FILE</b></dt> 
<dd>Key file to use for the submission (or <i>oarsh</i>) if using the job-key mechanism (-k or --use-job-key option). One may provide the job-key to import using the -i or --import-job-key-from-file option as well.</dd>
</dl> <h2>SCRIPT</h2>
<p>When submitting a job using a script file, that script file can contain some extra OAR options, with lines starting with <b>#OAR</b> and using the same option syntax as described above.</p> <h2>EXAMPLES</h2> <h3>Job submission with arguments</h3>
<pre> oarsub -l /nodes=4 -I
 oarsub -q default -l /nodes=10/cpu=3,walltime=50:30:00 -p &quot;switch = 'sw1'&quot; /home/username/path/to/my/prog
 oarsub -r &quot;2009-04-27 11:00:00&quot; -l /nodes=12/cpu=2
 oarsub -C 154
</pre> <h3>Array job submission with 10 identical subjobs</h3>
<pre> oarsub -l /nodes=4 /home/usename/path/to/my/prog --array 10
</pre> <h3>Parametric array job submission</h3>
<pre> oarsub /home/users/toto/prog --array-param-file /home/username/path/to/params.txt
</pre>
<p>With /home/username/path/to/param.txt containing for instance:</p>

<pre> # my param file
 # a subjob with a single parameter
 p100
 # a subjob without parameter
 &quot;&quot;
 # a subjob with two strings as parameters
 &quot;arg1a arg1b arg1c&quot; &quot;arg2a arg2b&quot;
</pre> <h3>Job submission with a job script</h3>
<pre> oarsub -S /home/username/path/to/my/script.sh
</pre>
<p>With /home/username/path/to/my/script.sh containing for instance:</p>

<pre> #!/bin/bash
 #OAR -l /nodes=4/cpu=1,walltime=3:15:00
 #OAR -p switch = 'sw3' or switch = 'sw5'
 #OAR -t besteffort
 #OAR -t type2
 #OAR -k
 #OAR -e /path/to/job/key
 #OAR --stdout stdoutfile.log
 /home/username/path/to/my/prog
</pre> <h2>SEE ALSO</h2>
<p><b>oarprint</b>(1), <b>oarsh</b>(1), <b>oardel</b>(1), <b>oarstat</b>(1), <b>oarnodes</b>(1), <b>oarhold</b>(1), <b>oarresume</b>(1)</p> <h2>COPYRIGHTS</h2>
<pre> Copyright 2003-2021 Laboratoire d'Informatique de Grenoble (http://www.liglab.fr). This software is licensed under the GNU General Public License Version 2 or above. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
</pre>
