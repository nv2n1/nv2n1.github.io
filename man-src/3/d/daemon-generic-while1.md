---
title: "Daemon::Generic::While1(3)"
name: "daemon-generic-while1"
section: "3"
letter: "d"
url: "/docs/linux/man/3-daemon-generic-while1/"
description: "Daemon::Generic::While1 – This is a slight variation on Daemon::Generic: a default \"gd_run()\" provided."
---

<pre> Daemon::Generic::While1 - Daemon framework with default while(1) loop
</pre> <h2>SYNOPSIS</h2>
<pre><code> @ISA = qw(Daemon::Generic::While1);
 sub gd_run_body {
        # stuff
 }</code></pre><h2>DESCRIPTION</h2>
<p>This is a slight variation on Daemon::Generic: a default &quot;gd_run()&quot; provided. It has a <b>while</b>(1) loop that calls &quot;gd_run_body()&quot; over and over. It checks for reconifg and and terminate events and only actions them between calls to &quot;gd_run_body()&quot;.</p>
<p>Terminate events will be forced through after $Daemon::Generic::force_quit_delay seconds if &quot;gd_run_body()&quot; doesn't return quickly enough.</p> <h2>SUBCLASS METHODS REQUIRD</h2>
<p>The following method is required to be overridden to subclass Daemon::Generic::While1:</p>
<dl> 
<dt><b>gd_run_body()</b></dt> 
<dd>This method will be called over and over. This method should include a call to <a href="/docs/linux/man/1-sleep/">sleep</a>(1) (or a bit more). Reconfig events will not interrupt it. Quit events will only interrupt it after 15 seconds.</dd>
</dl> <h2>ADDITIONAL METHODS</h2>
<p>The following additional methods are available for your use (as compared to Daemon::Generic):</p>
<dl> 
<dt>gd_sleep($period)</dt> 
<dd>This will sleep for $period seconds but in one-second intervals so that if a SIGINT or SIGHUP arrives the sleep period can end more quickly. <p>Using this makes it safe for &quot;gd_run_body()&quot; to sleep for longer than $Daemon::Generic::force_quit_delay seconds at a time.</p> </dd>
</dl> <h2>ADDITIONAL MEMBER DATA</h2>
<p>The following additional bits of member data are defined:</p>
<dl> 
<dt>gd_sigint</dt> 
<dd>The time at which an (unprocessed) SIGINT was received.</dd> 
<dt>gd_sighup</dt> 
<dd>The time at which an (unprocessed) SIGHUP was received.</dd>
</dl> <h2>LICENSE</h2>
<p>Copyright (C) 2006-2010 David Muir Sharnoff &lt;muir@idiom.com&gt;. Copyright (C) 2011 Google, Inc. This module may be used and distributed on the same terms as Perl itself.</p>
