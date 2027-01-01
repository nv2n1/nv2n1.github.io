---
title: "arc-blahp-logger(8)"
name: "arc-blahp-logger"
section: "8"
letter: "a"
url: "/docs/linux/man/8-arc-blahp-logger/"
description: "arc-blahp-logger – ARC authplugin to store BLAH accouting logs about FINISHED jobs"
---

<p>arc-blahp-logger – ARC authplugin to store BLAH accouting logs about FINISHED jobs</p>

 <h2>DESCRIPTION</h2>
<p><b>ARC BLAH logger</b> is an authplugin to store FINISHED jobs information in log files used by BLAH parser. Generated logs can be used by APEL/DGAS client tools to send accounting information.</p>
 <h2>SYNOPSIS</h2>
<pre><code>arc-blahp-logger -I &lt;jobID&gt; -U &lt;user&gt; -P &lt;proxy file&gt; -L &lt;job status file&gt; [-c &lt;ceid prefix&gt;] [-p &lt;log prefix&gt; ] [-d &lt;log level&gt;] [-i]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-I</b> <i>jobID</i></dt> 
<dd>A-REX job identifier</dd> 
<dt><b>-U</b> <i>user</i></dt> 
<dd>local account that own the job files and processes</dd> 
<dt><b>-P</b> <i>user proxy</i></dt> 
<dd>path to user proxy certificate file to get VOMS membership info</dd> 
<dt><b>-L</b> <i>job status file</i></dt> 
<dd>A-REX jobstatus .local file containint more info about job (like LRMS id)</dd> 
<dt><b>-c</b> <i>ceid prefix</i></dt> 
<dd>prefix to generate CE ID in accordance to GLUE1.3 publishing</dd> 
<dt><b>-p</b> <i>log prefix</i></dt> 
<dd>logs location and filename prefix. Default is <b>/var/log/arc/accounting/blahp.log</b></dd> 
<dt><b>-d</b> <i>loglevel</i></dt> 
<dd>logging level from 0(ERROR) to 5(DEBUG)</dd> 
<dt><b>-i</b></dt> 
<dd>Ignore failed jobs. Default is to publish them.  </dd>
</dl> <h2>ENABLING PLUGIN IN A-REX CONFIGURATION</h2>
<p>You need to add BLAH logger plugin as a handler for FINISHED state, e.g.:</p>
<p><b>authplugin=&quot;FINISHED timeout=10,onfailure=pass /usr/libexec/arc/arc-blahp-logger -I %I -U %u -L %C/job.%I.local -P %C/job.%I.proxy&quot;</b></p>
 <h2>CONFIGURATION</h2>
<p>There are no particular plugin configuration except passing correct options.</p>
<p>By default BLAH log is written to <b>/var/log/arc/accounting/blahp.log-YYYYMMDD.</b> The log prefix (without <b>-YYYYMMDD</b>) can be redefined with optional <b>-p</b> option.</p>
<p>CE ID is generated automatically and has a format <b>host.fqdn:2811/nordugrid-torque-queue</b> in accordance to GLUE1.3 publishing. Queue is added in runtime anyway, but prefix can be redefined with <b>-c</b> option. This option should be added in case of LRMS.</p>
<p>To debug logger execution you can add <b>-d 5</b> option and see all ARC logger output from all subsystems used.</p>
 <h2>AUTHOR</h2>
<p>Andrii Salnikov &lt;manf at grid dot org dot ua&gt;</p>
