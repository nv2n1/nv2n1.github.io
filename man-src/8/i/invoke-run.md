---
title: "invoke-run(8)"
name: "invoke-run"
section: "8"
letter: "i"
url: "/docs/linux/man/8-invoke-run/"
description: "invoke-run – runscript interpreter"
---

<p>invoke-run – runscript interpreter</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/bin/env /lib/run/invoke-run</code></pre><h2>DESCRIPTION</h2>
<p>The <b>runit</b> supervision system uses scripts, called <i>runscripts</i> to start and supervise services. By convention, a runscript for a service <i>foo</i> is located at <b>/etc/sv/</b><i>foo</i><b>/run</b> or at <b>/usr/share/runit/sv.current/</b><i>foo</i><b>/run</b> : runscript can be any executable file.</p>
<p>Debhelper addon <i>dh_runit</i> installs the runscript according to this convention.</p>
<p>To use the <b>invoke-run</b> interpreter, the runscript for a service <i>foo</i> must begin with following line:</p>
<dl> 
 
<dd> <pre>#!/usr/bin/env /lib/runit/invoke-run
    </pre> </dd>
</dl>
<p>If a file <b>/.meta/bin</b> is found inside the <i>foo</i> service directory, the path inside the <i>bin</i> file is tested for existence and if not found on the system, the service <i>foo</i> is stopped. The <i>bin</i> file should contain only one line with the full path of the binary that is executed in the runscript.</p>
<p>When <b>invoke-run</b>(8) is run with uid=0, if the init.d script <b>/etc/init.d/</b><i>foo</i> exists, is executable and is not a symlink, it is invoked with the <b>stop</b> argument to gracefully replace the Sysv instance with the runit managed instance .</p>
<p>If the file <b>/etc/runit/verbose</b> exists, the message <b>invoke-run: starting </b><i>foo</i> is printed. After that, the runscript is interpreted with <i>/bin/sh</i> shell and some additional environment variables are set according to the following rules:</p>
<dl> 
 
<dd>If file <b>/etc/sv/</b><i>foo</i><b>/conf</b> or <b>/etc/default/</b><i>foo</i> exists, it is interpreted with <i>/bin/sh</i> and all variable assignment are accessible to runscript; in case both files exist only <b>/etc/sv/</b><i>foo</i><b>/conf</b> is used.</dd> 
 
<dd>If directory <b>/etc/sv/</b><i>foo</i><b>/env</b> exists, variables are set according to rules, documented in <i>envdir</i> section of <b>chpst</b>(8) manual.</dd>
</dl>
<p>If both <b>/etc/sv/</b><i>foo</i><b>/conf</b> or <b>/etc/default/</b><i>foo</i> file and <b>/etc/sv/</b><i>foo</i><b>/env</b> directory define some variable, value from directory takes precedence.</p>
<dl> 
 
