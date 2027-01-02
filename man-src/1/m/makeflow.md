---
title: "makeflow(1)"
name: "makeflow"
section: "1"
letter: "m"
url: "/docs/linux/man/1-makeflow/"
description: "makeflow – workflow engine for executing distributed workflows"
---

<p><b>makeflow</b> - workflow engine for executing distributed workflows</p>
 <h2>SYNOPSIS</h2>
<pre><code>makeflow [options] &lt;dagfile&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>Makeflow</b> is a workflow engine for distributed computing. It accepts a specification of a large amount of work to be performed, and runs it on remote machines in parallel where possible. In addition, <b>Makeflow</b> is fault-tolerant, so you can use it to coordinate very large tasks that may run for days or weeks in the face of failures. <b>Makeflow</b> is designed to be similar to Make, so if you can write a Makefile, then you can write a <b>Makeflow</b>.</p>

<p>You can run a <b>Makeflow</b> on your local machine to test it out. If you have a multi-core machine, then you can run multiple tasks simultaneously. If you have a Condor pool or a Sun Grid Engine batch system, then you can send your jobs there to run. If you don't already have a batch system, <b>Makeflow</b> comes with a system called Work Queue that will let you distribute the load across any collection of machines, large or small. <b>Makeflow</b> also supports execution in a Docker container, regardless of the batch system used.</p>
 <h2>OPTIONS</h2>
<p>When makeflow is ran without arguments, it will attempt to execute the workflow specified by the <b>Makeflow</b> dagfile using the local execution engine.</p>
 <h3>Commands</h3>
