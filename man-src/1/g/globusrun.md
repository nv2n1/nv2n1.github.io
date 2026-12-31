---

title: "globusrun(1)"
name: "globusrun"
section: "1"
letter: "g"
url: "/docs/linux/man/1-globusrun/"
description: "globusrun – Execute and manage jobs via GRAM"
---

<p>globusrun – Execute and manage jobs via GRAM</p> <h2>SYNOPSIS</h2>
<p>globusrun [-help | -usage | -version -versions ]</p><p>globusrun [-p | -parse] { -f FILENAME | -file FILENAME | RSL }</p><p>globusrun [OPTIONS] {-r RESOURCE| -resource RESOURCE} { -a | -authenticate-only }</p><p>globusrun [OPTIONS] {-r RESOURCE| -resource RESOURCE} { -j | -jobmanager-version }</p><p>globusrun [OPTIONS] {-k | -kill } JOBID</p><p>globusrun [OPTIONS] [ -full-proxy | -D ] { -y | -refresh-proxy } JOBID</p><p>globusrun [OPTIONS] -status JOBID</p><p>globusrun [OPTIONS] { -r RESOURCE | -resource RESOURCE } { -f FILENAME | -file FILENAME | RSL}</p><h2>DESCRIPTION</h2>
<p>The <b>globusrun</b> program for submits and manages jobs run on a local or remote job host. The jobs are controlled by the <b>globus-job-manager</b> program which interfaces with a local resource manager that schedules and executes the job.</p>
<p>The <b>globusrun</b> program can be run in a number of different modes chosen by command-line options.</p>
<p>When <i>-help</i>, <i>-usage</i>, <i>-version</i>, or <i>-versions</i> command-line options are used, <b>globusrun</b> will print out diagnostic information and then exit.</p>
<p>When the <i>-p</i> or <i>-parse</i> command-line option is present, <b>globusrun</b> will verify the syntax of the RSL specification and then terminate. If the syntax is valid, <b>globusrun</b> will print out the string RSL Parsed Successfully... and exit with a zero exit code; otherwise, it will print an error message and terminate with a non-zero exit code.</p>
<p>When the <i>-a</i> or <i>-authenticate-only</i> command-line option is present, <b>globusrun</b> will verify that the service named by <i>RESOURCE</i> exists and the client’s credentials are granted permission to access that service. If authentication is successful, <b>globusrun</b> will display the string GRAM Authentication test successful and exit with a zero exit code; otherwise it will print an explanation of the problem and will with a non-zero exit code.</p>
<p>When the <i>-j</i> or <i>-jobmanager-version</i> command-line option is present, <b>globusrun</b> will attempt to determine the software version that the service named by <i>RESOURCE</i> is running. If successful, it will display both the Toolkit version and the Job Manager package version and exit with a zero exit code; otherwise, it will print an explanation of the problem and exit with a non-zero exit code.</p>
<p>When the <i>-k</i> or <i>-kill</i> command-line option is present, <b>globusrun</b> will attempt to terminate the job named by <i>JOB_ID</i>. If successful, <b>globusrun</b> will exit with zero; otherwise it will display an explanation of the problem and exit with a non-zero exit code.</p>
<p>When the <i>-y</i> or <i>-refresh-proxy</i> command-line option is present, <b>globusrun</b> will attempt to delegate a new X.509 proxy to the job manager which is managing the job named by <i>JOBID</i>. If successful, <b>globusrun</b> will exit with zero; otherwise it will display an explanation of the problem and exit with a non-zero exit code. This behavior can be modified by the <i>-full-proxy</i> or <i>-D</i> command-line options to enable full proxy delegation. The default is limited proxy delegation.</p>
<p>When the <i>-status</i> command-line option is present, <b>globusrun</b> will attempt to determine the current state of the job. If successful, the state will be printed to standard output and <b>globusrun</b> will exit with a zero exit code; otherwise, a description of the error will be displayed and it will exit with a non-zero exit code.</p>
<p>Otherwise, <b>globusrun</b> will submit the job to a GRAM service. By default, <b>globusrun</b> waits until the job has terminated or failed before exiting, displaying information about job state changes and at exit time, the job exit code if it is provided by the GRAM service.</p>
<p>The <b>globusrun</b> program can also function as a <b>GASS</b> file server to allow the <b>globus-job-manager</b> program to stage files to and from the machine on which <b>globusrun</b> is executed to the GRAM service node. This behavior is controlled by the <i>-s</i>, <i>-o</i>, and <i>-w</i> command-line options.</p>
<p>Jobs submitted by <b>globusrun</b> can be monitored interactively or detached. To have <b>globusrun</b> detach from the GRAM service after submitting the job, use the <i>-b</i> or <i>-F</i> command-line options.</p> <h2>OPTIONS</h2>
<p><b>-help</b></p>
<p>Display a help message to standard error and exit.</p>
<p><b>-usage</b></p>
<p>Display a one-line usage summary to standard error and exit.</p>
<p><b>-version</b></p>
<p>Display the software version of <b>globusrun</b> to standard error and exit.</p>
<p><b>-versions</b></p>
<p>Display the software version of all modules used by <b>globusrun</b> (including DiRT information) to standard error and then exit.</p>
<p><b>-p, -parse</b></p>
<p>Do a parse check on the job specification and print diagnostics. If a parse error occurs, <b>globusrun</b> exits with a non-zero exit code.</p>
<p><b>-f FILENAME, -file FILENAME</b></p>
<p>Read job specification from the file named by <i>FILENAME</i></p>
<p><b>-n, -no-interrupt</b></p>
<p>Disable handling of the SIGINT signal, so that the interrupt character (typically Control-C causes <b>globusrun</b> to terminate without canceling the job.</p>
<p><b>-r RESOURCE</b></p>
<p>Submit the request to the resource specified by <i>RESOURCE</i>. A resource may be specified in the following ways:</p>
<p>•<i>HOST</i></p>

<p>•<i>HOST</i>:<i>PORT</i></p>

<p>•<i>HOST</i>:<i>PORT</i>/<i>SERVICE</i></p>

<p>•<i>HOST</i>/<i>SERVICE</i></p>

<p>•<i>HOST</i>:/<i>SERVICE</i></p>

<p>•<i>HOST</i>::<i>SUBJECT</i></p>

<p>•<i>HOST</i>:<i>PORT</i>:<i>SUBJECT</i></p>

<p>•<i>HOST</i>/<i>SERVICE</i>:<i>SUBJECT</i></p>

<p>•<i>HOST</i>:/<i>SERVICE</i>:<i>SUBJECT</i></p>

<p>•<i>HOST</i>:<i>PORT</i>/<i>SERVICE</i>:<i>SUBJECT</i> If any of <i>PORT</i>, <i>SERVICE</i>, or <i>SUBJECT</i> is omitted, the defaults of 2811, jobmanager, and host@<i>HOST</i> are used respectively.</p> <p><b>-j, -jobmanager-version</b></p>
<p>Print the software version being run by the service running at <i>RESOURCE</i>.</p>
<p><b>-k </b><b></b><i>JOBID</i><b>, -kill </b><b></b><i>JOBID</i></p>
<p>Kill the job named by <i>JOBID</i>.</p>
<p><b>-D, -full-proxy</b></p>
<p>Delegate a full impersonation proxy to the service. By default, a limited proxy is delegated when needed.</p>
<p><b>-y, -refresh-proxy</b>: Delegate a new proxy to the service processing JOBID.</p>
<p><b>-status</b></p>
<p>Display the current status of the job named by JOBID.</p>
<p><b>-q, -quiet</b></p>
<p>Do not display job state change or exit code information.</p>
<p><b>-o, -output-enable</b></p>
<p>Start a GASS server within the <b>globusrun</b> application that allows access to its standard output and standard error streams only. Also, augment the <i>RSL</i> with a definition of the GLOBUSRUN_GASS_URL RSL substitution and add stdout and stderr clauses which redirect the output and error streams of the job to the output and error streams of the interactive <b>globusrun</b> command. If this is specified, then <b>globusrun</b> acts as though the <i>-q</i> were also specified.</p>
<p><b>-s, -server</b></p>
<p>Start a GASS server within the <b>globusrun</b> application that allows access to its standard output and standard error streams for writing and any file local the the <b>globusrun</b> invocation for reading. Also, augment the <i>RSL</i> with a definition of the GLOBUSRUN_GASS_URL RSL substitution and add stdout and stderr clauses which redirect the output and error streams of the job to the output and error streams of the interactive <b>globusrun</b> command. If this is specified, then <b>globusrun</b> acts as though the <i>-q</i> were also specified.</p>
<p><b>-w, -write-allow</b></p>
<p>Start a GASS server within the <b>globusrun</b> application that allows access to its standard output and standard error streams for writing and any file local the the <b>globusrun</b> invocation for reading or writing. Also, augment the <i>RSL</i> with a definition of the GLOBUSRUN_GASS_URL RSL substitution and add stdout and stderr clauses which redirect the output and error streams of the job to the output and error streams of the interactive <b>globusrun</b> command. If this is specified, then <b>globusrun</b> acts as though the <i>-q</i> were also specified.</p>
<p><b>-b, -batch</b></p>
<p>Terminate after submitting the job to the GRAM service. The GASS-related options can be used to stage input files, but standard output, standard error, and file staging after the job completes will not be processed. The <b>globusrun</b> program will exit after the job hits any of the following states:</p>
<p>•PENDING</p>

<p>•ACTIVE</p>

<p>•FAILED</p>

<p>•DONE</p> <p><b>-F, -fast-batch</b></p>
<p>Terminate after submitting the job to the GRAM service. The <b>globusrun</b> program will exit after it receives a reply from the service. The <i>JOBID</i> will be displayed to standard output before terminating so that the job can be checked with the <i>-status</i> command-line option or modified by the <i>-refresh-proxy</i> or <i>-kill</i> command-line options.</p>
<p><b>-d, -dryrun</b></p>
<p>Submit the job with the dryrun attribute set to true. When this is done, the job manager will prepare to start the job but start short of submitting it to the service. This can be used to detect problems with the <i>RSL</i>.</p> <h2>ENVIRONMENT</h2>
<p>The following variables affect the execution of <b>globusrun</b></p>
<p><b>X509_USER_PROXY</b></p>
<p>Path to proxy credential.</p>
<p><b>X509_CERT_DIR</b></p>
<p>Path to trusted certificate directory.</p> <h2>BUGS</h2>
<p>The <b>globusrun</b> program assumes any failure to contact the job means the job has terminated. In fact, this may be due to the <b>globus-job-manager</b> program exiting after all jobs it is managing have reached the DONE or FAILED states. In order to reliably detect job termination, the two_phase RSL attribute should be used.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-globus-job-submit/">globus-job-submit</a></b>(1), <b><a href="/docs/linux/man/1-globus-job-run/">globus-job-run</a></b>(1), <b><a href="/docs/linux/man/1-globus-job-clean/">globus-job-clean</a></b>(1), <b><a href="/docs/linux/man/1-globus-job-get-output/">globus-job-get-output</a></b>(1), <b><a href="/docs/linux/man/1-globus-job-cancel/">globus-job-cancel</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Copyright © 1999-2014 University of Chicago</p>