<dd>Older versions of invoke-run exported a <b>NAME=</b><i>foo</i> variable and included the <b>/etc/default/runit</b> file; the shell expansion <b>${PWD##*/}</b> can be used in place of <b>NAME</b> inside the run and finish files; <b>/etc/runit/verbose</b> and <b>/etc/runit/debug</b> flags files can be used in place of variables inside <b>/etc/runit/default</b></dd>
</dl> <h2>CGROUPS</h2>
<p>When uid = 0 and a <b>./cgroup</b> subdirectory is found inside the service directory, <b>invoke-run</b> runs <b>runsv-cg</b><i>create</i> to setup cgroups for the service: a <i>/sys/fs/cgroup/runit/&lt;service&gt;</i> service specific cgroup is created and control files inside the <b>./cgroup</b> subdirectory are copied to it. <br/> Only cgroup v2 hierarchy is supported; on platforms where cgroups are not supported or <i>/sys/fs/cgroup</i> is not a mountpoint the cgropup subdirectory has no effect.</p> <h2>USER SERVICES</h2>
<p>When a runscript is run with uid &gt;= 1000 and a home directory in <i>/home/&lt;username&gt;</i> for that user exists, the script is considered a user-service and <b>invoke-run(8)</b> performs the following extra action:</p>
<dl> 
 
<dd>if an env directory is found either in /etc/sv/runsvdir@username/ or in foo/ service directory, it's used to set variables with chpst's envdir; if both directories are found, both are used; when a variable is set in both dirs, the service's directory takes precedence.</dd>
</dl> <h2>HARDENING WITH XCHPST</h2>
<p>When <b>/usr/bin/xchpst</b> exist and a <b>/etc/sv/</b><i>foo</i><b>/xchopts</b> file is found, the <b>XCHPST=&quot;xchpst</b><i>--file</i><b>foo/xchopts&quot;</b> variable is available to the runscript; the xchopts file syntax is documented in <b>xchpst(8)</b><i>.</i></p>
<p>The following example uses xchpst when available, otherwise no hardening is applied:</p>

<pre> $ cat /etc/sv/foo/run
#!/usr/bin/env /lib/runit/invoke-run
exec 2&gt;&amp;1
exec ${XCHPST:-} /usr/sbin/foo
</pre>
<p>the following example uses xchpst when available and runit's chpst as a fallback;</p>

<pre> $ cat /etc/sv/bar/run
#!/usr/bin/env /lib/runit/invoke-run
exec 2&gt;&amp;1
exec exec ${XCHPST:-chpst -ubar} /usr/sbin/bar
</pre>

 <h2>SPECIAL ERROR CODE</h2>
<p>Looking in the <i>foo</i> service log it's possible to see messages in the form of</p>
<dl> 
 
<dd>invoke-run: ERROR [NNN] in foo: reason for the error</dd>
</dl>
<p>These messages don't come from runsv itself but from <b>invoke-run,</b> the run file or the finish file. The purpose of these message is to detail a permanent failure condition that prevents <i>foo</i> service from being up. For each <i>foo</i> service, defined errors and messages are:</p>
<dl> 
 
<dd><b>invoke-run: foo binary not installed</b></dd> 
 
<dd>this happens when the package containing <i>foo</i> binary has been removed, but not purged.</dd> 
 
<dd><b>invoke-run: ERROR -1 in foo: runscript didn't exit normally</b></dd> 
 
<dd>this message comes from the finish file, but the exit code comes from <b>runsv</b>(8) and is documented in its manpage.</dd> 
 
<dd><b>invoke-run: WARNING for foo: disabled by local settings</b></dd> 
 
<dd>Some service specific setting prevent <i>foo</i> from starting; it's likely something in <b>/etc/default/foo</b></dd> 
 
<dd><b>invoke-run: ERROR 162 in foo: configtest or early setup failed</b></dd> 
 
<dd>A configuration file of <i>foo</i> is malformed and the configtest failed; <i>foo</i> log may contain additional info from the test itself. Alternatively the runscript has failed to do some setup that is essential to the <i>foo</i> service.</dd> 
 
<dd><b>invoke-run: ERROR 170 in foo: a runtime hard dependency is missing</b></dd> 
 
<dd>A dependency failed the check and can't be bring up; to know dependencies of <i>foo</i> service look for &quot;sv start&quot; in &quot;run&quot; script.</dd>
</dl> <h2>FINISH FILE AND FINISH-EXEC</h2>
<p>Since version 2.1.2-48 the Debian runit package ships a <b>/lib/runit/finish-exec</b> file that contains code that can be shared across different services. This file can be symlinked inside the service directory, or can be exec'd like in the following example</p>

<pre> $ cat /etc/sv/foo/finish
#!/bin/sh
set -e
exec /lib/runit/finish-exec &quot;$@&quot;
</pre>
<p>Services that need to put specific code into the finish file should do before the line that exec finish-exec. Finish-exec defines special error codes as described in the previous section. If the file <b>/etc/runit/verbose</b> exists, a 'foo stopped' message is printed; if the file <b>/etc/runit/debug</b> exists, run's exit code is also printed. The finish-default shipped by previous runit package is now deprecated and scheduled removal in the near future.</p>
 <h2>SEE ALSO</h2>
<p><b>runsvdir</b>(8), <b>dh_runit</b>(1), <b>chpst</b>(8)</p>
