---

title: "globus-personal-gatekeeper(1)"
name: "globus-personal-gatekeeper"
section: "1"
letter: "g"
url: "/docs/linux/man/1-globus-personal-gatekeeper/"
description: "globus-personal-gatekeeper – Manage a user's personal gatekeeper daemon"
---

<p>globus-personal-gatekeeper – Manage a user's personal gatekeeper daemon</p> <h2>SYNOPSIS</h2>
<pre><code>globus-personal-gatekeeper [-help ] [-usage ] [-version ] [-versions ] [-list ] [-directory CONTACT]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>globus-personal-gatekeeper</b> command is a utility which manages a gatekeeper and job manager service for a single user. Depending on the command-line arguments it will operate in one of several modes. In the first set of arguments indicated in the synopsis, the program provides information about the <b>globus-personal-gatekeeper</b> command or about instances of the <b>globus-personal-gatekeeper</b> that are running currently. The second set of arguments indicated in the synopsis provide control over starting a new <b>globus-personal-gatekeeper</b> instance. The final set of arguments provide control for terminating one or more <b>globus-personal-gatekeeper</b> instances.</p>
<p>The <i>-start</i> mode will create a new subdirectory of $HOME/.globus and write the configuration files needed to start a and write the configuration files needed to start a <b>globus-gatekeeper</b> daemon which will invoke the <b>globus-job-manager</b> service when new authenticated connections are made to its service port. The <b>globus-personal-gatekeeper</b> then exits, printing the contact string for the new gatekeeper prefixed by GRAM contact: to standard output. In addition to the arguments described above, any arguments described in <b><a href="/docs/linux/man/8-globus-job-manager/">globus-job-manager</a>(8)</b> can be appended to the command-line and will be added to the job manager configuration for the service started by the <b>globus-gatekeeper</b>.</p>
<p>The new <b>globus-gatekeeper</b> will continue to run in the background until killed by invoking <b>globus-personal-gatekeeper</b> with the <i>-kill</i> or <i>-killall</i> argument. When killed, it will kill the <b>globus-gatekeeper</b> and <b>globus-job-manager</b> processes, remove state files and configuration data, and then exit. Jobs which are running when the personal gatekeeper is killed will continue to run, but their job directory will be destroyed so they may fail in the LRM.</p>
<p>The full set of command-line options to <b>globus-personal-gatekeeper</b> consists of:</p>
<p><b>-help, -usage</b></p>
<p>Print command-line option summary and exit</p>
<p><b>-version</b></p>
<p>Print software version</p>
<p><b>-versions</b></p>
<p>Print software version including DiRT information</p>
<p><b>-list</b></p>
<p>Print a list of all currently running personal gatekeepers. These entries will be printed one per line.</p>
<p><b>-directory </b><b></b><i>CONTACT</i></p>
<p>Print the configuration directory for the personal gatekeeper with the contact string <i>CONTACT</i>.</p>
<p><b>-debug</b></p>
<p>Print additional debugging information when starting a personal gatekeeper. This option is ignored in other modes.</p>
<p><b>-start</b></p>
<p>Start a new personal gatekeeper process.</p>
<p><b>-jmtype </b><b></b><i>LRM</i></p>
<p>Use <i>LRM</i> as the local resource manager interface. If not provided when starting a personal gatekeeper, the job manager will use the default fork LRM.</p>
<p><b>-auditdir </b><b></b><i>AUDIT_DIRECTORY</i></p>
<p>Write audit report files to <i>AUDIT_DIRECTORY</i>. If not provided, the job manager will not write any audit files.</p>
<p><b>-port </b><b></b><i>PORT</i></p>
<p>Listen for gatekeeper TCP/IP connections on the port <i>PORT</i>. If not provided, the gatekeeper will let the operating system choose.</p>
<p><b>-log[=</b><b></b><i>DIRECTORY</i><b>]</b></p>
<p>Write job manager log files to <i>DIRECTORY</i>. If <i>DIRECTORY</i> is omitted, the default of $HOME will be used. If this option is not present, the job manager will not write any log files. will be used. If this option is not present, the job manager will not write any log files.</p>
<p><b>-seg</b></p>
<p>Try to use the SEG mechanism to receive job state change information, instead of polling for these. These require either the system administrator or the user to run an instance of the <b>globus-job-manager-event-generator</b> program for the LRM specified by the <i>-jmtype</i> option.</p>
<p><b>-acctfile </b><b></b><i>ACCOUNTING_FILE</i></p>
<p>Write gatekeeper accounting entries to <i>ACCOUNTING_FILE</i>. If not provided, no accounting records are written.</p> <h2>EXAMPLES</h2>
<p>This example shows the output when starting a new personal gatekeeper which will schedule jobs via the lsf LRM, with debugging enabled.</p>
 <pre>% globus-personal-gatekeeper -start -jmtype lsf</pre>  <pre>verifying setup...
done.
GRAM contact: personal-grid.example.org:57846:/DC=org/DC=example/CN=Joe User</pre> <p>This example shows the output when listing the current active personal gatekeepers.</p>
 <pre>%  globus-personal-gatekeeper -list
personal-grid.example.org:57846:/DC=org/DC=example/CN=Joe User</pre> <p>This example shows the output when querying the configuration directory for the above personal gatekeeper. gatekeepers.</p>
 <pre>%  globus-personal-gatekeeper -directory &quot;personal-grid.example.org:57846:/DC=org/DC=example/CN=Joe User&quot;
/home/juser/.globus/.personal-gatekeeper.personal-grid.example.org.1337</pre>  <pre>%  globus-personal-gatekeeper -kill &quot;personal-grid.example.org:57846:/DC=org/DC=example/CN=Joe User&quot;
killing gatekeeper: &quot;personal-grid.example.org:57846:/DC=org/DC=example/CN=Joe User&quot;</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-globusrun/">globusrun</a>(1), <a href="/docs/linux/man/8-globus-job-manager/">globus-job-manager</a>(8), <a href="/docs/linux/man/8-globus-gatekeeper/">globus-gatekeeper</a>(8)</p> <h2>AUTHOR</h2>
<p>Copyright © 1999-2016 University of Chicago</p>
