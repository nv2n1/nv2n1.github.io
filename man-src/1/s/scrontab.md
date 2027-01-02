---
title: "scrontab(1)"
name: "scrontab"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scrontab/"
description: "scrontab – manage Slurm crontab files"
---

<p>scrontab – manage Slurm crontab files</p>
 <h2>SYNOPSIS</h2>
<pre><code>scrontab [-u user] file
scrontab [-u user] [ -e | -l | -r ]</code></pre><h2>DESCRIPTION</h2>
<p><b>scrontab</b> is used to set, edit, and remove a user's Slurm-managed crontab. This file can define a number of recurring batch jobs to run on a scheduled interval.</p>
<p>Lines must be either comments starting with '#', whitespace, valid crontab entries or custom variable settings.</p>
<p>Lines starting with <b>#SCRON</b> allow options to be defined for the single following crontab entry. Options are always reset in between each crontab entry. Options include most of those available to the <b>sbatch</b> command; details are available in the <b>sbatch</b>(1) man page.</p>
<p>Note that jobs are not guaranteed to execute at the preferred time. Jobs will run no more frequently than requested, but are managed by setting the BeginTime field to the next valid iteration, and are then subject to queuing delays. The exact behavior will depend on the local site configuration. Because of this method of implementation, the next job in the series won't be submitted until after the previous job has completed. For example, if you have a monitoring job that is scheduled to run every minute on a busy system, if the job scheduled to start at 08:20:00 isn't able to start until 08:20:30 and it runs for 35 seconds then the job at 08:21:00 will be skipped and the next job will be scheduled for 08:22:00.</p>
<p><b>scrontab</b> uses the same syntax for date and time specifiers as <b>cron</b>. Each line has five fields that have the following meanings:</p>
<p>field allowed values
<br/>
----- --------------
<br/>
minute 0-59
<br/>
hour 0-23
<br/>
day of month 1-31
<br/>
month 1-12 (or name)
<br/>
day of week 0-7 (0 and 7 are Sunday, or use name)</p>

<p>A field can contain an asterisk (*) which means that it's valid for each of the allowed values for the given time period. Ranges are allowed where a range is two numbers with a hyphen between them. The second number must be greater than the first. Lists are allowed, with commas separating the numbers or ranges being separated. Step values can be specified by entering a slash (/), followed by the step value, causing the job to run at the specified interval appropriate for that field.</p>

