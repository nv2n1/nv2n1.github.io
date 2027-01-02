---
title: "datalad(1)"
name: "datalad"
section: "1"
letter: "d"
url: "/docs/linux/man/1-datalad/"
description: "datalad – comprehensive data management solution"
---

<p><b>datalad</b> - comprehensive data management solution</p> <h2>SYNOPSIS</h2>
<pre><code>datalad [-c (:name|name=value)] [-C PATH] [--cmd] [-l LEVEL] [--on-failure {ignore,continue,stop}] [--report-status {success,failure,ok,notneeded,impossible,error}] [--report-type {dataset,file}] [-f {generic,json,json_pp,tailored,disabled,'&lt;template&gt;'}] [--dbg] [--idbg] [--version] COMMAND ...</code></pre><h2>DESCRIPTION</h2>
<p>DataLad provides a unified data distribution system built on the Git and Git-annex. DataLad command line tools allow to manipulate (obtain, create, update, publish, etc.) datasets and provide a comprehensive toolbox for joint management of data and code. Compared to Git/annex it primarily extends their functionality to transparently and simultaneously work with multiple inter-related repositories.</p> <h2>OPTIONS</h2>
<dl> 
<dt>{create-sibling-github, create-sibling-gitlab, create-sibling-gogs, create-sibling-gin, create-sibling-gitea, create-sibling-ria, create-sibling, siblings, update, subdatasets, drop, remove, addurls, copy-file, download-url, foreach-dataset, install, rerun, run-procedure, create, save, status, clone, get, push, run, diff, configuration, wtf, clean, add-archive-content, add-readme, export-archive, export-archive-ora, export-to-figshare, no-annex, check-dates, unlock, uninstall, create-test-dataset, sshrun, shell-completion}</dt> 
 
<dt><b>-c</b> (:name|name=value)</dt> 
<dd>specify configuration setting overrides. They override any configuration read from a file. A configuration can also be unset temporarily by prefixing its name with a colon (':'), e.g. ':user.name'. Overrides specified here may be overridden themselves by configuration settings declared as environment variables.</dd> 
<dt><b>-C</b> PATH</dt> 
<dd>run as if datalad was started in &lt;path&gt; instead of the current working directory. When multiple -C options are given, each subsequent non-absolute -C &lt;path&gt; is interpreted relative to the preceding -C &lt;path&gt;. This option affects the interpretations of the path names in that they are made relative to the working directory caused by the -C option</dd> 
<dt><b>--cmd</b></dt> 
<dd>syntactical helper that can be used to end the list of global command line options before the subcommand label. Options taking an arbitrary number of arguments may require to be followed by a single --cmd in order to enable identification of the subcommand.</dd> 
<dt><b>-l</b> LEVEL, <b>--log-level</b> LEVEL</dt> 
<dd>set logging verbosity level. Choose among critical, error, warning, info, debug. Also you can specify an integer &lt;10 to provide even more debugging information</dd> 
<dt><b>--on-failure</b> {ignore, continue, stop}</dt> 
<dd>when an operation fails: 'ignore' and continue with remaining operations, the error is logged but does not lead to a non-zero exit code of the command; 'continue' works like 'ignore', but an error causes a non-zero exit code; 'stop' halts on first failure and yields non-zero exit code. A failure is any result with status 'impossible' or 'error'. [Default: 'continue', but individual commands may define an alternative default]</dd> 
<dt><b>--report-status</b> {success, failure, ok, notneeded, impossible, error}</dt> 
<dd>constrain command result report to records matching the given status. 'success' is a synonym for 'ok' OR 'notneeded', 'failure' stands for 'impossible' OR 'error'.</dd> 
<dt><b>--report-type</b> {dataset, file}</dt> 
<dd>constrain command result report to records matching the given type. Can be given more than once to match multiple types.</dd> 
<dt><b>-f</b> {generic, json, json_pp, tailored, disabled,'&lt;template&gt;'}, <b>--output-format</b> {generic, json, json_pp, tailored, disabled,'&lt;template&gt;'}</dt> 
<dd>select rendering mode command results. 'tailored' enables a command-specific rendering style that is typically tailored to human consumption, if there is one for a specific command, or otherwise falls back on the the 'generic' result renderer; 'generic' renders each result in one line with key info like action, status, path, and an optional message); 'json' a complete JSON line serialization of the full result record; 'json_pp' like 'json', but pretty-printed spanning multiple lines; 'disabled' turns off result rendering entirely; '&lt;template&gt;' reports any value(s) of any result properties in any format indicated by the template (e.g. '{path}', compare with JSON output for all key-value choices). The template syntax follows the Python &quot;format() language&quot;. It is possible to report individual dictionary values, e.g. '{metadata[name]}'. If a 2nd-level key contains a colon, e.g. 'music:Genre', ':' must be substituted by '#' in the template, like so: '{metadata[music#Genre]}'. [Default: 'tailored']</dd> 
<dt><b>--dbg</b></dt> 
<dd>enter Python debugger for an uncaught exception</dd> 
<dt><b>--idbg</b></dt> 
<dd>enter IPython debugger for an uncaught exception</dd> 
<dt><b>--version</b></dt> 
<dd>show the module and its version which provides the command</dd>
</dl> <h2>AUTHORS</h2><p> datalad is developed by The DataLad Team and Contributors &lt;team@datalad.org&gt;.</p>
