---
title: "autosuspend(1)"
name: "autosuspend"
section: "1"
letter: "a"
url: "/docs/linux/man/1-autosuspend/"
description: "autosuspend – autosuspend Documentation"
---

<p>autosuspend – autosuspend Documentation</p> <h2>SYNOPSIS</h2>
<pre><code>autosuspend [options] daemon|version [subcommand options]</code></pre><h2>DESCRIPTION</h2>
<p><b>autosuspend</b> is a daemon that periodically suspends a system on inactivity and wakes it up again automatically in case it is needed. For this purpose, <b>autosuspend</b> periodically iterates a number of user-configurable activity checks, which indicate whether an activity on the host is currently present that should prevent the host from suspending. In case one of the checks indicates such activity, no action is taken and periodic checking continues. Otherwise, in case no activity can be detected, this state needs to be present for a specified amount of time before the host is suspended by <b>autosuspend</b>. In addition to the activity checks, wake up checks are used to determine planned future activities of the system (for instance, a TV recording or a periodic backup). In case such activities are known before suspending, <b>autosuspend</b> triggers a command to wake up the system automatically before the soonest activity.</p>
<p>If not specified via a command line argument, <b>autosuspend</b> looks for a default configuration at <b>/etc/autosuspend.conf</b>. <b>autosuspend.conf(5)</b> describes the configuration file, the available checks, and their configuration options.</p> <h2>OPTIONS</h2> <h3>Command line options</h3>
<p>General syntax:</p> <p><b>autosuspend</b> [<i>options</i>] <b>daemon|version</b> [<i>subcommand options</i>]</p><h3>General options</h3> <dl> 
<dt><b>-h, --help</b></dt> 
<dd>Displays an online help.</dd>
</dl><dl> 
<dt><b>-c FILE, --config FILE</b></dt> 
<dd>Specifies an alternate config file to use instead of the default on at <b>/etc/autosuspend.conf</b>.</dd>
</dl><dl> 
<dt><b>-l FILE, --logging FILE</b></dt> 
<dd>Configure the logging system with the provided logging file. This file needs to follow the conventions for Python logging files &lt;/usr/share/doc/python3-doc/html/library/logging.config.html#logging-config-fileformat&gt;.</dd>
</dl><dl> 
<dt><b>-d</b></dt> 
<dd>Configure full debug logging in the command line. Mutually exclusive to <b>autosuspend -l</b>.</dd>
</dl><h3>Subcommand <b>daemon</b></h3>
<p>Starts the continuously running daemon.</p> <dl> 
<dt><b>-a, --allchecks</b></dt> 
<dd>Usually, <b>autosuspend</b> stops checks in each iteration as soon as the first matching check indicates system activity. If this flag is set, all subsequent checks are still executed. Useful mostly for debugging purposes.</dd>
</dl><dl> 
<dt><b>-r SECONDS, --runfor SECONDS</b></dt> 
<dd>If specified, do not run endlessly. Instead, operate only for the specified amount of seconds, then exit. Useful mostly for debugging purposes.</dd>
</dl><h3>Subcommand <b>version</b></h3>
<p>Outputs the currently installed version of <b>autosuspend</b> to stdout.</p>
<p>No options</p> <h2>BUGS</h2>
<p>Please report bugs at the project repository at &lt;https://github.com/languitar/autosuspend&gt;.</p> <h2>SEE ALSO</h2>
<p><b>autosuspend.conf(5)</b>, online documentation including FAQs at &lt;https://autosuspend.readthedocs.io/&gt;</p> <h2>Author</h2>
<p>Johannes Wienke</p> <h2>Copyright</h2>
<p>2017, Johannes Wienke</p>