<p>Custom variables can be defined as within a regular shell script. The `$' character introduces variable expansion. Simple parameter expansion is the only currently accepted expansion variant (i.e. ${parameter} or ${parameter:-word} are not supported). The variable expansion will only occur within <b>scrontab</b> job commands. It is not possible to expand variables in other type of lines (other variable definitions, comments or crontab entries). The expansion will happen before submitting the job, but the variable definitions will remain in the <b>scrontab</b> script. Unlike crontab, the user environment variables are ignored.</p>
 <h2>OPTIONS</h2>
<p>The first form of this command is used to install a new crontab from some named file or standard input if the pseudo-filename ``-'' is given.</p>

<dl> 
<dt><b>-e</b></dt> 
<dd>Edit the crontab. If a crontab does not exist already, a default example (without any defined entries) will be provided in the editor.</dd>
</dl>
<dl> 
<dt><b>-l</b></dt> 
<dd>List the crontab. (Prints directly to stdout.)</dd>
</dl>
<dl> 
<dt><b>-r</b></dt> 
<dd>Remove the crontab. Any currently running crontab-defined jobs will continue to run but will no longer recur. All other crontab-defined jobs will be cancelled.</dd>
</dl>
<dl> 
<dt><b>-u</b> &lt;<i>user</i>&gt;</dt> 
<dd>Edit or view a different user's crontab. Listing is permitted for Operators and Admins. Editing/removal is only permitted for root and the <i>SlurmUser</i> account.</dd>
</dl> <h2>SCRONTAB OPTIONS</h2>
<p><b>scrontab</b> allows you to use shortcuts to specify some common time intervals for the specified script to run. These include the following:</p>

<dl> 
<dt><b>@yearly</b> | <b>@annually</b></dt> 
<dd>Job will become eligible at <i>00:00 Jan 01</i> each year.</dd>
</dl>
<dl> 
<dt><b>@monthly</b></dt> 
<dd>Job will become eligible at <i>00:00</i> on the first day of each month.</dd>
</dl>
<dl> 
<dt><b>@weekly</b></dt> 
<dd>Job will become eligible at <i>00:00 Sunday</i> of each week.</dd>
</dl>
<dl> 
<dt><b>@daily</b> | <b>@midnight</b></dt> 
<dd>Job will become eligible at <i>00:00</i> each day.</dd>
</dl>
<dl> 
<dt><b>@hourly</b></dt> 
<dd>Job will become eligible at the first minute of each hour.</dd>
</dl>
<dl> 
<dt><b>@elevenses</b></dt> 
<dd>Job will become eligible at <i>11:00</i> each day. (This is a non-standard extension.)</dd>
</dl>
<dl> 
<dt><b>@fika</b></dt> 
<dd>Job will become eligible at <i>15:00</i> each day. (This is a non-standard extension.)</dd>
</dl>
<dl> 
<dt><b>@teatime</b></dt> 
<dd>Job will become eligible at <i>16:00</i> each day. (This is a non-standard extension.)</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>VISUAL</b></dt> 
<dd>Used as the interactive editor if set.</dd>
</dl>
<dl> 
<dt><b>EDITOR</b></dt> 
<dd>Used as the interactive editor if set and <b>VISUAL</b> is not defined.</dd>
</dl>
<dl> 
<dt><b>SLURM_CONF</b></dt> 
<dd>The location of the Slurm configuration file.</dd>
</dl>
<dl> 
<dt><b>SLURM_DEBUG_FLAGS</b></dt> 
<dd>Specify debug flags for scrontab to use. See DebugFlags in the <b>slurm.conf</b>(5) man page for a full list of flags. The environment variable takes precedence over the setting in the slurm.conf.</dd>
</dl> <h2>NOTES</h2>
<p><b>scrontab</b> is only available if the <b>ScronParameters=enable</b> option has been enabled in the <b>slurm.conf</b>.</p>
<p><b>scrontab</b> will create a temporary file in the directory set by <b>TMPDIR</b> environment variable. If the variable is not set /tmp is used.</p>
<p>Jobs created with <b>scrontab</b> are assigned a single job id. When cancelled all future runs of the job will also be cancelled. The job definition will be commented out in the users <b>scrontab</b> file.</p>
<p>Using &quot;<b>scontrol requeue</b> &lt;<i>job_id</i>&gt;&quot; will skip the next run of the cron job and reschedule it for the next available time based on the cron expression.</p>
 <h2>EXAMPLES</h2>
<p>To create a job that would run at the beginning of each hour, using the 'high' partition, 'sub1' account and have a walltime of 1 minute, you would add the following to <b>scrontab</b>:</p>
 <pre>DIR=/home/user1
#SCRON -p high
#SCRON -A sub1
#SCRON -t 1:00
@hourly $DIR/date.printer.job</pre> 
<p>To have a job run every Wednesday, every other hour during the work day, each of the first five minutes of the hour and again at the thirty minute mark, you would add the following to <b>scrontab</b>.</p>
 <pre>1-5,30 8-17/2 * * wed $DIR/example.job</pre>  <h2>LIMITATIONS</h2>
<p>The Slurm controller's timezone is what will be used to evaluate each crontab's repetition intervals. User-specific timezones are not supported.</p>
 <h2>COPYING</h2>
<p>Copyright (C) 2020-2022 SchedMD LLC.</p>
<p>This file is part of Slurm, a resource management program. For details, see &lt;https://slurm.schedmd.com/&gt;.</p>
<p>Slurm is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>Slurm is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
 <h2>SEE ALSO</h2>
<p><b>sbatch</b>(1), <b>squeue</b>(1), <b>slurm.conf</b>(5)</p>
