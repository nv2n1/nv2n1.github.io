---

title: "globus-job-submit(1)"
name: "globus-job-submit"
section: "1"
letter: "g"
url: "/docs/linux/man/1-globus-job-submit/"
description: "globus-job-submit – Submit a batch job using GRAM"
---

<p>globus-job-submit – Submit a batch job using GRAM</p> <h2>SYNOPSIS</h2>
<p>globus-job-submit [-dumprsl|-dryrun|-verify] [-file ARGUMENT_FILE] SERVICE-CONTACT [OPTIONS] EXECUTABLE ARGUMENT...</p><p>globus-job-submit [-help | -usage | -version | -versions]</p><h2>DESCRIPTION</h2>
<p>The <b>globus-job-submit</b> program constructs a job description from its command-line options and then submits the job to the GRAM service running at <i>SERVICE_CONTACT</i>. The executable and arguments to the executable are provided on the command-line after all other options. Note that the <i>-dumprsl</i>, <i>-dryrun</i>, <i>-verify</i>, and <i>-file</i> command-line options must occur before the first non-option argument, the <i>SERVICE_CONTACT</i>.</p>
<p>The <b>globus-job-submit</b> provides similar functionality to <b>globusrun</b> in that it allows batch submission of GRAM jobs. However, unlike <b>globusrun</b>, it uses command-line parameters to define the job instead of RSL expressions.</p>
<p>To retrieve the output and error streams of the job, use the program <b>globus-job-get-output</b>. To reclaim resources used by the job by deleting cached files and job state, use the program <b>globus-job-clean</b>. To cancel a batch job submitted by <b>globus-job-submit</b>, use the program <b>globus-job-cancel</b>.</p> <h2>OPTIONS</h2>
<p>The full set of options to <b>globus-job-submit</b> are:</p>
<p><b>-help, -usage</b></p>
<p>Display a help message to standard error and exit.</p>
<p><b>-version</b></p>
<p>Display the software version of the <b>globus-job-submit</b> program to standard output.</p>
<p><b>-versions</b></p>
<p>Display the software version of the <b>globus-job-submit</b> program including DiRT information to standard output.</p>
<p><b>-dumprsl</b></p>
<p>Translate the command-line options to <b>globus-job-submit</b> into an RSL expression that can be used with tools such as <b>globusrun</b>.</p>
<p><b>-dryrun</b></p>
<p>Submit the job request to the GRAM service with the dryrun option enabled. When this option is used, the GRAM service prepares to execute the job but stops before submitting the job to the LRM. This can be used to diagnose some problems such as missing files.</p>
<p><b>-verify</b></p>
<p>Submit the job request to the GRAM service with the dryrun option enabled and then without it enabled if the dryrun is successful.</p>
<p><b>-file </b><b></b><i>ARGUMENT_FILE</i></p>
<p>Read additional command-line options from <i>ARGUMENT_FILE</i>.</p>
<p><b>-np </b><b></b><i>PROCESSES</i><b>, -count </b><b></b><i>PROCESSES</i></p>
<p>Start <i>PROCESSES</i> instances of the executable as a single job.</p>
<p><b>-m </b><b></b><i>MAX_TIME</i><b>, -maxtime </b><b></b><i>MAX_TIME</i></p>
<p>Schedule the job to run for a maximum of <i>MAX_TIME</i> minutes.</p>
<p><b>-p </b><b></b><i>PROJECT</i><b>, -project </b><b></b><i>PROJECT</i></p>
<p>Request that the job use the allocation <i>PROJECT</i> when submitting the job to the LRM.</p>
<p><b>-q </b><b></b><i>QUEUE</i><b>, -queue </b><b></b><i>QUEUE</i></p>
<p>Request that the job be submitted to the LRM using the named <i>QUEUE</i>.</p>
<p><b>-d </b><b></b><i>DIRECTORY</i><b>, -directory </b><b></b><i>DIRECTORY</i></p>
<p>Run the job in the directory named by <i>DIRECTORY</i>. Input and output files will be interpreted relative to this directory. This directory must exist on the file system on the LRM-managed resource. If not specified, the job will run in the home directory of the user the job is running as.</p>
<p><b>-env </b><b></b><i>NAME</i><b>=</b><b></b><i>VALUE</i></p>
<p>Define an environment variable named by <i>NAME</i> with the value <i>VALUE</i> in the job environment. This option may be specified multiple times to define multiple environment variables.</p>
<p><b>-stdin [-l | -s] </b><b></b><i>STDIN_FILE</i></p>
<p>Use the file named by <i>STDIN_FILE</i> as the standard input of the job. If the <i>-l</i> option is specified, then this file is interpreted to be on a file system local to the LRM. If the <i>-s</i> option is specified, then this file is interpreted to be on the file system where <b>globus-job-submit</b> is being executed, and the file will be staged via GASS. If neither is specified, the local behavior is assumed.</p>
<p><b>-stdout [-l | -s] </b><b></b><i>STDOUT_FILE</i></p>
<p>Use the file named by <i>STDOUT_FILE</i> as the destination for the standard output of the job. If the <i>-l</i> option is specified, then this file is interpreted to be on a file system local to the LRM. If the <i>-s</i> option is specified, then this file is interpreted to be on the file system where <b>globus-job-submit</b> is being executed, and the file will be staged via GASS. If neither is specified, the local behavior is assumed.</p>
<p><b>-stderr [-l | -s] </b><b></b><i>STDERR_FILE</i></p>
<p>Use the file named by <i>STDERR_FILE</i> as the destination for the standard error of the job. If the <i>-l</i> option is specified, then this file is interpreted to be on a file system local to the LRM. If the <i>-s</i> option is specified, then this file is interpreted to be on the file system where <b>globus-job-submit</b> is being executed, and the file will be staged via GASS. If neither is specified, the local behavior is assumed.</p>
<p><b>-x </b><b></b><i>RSL_CLAUSE</i></p>
<p>Add a set of custom RSL attributes described by <i>RSL_CLAUSE</i> to the job description. The clause must be an RSL conjunction and may contain one or more attributes. This can be used to include attributes which can not be defined by other command-line options of <b>globus-job-submit</b>.</p>
<p><b>-l</b></p>
<p>When included outside the context of <i>-stdin</i>, <i>-stdout</i>, or <i>-stderr</i> command-line options, <i>-l</i> option alters the interpretation of the executable path. If the <i>-l</i> option is specified, then the executable is interpreted to be on a file system local to the LRM.</p>
<p><b>-s</b></p>
<p>When included outside the context of <i>-stdin</i>, <i>-stdout</i>, or <i>-stderr</i> command-line options, <i>-l</i> option alters the interpretation of the executable path. If the <i>-s</i> option is specified, then the executable is interpreted to be on the file system where <b>globus-job-run</b> is being executed, and the file will be staged via GASS. If neither is specified, the local behavior is assumed.</p> <h2>ENVIRONMENT</h2>
<p>If the following variables affect the execution of <b>globus-job-submit</b>.</p>
<p><b>X509_USER_PROXY</b></p>
<p>Path to proxy credential.</p>
<p><b>X509_CERT_DIR</b></p>
<p>Path to trusted certificate directory.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-globusrun/">globusrun</a>(1), <a href="/docs/linux/man/1-globus-job-run/">globus-job-run</a>(1), <a href="/docs/linux/man/1-globus-job-clean/">globus-job-clean</a>(1), <a href="/docs/linux/man/1-globus-job-get-output/">globus-job-get-output</a>(1), <a href="/docs/linux/man/1-globus-job-cancel/">globus-job-cancel</a>(1)</p> <h2>AUTHOR</h2>
<p>Copyright © 1999-2014 University of Chicago</p>