<dl> 
<dt><b> -c,--clean=<i>&lt;option&gt;</i></b></dt> 
<dd>Clean up: remove logfile and all targets. If option is one of [intermediates, outputs, cache], only indicated files are removed.</dd> 
<dt><b> -f,--summary-log=<i>&lt;file&gt;</i></b></dt> 
<dd>Write summary of workflow to file.</dd> 
<dt><b> -h,--help</b></dt> 
<dd>Show this help screen.</dd> 
<dt><b> -v,--version</b></dt> 
<dd>Show version string.</dd> 
<dt><b> -X,--chdir=<i>&lt;directory&gt;</i></b></dt> 
<dd>Chdir to enable executing the Makefile in other directory.</dd> 
<dt><b> --argv=<i>&lt;file&gt;</i></b></dt> 
<dd>Use command line arguments from JSON file.   </dd>
</dl> <h3>Workflow Handling</h3>
<dl> 
<dt><b> -a,--advertise</b></dt> 
<dd>Advertise the manager information to a catalog server.</dd> 
<dt><b> -l,--makeflow-log=<i>&lt;logfile&gt;</i></b></dt> 
<dd>Use this file for the makeflow log. (default is X.makeflowlog)</dd> 
<dt><b> -L,--batch-log=<i>&lt;logfile&gt;</i></b></dt> 
<dd>Use this file for the batch system log. (default is X.<i>&lt;type&gt;</i>log)</dd> 
<dt><b> -m,--email=<i>&lt;email&gt;</i></b></dt> 
<dd>Email summary of workflow to address.</dd> 
<dt><b> -j,--max-local=<i>&lt;#&gt;</i></b></dt> 
<dd>Max number of local jobs to run at once. (default is # of cores)</dd> 
<dt><b> -J,--max-remote=<i>&lt;#&gt;</i></b></dt> 
<dd>Max number of remote jobs to run at once. (default is 1000 for -Twq, 100 otherwise)</dd> 
<dt><b> -R,--retry</b></dt> 
<dd>Automatically retry failed batch jobs up to 100 times.</dd> 
<dt><b> -r,--retry-count=<i>&lt;n&gt;</i></b></dt> 
<dd>Automatically retry failed batch jobs up to n times.</dd> 
<dt><b> --local-cores=<i>&lt;#&gt;</i></b></dt> 
<dd>Max number of cores used for local execution.</dd> 
<dt><b> --local-memory=<i>&lt;#&gt;</i></b></dt> 
<dd>Max amount of memory used for local execution.</dd> 
<dt><b> --local-disk=<i>&lt;#&gt;</i></b></dt> 
<dd>Max amount of disk used for local execution. <p>OPTION_END</p>  </dd>
</dl> <h3>Batch Options</h3>
<dl> 
<dt><b> -B,--batch-options=<i>&lt;options&gt;</i></b></dt> 
<dd>Add these options to all batch submit files.</dd> 
<dt><b> --send-environment</b></dt> 
<dd>Send all local environment variables in remote execution.</dd> 
<dt><b> --wait-for-files-upto=<i>&lt;#&gt;</i></b></dt> 
<dd>Wait for output files to be created upto this many seconds (e.g., to deal with NFS semantics).</dd> 
<dt><b> -S,--submission-timeout=<i>&lt;timeout&gt;</i></b></dt> 
<dd>Time to retry failed batch job submission. (default is 3600s)</dd> 
<dt><b> -T,--batch-type=<i>&lt;type&gt;</i></b></dt> 
<dd>Batch system type: local, dryrun, condor, wq, vine, uge, pbs, torque, slurm, moab, cluster, amazon. (default is local)</dd> 
<dt><b> --safe-submit-mode</b></dt> 
<dd>Excludes resources at submission. (SLURM, TORQUE, and PBS)</dd> 
<dt><b> --ignore-memory-spec</b></dt> 
<dd>Excludes memory at submission. (SLURM)</dd> 
<dt><b> --batch-mem-type=<i>&lt;type&gt;</i></b></dt> 
<dd>Specify memory resource type. (SGE)</dd> 
<dt><b> --working-dir=<i>&lt;dir|url&gt;</i></b></dt> 
<dd>Working directory for batch system.</dd> 
<dt><b> --sandbox</b></dt> 
<dd>Run task in sandbox using bash script and task directory.</dd> 
<dt><b> --verbose-jobnames</b></dt> 
<dd>Set the job name based on the command.</dd> 
<dt><b> --keep-wrapper-stdout</b></dt> 
<dd>Do not redirect to /dev/null the stdout file from the batch system.   </dd>
</dl> <h3>JSON/JX Options</h3>
<dl> 
<dt><b> --json</b></dt> 
<dd>Interpret <i>&lt;dagfile&gt;</i> as a JSON format Makeflow.</dd> 
<dt><b> --jx</b></dt> 
<dd>Evaluate JX expressions in <i>&lt;dagfile&gt;</i>. Implies --json.</dd> 
<dt><b> --jx-args=<i>&lt;args&gt;</i></b></dt> 
<dd>Read variable definitions from the JX file <i>&lt;args&gt;</i>.</dd> 
<dt><b> --jx-define=<i>&lt;VAL=EXPR&gt;</i></b></dt> 
<dd>Set the variable <i>&lt;VAL&gt;</i> to the JX expression <i>&lt;EXPR&gt;</i>.</dd> 
<dt><b> --jx-context=<i>&lt;ctx&gt;</i></b></dt> 
<dd>Deprecated. See '--jx-args'.   </dd>
</dl> <h3>Debugging Options</h3>
<dl> 
<dt><b> -d,--debug=<i>&lt;subsystem&gt;</i></b></dt> 
<dd>Enable debugging for this subsystem.</dd> 
<dt><b> -o,--debug-file=<i>&lt;file&gt;</i></b></dt> 
<dd>Write debugging output to this file. By default, debugging is sent to stderr (&quot;:stderr&quot;). You may specify logs to be sent to stdout (&quot;:stdout&quot;) instead.</dd> 
<dt><b> --debug-rotate-max=<i>&lt;byte&gt;</i></b></dt> 
<dd>Rotate debug file once it reaches this size.</dd> 
<dt><b> --verbose</b></dt> 
<dd>Display runtime progress on stdout.   </dd>
</dl> <h3>TaskVine and Work Queue Options</h3>
<dl> 
<dt><b> -C,--catalog-server=<i>&lt;catalog&gt;</i></b></dt> 
<dd>Set catalog server to <i>&lt;catalog&gt;</i>. Format: HOSTNAME:PORT</dd> 
<dt><b> -F,--wq-fast-abort=<i>&lt;#&gt;</i></b></dt> 
<dd>WorkQueue fast abort multiplier. (default is deactivated)</dd> 
<dt><b> -M,--project-name=<i>&lt;project&gt;</i></b></dt> 
<dd>Set the project name to <i>&lt;project&gt;</i>.</dd> 
<dt><b> -p,--port=<i>&lt;port&gt;</i></b></dt> 
<dd>Port number to use with WorkQueue. (default is 9123, 0=arbitrary)</dd> 
<dt><b> -Z,--port-file=<i>&lt;file&gt;</i></b></dt> 
<dd>Select port at random and write it to this file. (default is disabled)</dd> 
<dt><b> -P,--priority=<i>&lt;integer&gt;</i></b></dt> 
<dd>Priority. Higher the value, higher the priority.</dd> 
<dt><b> -t,--keepalive-timeout=<i>&lt;#&gt;</i></b></dt> 
<dd>Work Queue keepalive timeout (default: 30s)</dd> 
<dt><b> -u,--keepalive-interval=<i>&lt;#&gt;</i></b></dt> 
<dd>Work Queue keepalive interval (default: 120s)</dd> 
<dt><b> -W,--schedule=<i>&lt;mode&gt;</i></b></dt> 
<dd>WorkQueue scheduling algorithm. (time|files|fcfs)</dd> 
<dt><b> --password=<i>&lt;pwfile&gt;</i></b></dt> 
<dd>Password file for authenticating workers.</dd> 
<dt><b> --ssl-cert=<i>&lt;&gt;</i></b></dt> 
<dd>Set the SSL certificate file for encrypting connection.</dd> 
<dt><b> --ssl-key=<i>&lt;&gt;</i></b></dt> 
<dd>Set the SSL certificate file for encrypting connection.</dd> 
<dt><b> --cache-mode</b></dt> 
<dd>Control worker caching mode. (never|workflow|forever)</dd> 
<dt><b> --preferred-connection=<i>&lt;connection&gt;</i></b></dt> 
<dd>Indicate preferred connection. Chose one of by_ip or by_hostname. (default is by_ip)   </dd>
</dl> <h3>Monitor Options</h3>
<dl> 
<dt><b> --monitor=<i>&lt;dir&gt;</i></b></dt> 
<dd>Enable the resource monitor, and write the monitor logs to <i>&lt;dir&gt;</i></dd> 
<dt><b> --monitor=<i>&lt;dir&gt;</i></b></dt> 
<dd>Enable the resource monitor, and write the monitor logs to <i>&lt;dir&gt;</i></dd> 
<dt><b> --monitor-exe=<i>&lt;file&gt;</i></b></dt> 
<dd>Specify resource monitor executable.</dd> 
<dt><b> --monitor-with-time-series</b></dt> 
<dd>Enable monitor time series. (default is disabled)</dd> 
<dt><b> --monitor-with-opened-files</b></dt> 
<dd>Enable monitoring of openened files. (default is disabled)</dd> 
<dt><b> --monitor-interval=<i>&lt;n&gt;</i></b></dt> 
<dd>Set monitor interval to <i>&lt;n&gt;</i> seconds. (default 1 second)</dd> 
<dt><b> --monitor-log-fmt=<i>&lt;fmt&gt;</i></b></dt> 
<dd>Format for monitor logs. (default resource-rule-%06.6d, %d -&gt; rule number)</dd> 
<dt><b> --monitor-measure-dir</b></dt> 
<dd>Monitor measures the task's current execution directory size.</dd> 
<dt><b> --allocation=<i>&lt;waste&gt;</i></b></dt> 
<dd>When monitoring is enabled, automatically assign resource allocations to tasks. Makeflow will try to minimize waste or maximize throughput.   </dd>
</dl> <h3>Umbrella Options</h3>
<dl> 
<dt><b> --umbrella-binary=<i>&lt;filepath&gt;</i></b></dt> 
<dd>Umbrella binary for running every rule in a makeflow.</dd> 
<dt><b> --umbrella-log-prefix=<i>&lt;filepath&gt;</i></b></dt> 
<dd>Umbrella log file prefix for running every rule in a makeflow. (default is <i>&lt;makefilename&gt;</i>.umbrella.log)</dd> 
<dt><b> --umbrella-log-prefix=<i>&lt;filepath&gt;</i></b></dt> 
<dd>Umbrella log file prefix for running every rule in a makeflow. (default is <i>&lt;makefilename&gt;</i>.umbrella.log)</dd> 
<dt><b> --umbrella-mode=<i>&lt;mode&gt;</i></b></dt> 
<dd>Umbrella execution mode for running every rule in a makeflow. (default is local)</dd> 
<dt><b> --umbrella-spec=<i>&lt;filepath&gt;</i></b></dt> 
<dd>Umbrella spec for running every rule in a makeflow.   </dd>
</dl> <h3>Docker Support</h3>
<dl> 
<dt><b> --docker=<i>&lt;image&gt;</i></b></dt> 
<dd>Run each task in the Docker container with this name. The image will be obtained via &quot;docker pull&quot; if it is not already available.</dd> 
<dt><b> --docker-tar=<i>&lt;tar&gt;</i></b></dt> 
<dd>Run each task in the Docker container given by this tar file. The image will be uploaded via &quot;docker load&quot; on each execution site.</dd> 
<dt><b> --docker-opt=<i>&lt;string&gt;</i></b></dt> 
<dd>Specify options to be used in DSingularityocker execution.   </dd>
</dl> <h3>Singularity Support</h3>
<dl> 
<dt><b> --singularity=<i>&lt;image&gt;</i></b></dt> 
<dd>Run each task in the Singularity container with this name. The container will be created from the passed in image.</dd> 
<dt><b> --singularity-opt=<i>&lt;string&gt;</i></b></dt> 
<dd>Specify options to be used in Singularity execution.   </dd>
</dl> <h3>Amazon Options</h3>
<dl> 
<dt><b> --amazon-config=<i>&lt;path&gt;</i></b></dt> 
<dd>Path to Amazon EC2 configuration file generated by makeflow_ec2_setup.   </dd>
</dl> <h3>Kubernetes Options</h3>
<dl> 
<dt><b> --k8s-image=<i>&lt;docker_image&gt;</i></b></dt> 
<dd>Indicate the Docker image for running pods on Kubernetes cluster.   </dd>
</dl> <h3>Mountfile Support</h3>
<dl> 
<dt><b> --mounts=<i>&lt;mountfile&gt;</i></b></dt> 
<dd>Use this file as a mountlist. Every line of a mountfile can be used to specify the source and target of each input dependency in the format of <b>target source</b> (Note there should be a space between target and source.).</dd> 
<dt><b> --cache=<i>&lt;cache_dir&gt;</i></b></dt> 
<dd>Use this dir as the cache for file dependencies.   </dd>
</dl> <h3>Archiving Options</h3>
<dl> 
<dt><b> --archive=<i>&lt;&gt;</i></b></dt> 
<dd>Archive results of workflow at the specified path (by default /tmp/makeflow.archive.$UID) and use outputs of any archived jobs instead of re-executing job</dd> 
<dt><b> --archive-dir=<i>&lt;path&gt;</i></b></dt> 
<dd>Specify archive base directory.</dd> 
<dt><b> --archive-read=<i>&lt;path&gt;</i></b></dt> 
<dd>Only check to see if jobs have been cached and use outputs if it has been</dd> 
<dt><b> --archive-s3=<i>&lt;s3_bucket&gt;</i></b></dt> 
<dd>Base S3 Bucket name</dd> 
<dt><b> --archive-s3-no-check=<i>&lt;s3_bucket&gt;</i></b></dt> 
<dd>Blind upload files to S3 bucket (No existence check in bucket).</dd> 
<dt><b> --s3-hostname=<i>&lt;s3_hostname&gt;</i></b></dt> 
<dd>Base S3 hostname. Used for AWS S3.</dd> 
<dt><b> --s3-keyid=<i>&lt;s3_key_id&gt;</i></b></dt> 
<dd>Access Key for cloud server. Used for AWS S3.</dd> 
<dt><b> --s3-secretkey=<i>&lt;secret_key&gt;</i></b></dt> 
<dd>Secret Key for cloud server. Used for AWS S3.   </dd>
</dl> <h3>VC3 Builder Options</h3>
<dl> 
<dt><b> --vc3-builder</b></dt> 
<dd>Enable VC3 Builder</dd> 
<dt><b> --vc3-exe=<i>&lt;file&gt;</i></b></dt> 
<dd>VC3 Builder executable location</dd> 
<dt><b> --vc3-log=<i>&lt;file&gt;</i></b></dt> 
<dd>VC3 Builder log name</dd> 
<dt><b> --vc3-options=<i>&lt;string&gt;</i></b></dt> 
<dd>VC3 Builder option string   </dd>
</dl> <h3>Other Options</h3>
<dl> 
<dt><b> -A,--disable-afs-check</b></dt> 
<dd>Disable the check for AFS. (experts only)</dd> 
<dt><b> -z,--zero-length-error</b></dt> 
<dd>Force failure on zero-length output files.</dd> 
<dt><b> -g,--gc=<i>&lt;type&gt;</i></b></dt> 
<dd>Enable garbage collection. (ref_cnt|on_demand|all)</dd> 
<dt><b> --gc-size=<i>&lt;int&gt;</i></b></dt> 
<dd>Set disk size to trigger GC. (on_demand only)</dd> 
<dt><b> -G,--gc-count=<i>&lt;int&gt;</i></b></dt> 
<dd>Set number of files to trigger GC. (ref_cnt only)</dd> 
<dt><b> --wrapper=<i>&lt;script&gt;</i></b></dt> 
<dd>Wrap all commands with this <b>script</b>. Each rule's original recipe is appended to <b>script</b> or replaces the first occurrence of <b>{}</b> in <b>script</b>.</dd> 
<dt><b> --wrapper-input=<i>&lt;file&gt;</i></b></dt> 
<dd>Wrapper command requires this input file. This option may be specified more than once, defining an array of inputs. Additionally, each job executing a recipe has a unique integer identifier that replaces occurrences <b>%%</b> in <b>file</b>.</dd> 
<dt><b> --wrapper-output=<i>&lt;file&gt;</i></b></dt> 
<dd>Wrapper command requires this output file. This option may be specified more than once, defining an array of outputs. Additionally, each job executing a recipe has a unique integer identifier that replaces occurrences <b>%%</b> in <b>file</b>.</dd> 
<dt><b> --enforcement</b></dt> 
<dd>Use Parrot to restrict access to the given inputs/outputs.</dd> 
<dt><b> --parrot-path=<i>&lt;path&gt;</i></b></dt> 
<dd>Path to parrot_run executable on the host system.</dd> 
<dt><b> --env-replace-path=<i>&lt;path&gt;</i></b></dt> 
<dd>Path to env_replace executable on the host system.</dd> 
<dt><b> --skip-file-check</b></dt> 
<dd>Do not check for file existence before running.</dd> 
<dt><b> --do-not-save-failed-output</b></dt> 
<dd>Disable saving failed nodes to directory for later analysis.</dd> 
<dt><b> --shared-fs=<i>&lt;dir&gt;</i></b></dt> 
<dd>Assume the given directory is a shared filesystem accessible at all execution sites.</dd> 
<dt><b> -X,--change-directory=<i>&lt;dir&gt;</i></b></dt> 
<dd>Change to <i>&lt;dir&gt;</i> prior to executing the workflow.</dd> 
<dt><b> -X,--change-directory=<i>&lt;dir&gt;</i></b></dt> 
<dd>Change to <i>&lt;dir&gt;</i> prior to executing the workflow.   </dd>
</dl> <h2>DRYRUN MODE</h2>
<p>When the batch system is set to <b>-T</b> <i>&lt;dryrun&gt;</i>, Makeflow runs as usual but does not actually execute jobs or modify the system. This is useful to check that wrappers and substitutions are applied as expected. In addition, Makeflow will write an equivalent shell script to the batch system log specified by <b>-L</b> <i>&lt;logfile&gt;</i>. This script will run the commands in serial that Makeflow would have run. This shell script format may be useful for archival purposes, since it does not depend on Makeflow.</p>
 <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables will affect the execution of your <b>Makeflow</b>:</p> <h3>BATCH_OPTIONS</h3>
<p>This corresponds to the <b>-B</b> <i>&lt;options&gt;</i> parameter and will pass extra batch options to the underlying execution engine.</p>
 <h3>MAKEFLOW_MAX_LOCAL_JOBS</h3>
<p>This corresponds to the <b>-j</b> <i>&lt;#&gt;</i> parameter and will set the maximum number of local batch jobs. If a <b>-j</b> <i>&lt;#&gt;</i> parameter is specified, the minimum of the argument and the environment variable is used.</p>
 <h3>MAKEFLOW_MAX_REMOTE_JOBS</h3>
<p>This corresponds to the <b>-J</b> <i>&lt;#&gt;</i> parameter and will set the maximum number of local batch jobs. If a <b>-J</b> <i>&lt;#&gt;</i> parameter is specified, the minimum of the argument and the environment variable is used.</p>
<p>Note that variables defined in your <b>Makeflow</b> are exported to the environment.</p>
 <h3>TCP_LOW_PORT</h3>
<p>Inclusive low port in range used with -p 0.</p>
 <h3>TCP_HIGH_PORT</h3>
<p>Inclusive high port in range used with -p 0.</p>
 <h2>EXIT STATUS</h2>
<p>On success, returns zero. On failure, returns non-zero.</p>
 <h2>EXAMPLES</h2>
<p>Run makeflow locally with debugging:</p>
<dl> 
 
<dd> <pre>makeflow -d all Makeflow</pre> </dd>
</dl>
<p>Run makeflow on Condor will special requirements:</p>
<dl> 
 
<dd> <pre>makeflow -T condor -B &quot;requirements = MachineGroup == 'ccl'&quot; Makeflow</pre> </dd>
</dl>
<p>Run makeflow with WorkQueue using named workers:</p>
<dl> 
 
<dd> <pre>makeflow -T wq -a -M project.name Makeflow</pre> </dd>
</dl>
<p>Create a directory containing all of the dependencies required to run the specified makeflow</p>
<dl> 
 
<dd> <pre>makeflow -b bundle Makeflow</pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>

<ul> <li><b>Cooperative Computing Tools Documentation</b></li> <li><b>Makeflow User Manual</b></li> <li><b>makeflow(1)</b> <b>makeflow_monitor(1)</b> <b>makeflow_analyze(1)</b> <b>makeflow_viz(1)</b> <b>makeflow_graph_log(1)</b> <b>starch(1)</b> <b>makeflow_ec2_setup(1)</b> <b>makeflow_ec2_cleanup(1)</b>    </li>
</ul>
