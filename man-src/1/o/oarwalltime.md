---
title: "oarwalltime(1)"
name: "oarwalltime"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oarwalltime/"
description: "oarwalltime – query or request a change of the walltime of a job handled by the OAR batch scheduler."
---

<p>oarwalltime – query or request a change of the walltime of a job handled by the OAR batch scheduler.</p> <h2>SYNOPSIS</h2>
<pre><code>oarwalltime [options] &lt;job_id&gt; [&lt;[+/-]new walltime&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>This command manages requests to change the walltime of a job.</p>
<p>If no <i>new walltime</i> is given, the command shows the current walltime change status for the job.</p>
<p>If a <i>new walltime</i> is given, the command requests a change of the walltime of the job, or update a previous request.</p>
<p>The <i>new walltime</i> is to be passed in the format [+-]h:m:s. If no sign is used, The value is a new walltime absolute value (like passed to oarsub). If prefixed by +, the request is an increase of the walltime by the passed value. If prefixed by -, it is a decrease request. A walltime change request that has not been yet accepted by the scheduler can be cancelled by passing the '+0' value.</p>
<p>Walltime changes can only be requested for a running job.</p>
<p>There is no warranty that walltime can be increased, since it depends on the resources availability (next jobs).</p>
<p>Once a request is registered, it will by handled during the next pass of scheduling and granted if it fits with other jobs.</p>
<p>As per configuration:</p>
<ul> <li>the walltime change functionality may be disabled in your installation, and if not there is a maximum to the possible walltime increase</li> <li>a walltime increase request may only be applied some time before the predicted end of the job. That apply time may be computed as a percentage of the walltime of the job</li> <li>a walltime increase may happen incrementally, so that other scheduled jobs get more priority. That increment may be computed as a percentage of the walltime of the job</li> <li>the functionality may be configured differently from one queue to another.</li>
</ul>
<p><i>Read your site's documentation or ask your administrator to know the configured settings.</i></p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--force</b></dt> 
<dd>Request walltime increase to be trialed or applied immediately regardless of any otherwise configured delay.</dd> 
<dt><b>--whole</b></dt> 
<dd>Request walltime increase to be trialed or applied wholly at once, or not applied otherwise.</dd> 
<dt><b>--delay-next-jobs</b></dt> 
<dd>Request walltime increase to possibly delay next batch jobs (but not advance reservations), if required to fit in the resources allocation. Warning: this implies delaying any other batch jobs, including the ones from other users. Using this option may be prohibited.</dd> 
<dt><b>--timeout</b></dt> 
<dd>Specify a timeout (in seconds) after which the walltime change request will be aborted if not already accepted by the scheduler. By default, there is no timeout unless a default timeout is set by the administrator.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Print help command message.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Print OAR version.</dd>
</dl> <h2>NOTES</h2>
<p>All changes are logged. Changes using the force or delay-next-jobs options are accounted.</p>
<p><i>Please mind the walltime of the job and do not rely too much on that functionality.</i></p>
<p>The shell environment variables of the job are not updated (OAR_JOB_WALLTIME, OAR_JOB_WALLTIME_SECONDS).</p>
<p>Walltime change events for a job are listed in the <i>oarstat</i> output.</p> <h2>SEE ALSO</h2>
<p><b>oarstat</b>(1), <b>oarsub</b>(1), <b>oardel</b>(1)</p> <h2>COPYRIGHTS</h2>
<pre> Copyright 2003-2017 Laboratoire d'Informatique de Grenoble (http://www.liglab.fr). This software is licensed under the GNU General Public License Version 2 or above. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
</pre>
