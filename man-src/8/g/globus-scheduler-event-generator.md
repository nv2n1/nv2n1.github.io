---
title: "globus-scheduler-event-generator(8)"
name: "globus-scheduler-event-generator"
section: "8"
letter: "g"
url: "/docs/linux/man/8-globus-scheduler-event-generator/"
description: "globus-scheduler-event-generator – Process job state change events"
---

<p>globus-scheduler-event-generator – Process job state change events</p> <h2>SYNOPSIS</h2>
<p>globus-scheduler-event-generator -h</p><p>globus-scheduler-event-generator -s LRM_NAME [OPTIONS]</p><h2>DESCRIPTION</h2>
<p>The <b>globus-scheduler-event-generator</b> (SEG) is a program which uses local resource manager-specific monitoring modules to generate job state change events. At the SEG level, the state change events correspond to changes in any jobs which are managed by the scheduler, even if they do not correspond to jobs initiated by the GRAM5 Service. These state change events are propagated to the Job State Monitor.</p>
<p>Depending on scheduler-specific requirements, the SEG may need to run with privileges to enable it to obtain scheduler event notifications. As such, one SEG runs per scheduler resource. For example, on a host which provides access to both PBS and fork jobs, two SEGs, running at (potentially) different privilege levels will be running.</p>
<p>When executed, the SEG is able to start issuing events from some time in the past. The SEG will, in general, not require any persistent state between invocations. One SEG instance exists for any particular scheduled resource instance (one for all homogeneous PBS queues, one for all fork jobs, etc).</p>
<p>The SEG is implemented in an executable called the <b>globus-scheduler-event-generator</b>, located in the Grid Community Toolkit’s sbin directory.</p>
<p>When begun, it loads the LRM-specific module based on the <i>LRM_NAME</i> parameter, and then defers to it for most functionality. When it detects an error writing to stdout or reading stdin, it terminates. The LRM-specific code uses the SEG API to emit events to the GRAM5 service.</p> <h2>OPTIONS</h2>
<p><b>-h</b></p>
<p>Display a help message and exit.</p>
<p><b>-s </b><b></b><i>LRM_NAME</i></p>
<p>Load the LRM-specific module for <i>LRM_NAME</i>. This is translated to loading the dynamic library libglobus_seg_’LRM_NAME'.</p>
<p><b>-t </b><b></b><i>TIMESTAMP</i></p>
<p>Process events starting at <i>TIMESTAMP</i>. This is the only way to get the globus-scheduler-event-generator to process events that occur before the process begins. If not specified, it will generate events from the current timestamp only.</p>
<p><b>-d </b><b></b><i>DIRECTORY</i></p>
<p>Write job state change events to files in <i>DIRECTORY</i>, named by the day that the event occurred (DIRECTORY/YYYYMMDD); if not specified, the events will be written to standard output.</p>
<p><b>-b</b></p>
<p>Run in the background. This only works if the <b>-d</b> option above is used.</p>
<p><b>-p </b><b></b><i>PIDFILE</i></p>
<p>Write the process id of the globus-scheduler-event-generator to <i>PIDFILE</i>.</p> <h2>AUTHOR</h2>
<p>Copyright (c) 1999-2014 University of Chicago</p>
