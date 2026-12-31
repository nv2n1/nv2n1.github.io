---

title: "condor_ssh_to_job(1)"
name: "condor_ssh_to_job"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_ssh_to_job/"
description: "Create an SSH session to a running job."
---

<p>condor_ssh_to_job – HTCondor Manual</p>
<p>Create an SSH session to a running job.</p>

 <h2>SYNOPSIS</h2>
<p>condor_ssh_to_job [-help]</p><p>condor_ssh_to_job [-debug] [-name schedd-name] [-pool pool-name] [-ssh ssh-command] [-keygen-options ssh-keygen-options] [-shells shell1,shell2,...] [-auto-retry] [-remove-on-interrupt] [-X | -x] cluster | cluster.proc | cluster.proc.node [remote-command]</p><h2>DESCRIPTION</h2>
<p><i>condor_ssh_to_job</i> creates an <i>ssh</i> session to a running job. The job is specified with the argument. If only the job <i>cluster</i> id is given, then the job <i>process</i> id defaults to the value 0.</p>
<p><i>condor_ssh_to_job</i> is available in Unix HTCondor distributions, and only works with jobs in the vanilla, container, docker, vm, java, local, or parallel universes. In the grid universe it only works with EC2 resources. It will not work with other grid universe jobs.</p>
<p>The user must be the owner of the job or must be a queue super user, and both the <i>condor_schedd</i> and <i>condor_starter</i> daemons must be configured to allow <i>condor_ssh_to_job</i> access. If no <i>remote-command</i> is specified, an interactive shell is created. An alternate <i>ssh</i> program such as <i>sftp</i> may be specified, using the <b>-ssh</b> option, for uploading and downloading files.</p>
<p>The remote command or shell runs with the same user id as the running job, and it is initialized with the same working directory. The environment is initialized to be the same as that of the job, plus any changes made by the shell setup scripts and any environment variables passed by the <i>ssh</i> client. In addition, the environment variable <b>_CONDOR_JOB_PIDS</b> is defined. It is a space-separated list of PIDs associated with the job. At a minimum, the list will contain the PID of the process started when the job was launched, and it will be the first item in the list. It may contain additional PIDs of other processes that the job has created.</p>
<p>If the job is a docker or container universe job, the interactive shell will be launched inside the container, and as much as possible should have all the access and visibility that the job proper does. Note this requires the container image to have a shell inside it, <i>condor_ssh_to_job</i> will fail if the container lacks a shell.</p>
<p>The <i>ssh</i> session and all processes it creates are treated by HTCondor as though they are processes belonging to the job. If the slot is preempted or suspended, the <i>ssh</i> session is killed or suspended along with the job. If the job exits before the <i>ssh</i> session finishes, the slot remains in the Claimed Busy state and is treated as though not all job processes have exited until all <i>ssh</i> sessions are closed. Multiple <i>ssh</i> sessions may be created to the same job at the same time. Resource consumption of the <i>sshd</i> process and all processes spawned by it are monitored by the <i>condor_starter</i> as though these processes belong to the job, so any policies such as PREEMPT &lt;href=&quot;../admin-manual/configuration/startd.html#PREEMPT&quot;&gt; that enforce a limit on resource consumption also take into account resources consumed by the <i>ssh</i> session.</p>
<p><i>condor_ssh_to_job</i> stores ssh keys in temporary files within a newly created and uniquely named directory. The newly created directory will be within the directory defined by the environment variable <b>TMPDIR</b>. When the ssh session is finished, this directory and the ssh keys contained within it are removed.</p>
<p>See the HTCondor administrator's manual section on configuration for details of the configuration variables related to <i>condor_ssh_to_job</i>.</p>
<p>An <i>ssh</i> session works by first authenticating and authorizing a secure connection between <i>condor_ssh_to_job</i> and the <i>condor_starter</i> daemon, using HTCondor protocols. The <i>condor_starter</i> generates an ssh key pair and sends it securely to <i>condor_ssh_to_job</i>. Then the <i>condor_starter</i> spawns <i>sshd</i> in inetd mode with its stdin and stdout attached to the TCP connection from <i>condor_ssh_to_job</i>. <i>condor_ssh_to_job</i> acts as a proxy for the <i>ssh</i> client to communicate with <i>sshd</i>, using the existing connection authorized by HTCondor. At no point is <i>sshd</i> listening on the network for connections or running with any privileges other than that of the user identity running the job. If CCB is being used to enable connectivity to the execute node from outside of a firewall or private network, <i>condor_ssh_to_job</i> is able to make use of CCB in order to form the <i>ssh</i> connection.</p>
<p>The <i>sshd</i> command HTCondor runs on the EP requires an entry in the /etc/passwd file with a valid shell and home directory. As these are often missing, the <i>condor_starter</i> uses the LD_PRELOAD environment variable to inject an implementation of the libc getpwnam function call into the ssh that forces the shell to be /bin/sh and the home directory to be the scratch directory for that user. This can be disabled on the EP by setting CONDOR_SSH_TO_JOB_FAKE_PASSWD_ENTRY &lt;href=&quot;../admin-manual/configuration/starter.html#CONDOR_SSH_TO_JOB_FAKE_PASSWD_ENTRY&quot;&gt; to false.</p>
<p><i>condor_ssh_to_job</i> is intended to work with <i>OpenSSH</i> as installed in typical environments. It does not work on Windows platforms. If the <i>ssh</i> programs are installed in non-standard locations, then the paths to these programs will need to be customized within the HTCondor configuration. Versions of <i>ssh</i> other than <i>OpenSSH</i> may work, but they will likely require additional configuration of command-line arguments, changes to the <i>sshd</i> configuration template file, and possibly modification of the $(LIBEXEC)/condor_ssh_to_job_sshd_setup script used by the <i>condor_starter</i> to set up <i>sshd</i>.</p>
<p>For jobs in the grid universe which use EC2 resources, a request that HTCondor have the EC2 service create a new key pair for the job by specifying ec2_keypair_file &lt;href=&quot;../man-pages/htcondor-jdl.html#ec2_keypair_file&quot;&gt; causes <i>condor_ssh_to_job</i> to attempt to connect to the corresponding instance via <i>ssh</i>. This attempts invokes <i>ssh</i> directly, bypassing the HTCondor networking layer. It supplies <i>ssh</i> with the public DNS name of the instance and the name of the file with the new key pair's private key. For the connection to succeed, the instance must have started an <i>ssh</i> server, and its security group(s) must allow connections on port 22. Conventionally, images will allow logins using the key pair on a single specific account. Because <i>ssh</i> defaults to logging in as the current user, the <b>-l &lt;username&gt;</b> option or its equivalent for other versions of <i>ssh</i> will be needed as part of the <i>remote-command</i> argument. Although the <b>-X</b> option does not apply to EC2 jobs, adding <b>-X</b> or <b>-Y</b> to the <i>remote-command</i> argument can duplicate the effect.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-help</b></dt> 
<dd>Display brief usage information and exit.</dd> 
<dt><b>-debug</b></dt> 
<dd>Causes debugging information to be sent to <b>stderr</b>, based on the value of the configuration variable TOOL_DEBUG &lt;href=&quot;../admin-manual/configuration/global.html#TOOL_DEBUG&quot;&gt;.</dd> 
<dt><b>-name</b> <i>schedd-name</i></dt> 
<dd>Specify an alternate <i>condor_schedd</i>, if the default (local) one is not desired.</dd> 
<dt><b>-pool</b> <i>pool-name</i></dt> 
<dd>Specify an alternate HTCondor pool, if the default one is not desired. Does not apply to EC2 jobs.</dd> 
<dt><b>-ssh</b> <i>ssh-command</i></dt> 
<dd>Specify an alternate <i>ssh</i> program to run in place of <i>ssh</i>, for example <i>sftp</i> or <i>scp</i>. Additional arguments are specified as <i>ssh-command</i>. Since the arguments are delimited by spaces, place double quote marks around the whole command, to prevent the shell from splitting it into multiple arguments to <i>condor_ssh_to_job</i>. If any arguments must contain spaces, enclose them within single quotes. Does not apply to EC2 jobs.</dd> 
<dt><b>-keygen-options</b> <i>ssh-keygen-options</i></dt> 
<dd>Specify additional arguments to the <i>ssh_keygen</i> program, for creating the ssh key that is used for the duration of the session. For example, a different number of bits could be used, or a different key type than the default. Does not apply to EC2 jobs.</dd> 
<dt><b>-shells</b> <i>shell1,shell2,...</i></dt> 
<dd>Specify a comma-separated list of shells to attempt to launch. If the first shell does not exist on the remote machine, then the following ones in the list will be tried. If none of the specified shells can be found, <i>/bin/sh</i> is used by default. If this option is not specified, it defaults to the environment variable <b>SHELL</b> from within the <i>condor_ssh_to_job</i> environment. Does not apply to EC2 jobs.</dd> 
<dt><b>-auto-retry</b></dt> 
<dd>Specifies that if the job is not yet running, <i>condor_ssh_to_job</i> should keep trying periodically until it succeeds or encounters some other error.</dd> 
<dt><b>-remove-on-interrupt</b></dt> 
<dd>If specified, attempt to remove the job from the queue if <i>condor_ssh_to_job</i> is interrupted via a CTRL-c or otherwise terminated abnormally.</dd> 
<dt><b>-X</b></dt> 
<dd>Enable X11 forwarding. Does not apply to EC2 jobs.</dd> 
<dt><b>-x</b></dt> 
<dd>Disable X11 forwarding.</dd>
</dl>
<h2>EXAMPLES</h2> 
<pre>$ condor_ssh_to_job 32.0
Welcome to slot2@tonic.cs.wisc.edu!
Your condor job is running with pid(s) 65881.
$ gdb -p 65881
(gdb) where
...
$ logout
Connection to condor-job.tonic.cs.wisc.edu closed.
</pre>
<p>To upload or download files interactively with <i>sftp</i>:</p> 
<pre>$ condor_ssh_to_job -ssh sftp 32.0
Connecting to condor-job.tonic.cs.wisc.edu...
sftp&gt; ls
...
sftp&gt; get outputfile.dat
</pre>
<p>This example shows downloading a file from the job with <i>scp</i>. The string &quot;remote&quot; is used in place of a host name in this example. It is not necessary to insert the correct remote host name, or even a valid one, because the connection to the job is created automatically. Therefore, the placeholder string &quot;remote&quot; is perfectly fine.</p> 
<pre>$ condor_ssh_to_job -ssh scp 32 remote:outputfile.dat .
</pre>
<p>This example uses <i>condor_ssh_to_job</i> to accomplish the task of running <i>rsync</i> to synchronize a local file with a remote file in the job's working directory. Job id 32.0 is used in place of a host name in this example. This causes <i>rsync</i> to insert the expected job id in the arguments to <i>condor_ssh_to_job</i>.</p> 
<pre>$ rsync -v -e &quot;condor_ssh_to_job&quot; 32.0:outputfile.dat .
</pre>
<p>Note that <i>condor_ssh_to_job</i> was added to HTCondor in version 7.3. If one uses <i>condor_ssh_to_job</i> to connect to a job on an execute machine running a version of HTCondor older than the 7.3 series, the command will fail with the error message</p> 
<pre>Failed to send CREATE_JOB_OWNER_SEC_SESSION to starter
</pre>
<h2>EXIT STATUS</h2>
<p><i>condor_ssh_to_job</i> will exit with a non-zero status value if it fails to set up an ssh session. If it succeeds, it will exit with the status value of the remote command or shell.</p> <h2>SEE ALSO</h2>
<p>condor_submit, condor_q, condor_tail, condor_transfer_data</p> <h2>AVAILABILITY</h2>
<p>Linux, MacOS</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
