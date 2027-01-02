---
title: "oarnodecheckquery(8)"
name: "oarnodecheckquery"
section: "8"
letter: "o"
url: "/docs/linux/man/8-oarnodecheckquery/"
description: "oarnodecheck – OAR node health check mechanism"
---

<p>oarnodecheck – OAR node health check mechanism</p> <h2>SYNOPSIS</h2>
<p>oarnodecheckrun</p><p>oarnodecheckquery</p><p>oarnodechecklist</p><h2>DESCRIPTION</h2>
<p>oarnodecheck is composed of 3 commands:</p>
<dl> 
<dt><i>oarnodecheckrun</i></dt> 
<dd><i>oarnodecheckrun</i> must be run as root by cron or a systemd timer (on an hourly basis for instance) to execute all check scripts in the <i>//etc/oar/check.d/</i> directory. <p>The <i>%%OARCONFDIR/check.d/</i> directory contains admin defined scripts, which perform checks with regard to possible node health problems.</p> <p>If and only if a problem is detected, a check-log file is to be created by the check script in the check-log directory. The check script must use the <i>CHECKLOGFILE</i> environment variable, which provide the pathname to the check-log to eventually create.</p> <p>If the OAR cpuset mechanism is enabled, <i>oarnodecheckrun</i> does not launch checks when jobs are running on the node. A stamp file is created or updated when the scripts are actually run.</p> </dd> 
<dt><i>oarnodecheckquery</i></dt> 
<dd><i>oarnodecheckquery</i> is meant to be called by the OAR ping checker, to report the node health status. <p>It can be configured so in the <i>/etc/oar/oar.conf</i> file of the OAR server:</p>  <pre>    PINGCHECKER_TAKTUK_ARG_COMMAND=&quot;-t 3 broadcast exec [ /usr/bin/oarnodecheckquery ]
    </pre> <p>The OAR node health status is reported bad as soon as a check-log file exists in the check-log directory: <i>/var/lib/oar/checklogs/</i>.</p> <p><i>oarnodecheckquery</i> checks for the existence and modification date of the <i>oarnodecheckrun</i> stamp file. If non-existent or older than one hour, <i>oarnodecheckrun</i> is run. Then, finally, <i>oarnodecheckquery</i> reports an error if any check-log exists in the check-log directory.</p> <p>Since <i>oarnodecheckquery</i> may run the check scripts, the OAR ping checker timeout must be tuned accordingly in the OAR server configuration.</p> </dd> 
<dt><i>oarnodechecklist</i></dt> 
<dd><i>oarnodechecklist</i> lists the current recorded check-logs.</dd>
</dl> <h2>EXAMPLE OF CHECK SCRIPT</h2>
<p>The following is an example of check script to place in the check scripts directory: <i>/etc/oar/check.d</i></p>

<pre>    #!/bin/bash
    ###############################################################################
    # Perform a check and report to CHECKLOGFILE
    # WARNING:
    # The CHECKLOGFILE file must not be created unless the check really unveiled
    # a problem.
    
    # Print to stderr if CHECKLOGFILE is not defined yet (e.g. as the script is
    # not called from oarnodecheckcron the CHECKLOGFILE environment variable is
    # not defined)
    [ -n &quot;$CHECKLOGFILE&quot; ] || CHECKLOGFILE=/dev/stderr
    
    ###############################################################################
    # YOUR CHECK SCRIPT GOES BELOW
    
    # Example of check
    [ -d /var/lib/oar ] || echo &quot;OAR runtime directory (/var/lib/oar) does not exist)&quot; &gt; $CHECKLOGFILE
</pre> <h2>COPYRIGHTS</h2>
<pre> Copyright 2003-2025 Laboratoire d'Informatique de Grenoble (http://www.liglab.fr). This software is licensed under the GNU General Public License Version 2 or above. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
</pre>
