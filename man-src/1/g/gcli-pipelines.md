---
title: "gcli-pipelines(1)"
name: "gcli-pipelines"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gcli-pipelines/"
description: "gcli pipelines – Inspect and manage CI Services"
---

<p><code>gcli pipelines</code> – Inspect and manage CI Services</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gcli pipelines</code></td> <td>[<var>forge-path</var>] [<code>-n</code> <var>n</var>] [<code>-o</code> <var>owner</var> <code>-r</code> <var>repo</var>] [<code>-a</code>]</td> </tr>
</table><table> <tr> <td><code>gcli pipelines</code></td> <td>[<var>forge-path</var>] <code>-p</code> <var>pipeline-id</var> [<code>-o</code> <var>owner</var> <code>-r</code> <var>repo</var>] <var>pipeline-actions...</var></td> </tr>
</table><table> <tr> <td><code>gcli pipelines</code></td> <td><code>-j</code> <var>job-id</var> [<code>-o</code> <var>owner</var> <code>-r</code> <var>repo</var>] <var>job-actions...</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>gcli pipelines</code> is used to display data about the Continuous Integration (CI) service of git forges. You can list pipelines of a given repository, list jobs in a given pipeline or perform actions such as restarting jobs or fetching their logs.</p>
<p>If you have set ‘restrict-pipelines-to-branch’ in the ‘defaults’ section of your gcli(5) config file, <code>gcli pipelines</code> will only list pipelines for the currently checked out branch unless the <code>-a</code> flag has been specified.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-o</code>, <code>--owner</code> <var>owner</var></dt> 
<dd>Operate on the repository of the given owner. This option can only be used in combination with <code>-r</code>.</dd> 
<dt><code>-r</code>, <code>--repo</code> <var>repo</var></dt> 
<dd>Operate on the given repository. This option can only be used in combination with <code>-o</code>.</dd> 
<dt><code>-n</code>, <code>--count</code> <var>n</var></dt> 
<dd>Fetch at least <var>n</var> items. Setting <var>n</var> to -1 will fetch all items. Default: 30. Note that on large repositories fetching all items can take a considerable amount of time and may result in rate limiting by the GitLab API.</dd> 
<dt><code>-p</code>, <code>--pipeline</code> <var>pipeline-id</var></dt> 
<dd>Execute the given actions for the specified <var>pipeline-id</var>.</dd> 
<dt><code>-j</code>, <code>--job</code> <var>job</var></dt> 
<dd>execute the given <var>actions</var> for the specified <var>job</var>.</dd> 
<dt><code>-a</code>, <code>--all</code></dt> 
<dd>Do not restrict the pipelines list to pipelines running on the current branch. This option only applies if you have enabled ‘restrict-pipelines-to-branch’ inside the ‘defaults’ section of gcli(5).</dd>
</dl> <h2>ACTIONS</h2>
<p><var>job-actions...</var> may be one or more of the following:</p>
<dl> 
<dt><code>log</code></dt> 
<dd>Dump the log of the job.</dd> 
<dt><code>status</code></dt> 
<dd>Print a short summary of the job.</dd> 
<dt><code>cancel</code></dt> 
<dd>Cancel the job.</dd> 
<dt><code>retry</code></dt> 
<dd>Retry the job.</dd> 
<dt><code>artifacts</code> [<code>-o</code> <var>outfile</var>]</dt> 
<dd>Download the artifacts archive as a zip to disk. The default output file is artifacts.zip but it can be overridden by using the <code>-o</code> flag.</dd>
</dl>
<p><var>pipeline-actions...</var> may be one or more of the following:</p>
<dl> 
<dt><code>all</code></dt> 
<dd>Print a summary with all information about the pipeline.</dd> 
<dt><code>status</code></dt> 
<dd>Print a short status summary of the pipeline.</dd> 
<dt><code>jobs</code></dt> 
<dd>Print a list of jobs running in the pipeline.</dd> 
<dt><code>children</code></dt> 
<dd>Print a list of child pipelines triggered by this pipeline.</dd> 
<dt><code>open</code></dt> 
<dd>Opens the pipeline in a web browser.</dd> 
<dt><code>monitor</code> [<code>-d</code> <var>secs</var>]</dt> 
<dd>Continuously monitor the jobs of this pipeline. This presents a view of the <code>jobs</code> list that is refreshed live. The action exits once the pipeline has completed. <p>This action requires an <a href="/docs/linux/man/1-xterm/">xterm</a>(1) compatible terminal emulator because control characters are printed to stdout.</p> <p>The refresh interval can be configured via the “monitor-delay” option in the “defaults” section of the gcli(5) config file. Alternatively you can override the delay by passing it via the <code>-d</code> flag. The command line flag takes prescendence over the config file.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<p>Print a list of the last 30 pipelines in the current project:</p> <pre>$ gcli pipelines</pre> <p>When ‘restrict-pipelines-to-branch’ is set and you are on the ‘foobar’ branch which is up-to-date with ‘origin/foobar’ then <code>gcli pipelines</code> will give you all pipelines that ran on the ‘foobar’ branch.</p>
<p>Print a summary of pipeline 420:</p> <pre>$ gcli pipelines -p 420 all</pre> <p>List only jobs of pipeline #3316:</p> <pre>$ gcli pipelines -p3316 jobs</pre> <p>Dump the log of Job #423141 in herrhotzenplotz/gcli:</p> <pre>$ gcli pipelines -o herrhotzenplotz -r gcli -j 423141 log</pre> <p>List pipelines in herrhotzenplotz/gcli using the forge path shorthand:</p> <pre>$ gcli pipelines gl:herrhotzenplotz/gcli</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git/">git</a>(1), gcli(1)</p> <h2>AUTHORS</h2>
<p>Nico Sonack aka. herrhotzenplotz &lt;<a href="mailto:nsonack@herrhotzenplotz.de">nsonack@herrhotzenplotz.de</a>&gt; and contributors.</p> <h2>BUGS</h2>
<ul> <li>The interface has been modelled after the GitLab CI service. GitHub behaves differently in some cases.</li> <li>The command <code>gcli pipelines -a</code> only fetches checks for the HEAD ref on GitHub.</li>
</ul>
<p>Please report bugs via E-Mail to <a href="mailto:https://lists.sr.ht/~herrhotzenplotz/gcli-discuss">https://lists.sr.ht/~herrhotzenplotz/gcli-discuss</a>.</p>
<p>Alternatively you can report them on any of the forges linked at <a href="https://sr.ht/~herrhotzenplotz/gcli">https://sr.ht/~herrhotzenplotz/gcli</a>. However, the preferred and quickest method is to use the mailing list.</p>
