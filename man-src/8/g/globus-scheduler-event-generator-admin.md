---
title: "globus-scheduler-event-generator-admin(8)"
name: "globus-scheduler-event-generator-admin"
section: "8"
letter: "g"
url: "/docs/linux/man/8-globus-scheduler-event-generator-admin/"
description: "globus-scheduler-event-generator-admin – Enable globus-scheduler-event-generator services"
---

<p>globus-scheduler-event-generator-admin – Enable globus-scheduler-event-generator services</p> <h2>SYNOPSIS</h2>
<pre><code>globus-scheduler-event-generator-admin OPTIONS</code></pre><h2>DESCRIPTION</h2>
<p>The <b>globus-scheduler-event-generator-admin</b> program enables or disables the <b>globus-scheduler-event-generator</b> for a particular local resource manager. It can also be used to list available local resource managers.</p> <h2>OPTIONS</h2>
<p><b>-h</b></p>
<p>Display a help message and exit.</p>
<p><b>-e </b><b></b><i>SERVICE</i></p>
<p>Enable the globus-scheduler-event-generator for <i>SERVICE</i>, such as pbs or sge.</p>
<p><b>-d </b><b></b><i>SERVICE</i></p>
<p>Enable the globus-scheduler-event-generator for <i>SERVICE</i>, such as pbs or sge.</p>
<p><b>-n </b><b></b><i>NAME</i></p>
<p>When used with the -l option below, only list services which match <i>NAME</i>.</p>
<p><b>-l</b></p>
<p>List the all the available LRM services and whether they are enabled.</p> <h2>AUTHOR</h2>
<p>Copyright (c) 1999-2014 University of Chicago</p>
