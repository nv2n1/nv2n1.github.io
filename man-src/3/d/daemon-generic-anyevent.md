---
title: "Daemon::Generic::AnyEvent(3)"
name: "daemon-generic-anyevent"
section: "3"
letter: "d"
url: "/docs/linux/man/3-daemon-generic-anyevent/"
description: "Daemon::Generic::AnyEvent is a subclass of Daemon::Generic that predefines some methods:"
---

<pre> Daemon::Generic::AnyEvent - Generic daemon framework with AnyEvent.pm
</pre> <h2>SYNOPSIS</h2>
<pre><code> use Daemon::Generic::AnyEvent;
 use Some::Event::Loop::Supported::By::AnyEvent;
 @ISA = qw(Daemon::Generic::AnyEvent);
 sub gd_preconfig {
        # stuff
 }</code></pre><h2>DESCRIPTION</h2>
<p>Daemon::Generic::AnyEvent is a subclass of Daemon::Generic that predefines some methods:</p>
<dl> 
<dt><b>gd_run()</b></dt> 
<dd>Setup a periodic callback to &quot;gd_run_body()&quot; if there is a &quot;gd_run_body()&quot;. Call &quot;Event::loop()&quot;.</dd> 
<dt><b>gd_setup_signals()</b></dt> 
<dd>Bind SIGHUP to call &quot;gd_reconfig_event()&quot;. Bind SIGINT to call &quot;gd_quit_event()&quot;.</dd>
</dl>
<p>To use Daemon::Generic::Event, you have to provide a &quot;gd_preconfig()&quot; method. It can be empty if you have a &quot;gd_run_body()&quot;.</p>
<p>Set up your own events in &quot;gd_preconfig()&quot; and &quot;gd_postconfig()&quot;.</p>
<p>If you have a &quot;gd_run_body()&quot; method, it will be called once per second or every &quot;gd_interval()&quot; seconds if you have a &quot;gd_interval()&quot; method. Unlike in Daemon::Generic::While1, &quot;gd_run_body()&quot; should not include a call to &quot;sleep()&quot;.</p> <h2>LICENSE</h2>
<p>Copyright (C) 2006-2010 David Muir Sharnoff &lt;muir@idiom.com&gt;. Copyright (C) 2011 Google, Inc. This module may be used and distributed on the same terms as Perl itself.</p>
