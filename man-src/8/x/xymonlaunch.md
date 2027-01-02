---
title: "xymonlaunch(8)"
name: "xymonlaunch"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xymonlaunch/"
description: "xymonlaunch – Master program to launch other Xymon programs"
---

<p>xymonlaunch – Master program to launch other Xymon programs</p>
 <h2>SYNOPSIS</h2>
<pre><code>xymonlaunch [options]</code></pre><h2>DESCRIPTION</h2>
<p><i>xymonlaunch(8)</i> is the main program that controls the execution and scheduling of all of the components in the Xymon system.</p>
<p>xymonlaunch allows the administrator to add, remove or change the set of Xymon applications and extensions without restarting Xymon - xymonlaunch will automatically notice any changes in the set of tasks, and change the scheduling of activities accordingly.</p>
<p>xymonlaunch also allows the administrator to setup specific logfiles for each component of the Xymon system, instead of getting output from all components logged to a single file.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>--env=FILENAME</dt> 
<dd>Loads the environment from FILENAME before starting other tools. The environment defined by FILENAME is the default, it can be overridden by the ENVFILE option in <i>tasks.cfg(5)</i>  </dd> 
<dt>--config=FILENAME</dt> 
<dd>This option defines the file that xymonlaunch scans for tasks it must launch. A description of this file is in <i>tasks.cfg(5)</i> If not specified, files at /etc/tasks.cfg, /etc/xymon/tasks.cfg, and /etc/xymon-client/clientlaunch.cfg are searched for, as well as ~/server/etc/tasks.cfg.  </dd> 
<dt>--log=FILENAME</dt> 
<dd>Defines the logfile where xymonlaunch logs information about failures to launch tasks and other data about the operation of xymonlaunch. Logs from individual tasks are defined in the tasks.cfg file. By default this is logged to stdout.  </dd> 
<dt>--pidfile=FILENAME</dt> 
<dd>Filename which xymonlaunch saves its own process-ID to. Commonly used by automated start/stop scripts.  </dd> 
<dt>--verbose</dt> 
<dd>Logs the launch of all tasks to the logfile. Note that the logfile may become quite large if you enable this.  </dd> 
<dt>--dump</dt> 
<dd>Just dump the contents of the tasks.cfg file after parsing it. Used for debugging.  </dd> 
<dt>--debug</dt> 
<dd>Enable debugging output while running.  </dd> 
<dt>--no-daemon</dt> 
<dd>xymonlaunch normally detaches from the controlling tty and runs as a background task. This option keeps it running in the foreground.  </dd>
</dl> <h2>STARTING TASKS</h2>
<p>xymonlaunch will read the configuration file and start all of the tasks listed there.</p>
<p>If a task completes abnormally (i.e. terminated by a signal or with a non-zero exit status), then xymonlaunch will attempt to restart it 5 times. If it still will not run, then the task is disabled for 10 minutes. This will be logged to the xymonlaunch logfile.</p>
<p>If the configuration file changes, xymonlaunch will re-read it and notice any changes. If a running task was removed from the configuration, then the task is stopped. If a new task was added, it will be started. If the command used for a task changed, or it was given a new environment definition file, or the logfile was changed, then the task is stopped and restarted with the new definition.</p>
 <h2>SEE ALSO</h2>
<p>tasks.cfg(5), xymon(7)</p>
