---
title: "lamssi(7)"
name: "lamssi"
section: "7"
letter: "l"
url: "/docs/linux/man/7-lamssi/"
description: "lamssi – introduction to LAM System Services Interface (SSI)"
---

<p>lamssi – introduction to LAM System Services Interface (SSI)</p> <h2>DESCRIPTION</h2>
<p>The SSI in LAM/MPI is used to select one (or more) system services interfaces at run-time.</p> <h2>OVERVIEW</h2>
<p>LAM SSI instances are uniquely described in terms of &quot;kinds&quot; (also referred to as &quot;types&quot;) and &quot;modules&quot;.</p>
<p>The &quot;kind&quot; refers to which set of system services the SSI instance will apply to. For example, LAM currently has several kinds: &quot;boot&quot;, &quot;coll&quot;, &quot;cr&quot; and &quot;rpi&quot;. The &quot;module&quot; refers to a specific SSI instance of a given kind. Each kind has o</p>
<p>boot modules are used to start the LAM run-time environment (i.e., they provide the back-end functionality to <i>lamboot</i>(1)). boot modules are discussed further in the lamssi_boot(7) man page.</p>
<p>coll modules provide back-end algorithms and functionality for the MPI collective communications. coll modules are described in lamssi_coll(7).</p>
<p>cr modules provide checkpoint/restart functionality for MPI jobs. See lamssi_cr(7) for details.</p>
<p>rpi modules provide back-end functionality for MPI point-to-point communications. rpi modules are detailed in lamssi_rpi(7).</p> <h2>VERBOSE OPERATION</h2>
<p>The user can force SSI modules to be verbose by setting the <i>LAM_SSI_ssi_verbose</i> environment variable before invoking <i>mpirun</i>, or by using the <i>-ssi</i> command line switch to <i>mpirun</i>. For example:</p>
<dl> 
<dt>mpirun -ssi ssi_verbose 1 C foo</dt> 
<dd>Tell the SSI modules to be verbose, and default to sending their output to stderr.</dd>
</dl>
<p>The <i>ssi_verbose</i> kind is a &quot;pseudo-kind&quot; in that it is used to pass parameters to the main SSI meta-glue itself -- not to any particular kind. It can take many different parameters to format where and how the verbose output will be sent (note that at least one parameter must be specified, even if it is an invalid parameter). Any combination of the following parameters may follow the <i>ssi_verbose</i> kind (separated by commas):</p>
<dl> 
<dt>syslog</dt> 
<dd>Send the verbose output to the syslog.</dd> 
<dt>syslogpri:&lt;priority&gt;</dt> 
<dd>Set the syslog output priority to &lt;priority&gt;. Using this paramter implies the <i>syslog</i> parameter. The default priority is <i>info</i> (LOG_INFO). Valid &lt;priority&gt; values are: <i>notice</i> (LOG_NOTICE), <i>info</i>, and <i>debug</i> (LOG_DEBUG).</dd> 
<dt>syslogid:&lt;id&gt;</dt> 
<dd>Use the ID &lt;id&gt; for the syslog prefix.</dd> 
<dt>stdout</dt> 
<dd>Send the verbose output to stdout.</dd> 
<dt>stderr</dt> 
<dd>Send the verbose output to stderr.</dd> 
<dt>file[:&lt;filename&gt;]</dt> 
<dd>Send the verbose output to a file in the LAM per-user, per-node meta information directory (usually located in /tmp). If &lt;filename&gt; is specified, send the output to the file named lam-&lt;filename&gt;. If &lt;filename&gt; is not specified, send the output to the file named lam-ssi.txt.</dd> 
<dt>fileappend</dt> 
<dd>Append to the file when sending the verbose output (create the file if it does not exist). If this parameter is not given, if the file already exists, it will be overwritten. Using this parameter implies the <i>file</i> parameter.</dd> 
<dt>level:vlevel</dt> 
<dd>Indicate the specific verbosity level to be used. Although the specific meaning of the verbosity level is left up to individual SSI modules, generally negative numbers mean no verbose messages, 0 means a minimal set of messages, and positive numbers mean more messages (the greater the positive number, the more output messages will be generated). If left unspecified any any other <i>ssi_verbose</i> parameters are specified, the default level of 0 is used.</dd>
</dl>
<p>If multiple parameters are passed in <i>ssi_verbose</i>, the output will be directed as implied by all the parameters. If no valid parameters are passed (e.g., a single invalid parameter is passed), then output will be directed to stderr by default.</p>
<p>Also note that as with all SSI parameters, all of these values may be passed by setting the environment variable <i>LAM_SSI_ssi_verbose</i> before invoking <i>mpirun</i>. However, parameters passed through &quot;-ssi ssi_verbose&quot; will take precedence over environment variables.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>mpirun -ssi ssi_verbose 1 C foo</dt> 
<dd>Since no valid parameters were passed, the verbose output will be sent to stderr.</dd> 
<dt>mpirun -ssi ssi_verbose file:output.txt,syslogpri:notice C foo</dt> 
<dd>Send the verbose output to both the file lam-output.txt in the LAM user meta directory as well as to the syslog with a priority of LOG_NOTICE.</dd>
</dl> <h2>SEE ALSO</h2>
<p>lamssi_boot(7), lamssi_coll(7), lamssi_cr(7), lamssi_rpi(7), <a href="/docs/linux/man/1-mpirun/">mpirun</a>(1), lamboot(1), recon(1), lamwipe(1), LAM User's Guide</p>
