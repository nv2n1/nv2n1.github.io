---
title: "FCGI::ProcManager(3)"
name: "fcgi-procmanager"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcgi-procmanager/"
description: "FCGI::ProcManager is used to serve as a FastCGI process manager."
---

<pre> FCGI::ProcManager - functions for managing FastCGI applications.
</pre> <h2>SYNOPSIS</h2>
<pre><code> # In Object-oriented style.
 use CGI::Fast;
 use FCGI::ProcManager;
 my $proc_manager = FCGI::ProcManager-&gt;new({
    n_processes =&gt; 10
 });
 $proc_manager-&gt;pm_manage();
 while (my $cgi = CGI::Fast-&gt;new()) {
   $proc_manager-&gt;pm_pre_dispatch();
   # ... handle the request here ...
   $proc_manager-&gt;pm_post_dispatch();
 }
 # This style is also supported:
 use CGI::Fast;
 use FCGI::ProcManager qw(pm_manage pm_pre_dispatch
              pm_post_dispatch);
 pm_manage( n_processes =&gt; 10 );
 while (my $cgi = CGI::Fast-&gt;new()) {
   pm_pre_dispatch();
   #...
   pm_post_dispatch();
 }</code></pre><h2>DESCRIPTION</h2>
<p>FCGI::ProcManager is used to serve as a FastCGI process manager. By re-implementing it in perl, developers can more finely tune performance in their web applications, and can take advantage of copy-on-write semantics prevalent in UNIX kernel process management. The process manager should be invoked before the caller''s request loop</p>
<p>The primary routine, &quot;pm_manage&quot;, enters a loop in which it maintains a number of FastCGI servers (via <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2)), and which reaps those servers when they die (via <b><a href="/docs/linux/man/2-wait/">wait</a></b>(2)).</p>
<p>&quot;pm_manage&quot; provides too hooks:</p>

<pre> C&lt;managing_init&gt; - called just before the manager enters the manager loop.
 C&lt;handling_init&gt; - called just before a server is returns from C&lt;pm_manage&gt;
</pre>
<p>It is necessary for the caller, when implementing its request loop, to insert a call to &quot;pm_pre_dispatch&quot; at the top of the loop, and then 7&quot;pm_post_dispatch&quot; at the end of the loop.</p> <h3>Signal Handling</h3>
<p>FCGI::ProcManager attempts to do the right thing for proper shutdowns now.</p>
<p>When it receives a SIGHUP, it sends a SIGTERM to each of its children, and then resumes its normal operations.</p>
<p>When it receives a SIGTERM, it sends a SIGTERM to each of its children, sets an <b><a href="/docs/linux/man/3-alarm/">alarm</a></b>(3) &quot;die timeout&quot; handler, and waits for each of its children to die. If all children die before this timeout, process manager exits with return status 0. If all children do not die by the time the &quot;die timeout&quot; occurs, the process manager sends a SIGKILL to each of the remaining children, and exists with return status 1.</p>
<p>In order to get FastCGI servers to exit upon receiving a signal, it is necessary to use its FAIL_ACCEPT_ON_INTR. See FCGI's description of FAIL_ACCEPT_ON_INTR. Unfortunately, if you want/need to use CGI::Fast, it is currently necessary to run the latest (at the time of writing) development version of FCGI.pm. (&gt;= 0.71_02)</p>
<p>Otherwise, if you don't, there is a loop around <b><a href="/docs/linux/man/2-accept/">accept</a></b>(2) which prevents os_unix.c <b>OS_Accept()</b> from returning the necessary error when FastCGI servers blocking on <b><a href="/docs/linux/man/2-accept/">accept</a></b>(2) receive the SIGTERM or SIGHUP.</p>
<p>FCGI::ProcManager uses <b>POSIX::sigaction()</b> to override the default SA_RESTART policy used for perl's %SIG behavior. Specifically, the process manager never uses SA_RESTART, while the child FastCGI servers turn off SA_RESTART around the <b><a href="/docs/linux/man/2-accept/">accept</a></b>(2) loop, but reinstate it otherwise.</p>
<p>The desired (and implemented) effect is to give a request as big a chance as possible to succeed and to delay their exits until after their request, while allowing the FastCGI servers waiting for new requests to die right away.</p> <h2>METHODS</h2> <h3>new</h3>
<pre> class or instance
 (ProcManager) new([hash parameters])
</pre>
<p>Constructs a new process manager. Takes an option has of initial parameter values, and assigns these to the constructed object HASH, overriding any default values. The default parameter values currently are:</p>

<pre> role         =&gt; manager
 start_delay  =&gt; 0
 die_timeout  =&gt; 60
 pm_title =&gt; 'perl-fcgi-pm'
</pre> <h2>Manager methods</h2> <h3>pm_manage</h3>
<pre> instance or export
 (int) pm_manage([hash parameters])
</pre>
<p>DESCRIPTION:</p>
<p>When this is called by a FastCGI script to manage application servers. It defines a sequence of instructions for a process to enter this method and begin forking off and managing those handlers, and it defines a sequence of instructions to initialize those handlers.</p>
<p>If n_processes &lt; 1, the managing section is subverted, and only the handling sequence is executed.</p>
<p>Either returns the return value of <b>pm_die()</b> and/or <b>pm_abort()</b> (which will not ever return in general), or returns 1 to the calling script to begin handling requests.</p> <h3>managing_init</h3>
<pre> instance
 () managing_init()
</pre>
<p>DESCRIPTION:</p>
<p>Overrideable method which initializes a process manager. In order to handle signals, manage the PID file, and change the process name properly, any method which overrides this should call <b>SUPER::managing_init()</b>.</p> <h3>pm_die</h3>
<pre> instance or export
 () pm_die(string msg[, int exit_status])
</pre>
<p>DESCRIPTION:</p>
<p>This method is called when a process manager receives a notification to shut itself down. <b>pm_die()</b> attempts to shutdown the process manager gently, sending a SIGTERM to each managed process, waiting <b>die_timeout()</b> seconds to reap each process, and then exit gracefully once all children are reaped, or to abort if all children are not reaped.</p> <h3>pm_wait</h3>
<pre> instance or export
 (int pid) pm_wait()
</pre>
<p>DESCRIPTION:</p>
<p>This calls <b>wait()</b> which suspends execution until a child has exited. If the process ID returned by wait corresponds to a managed process, <b>pm_notify()</b> is called with the exit status of that process. <b>pm_wait()</b> returns with the return value of <b>wait()</b>.</p> <h3>pm_write_pid_file</h3>
<pre> instance or export
 () pm_write_pid_file([string filename])
</pre>
<p>DESCRIPTION:</p>
<p>Writes current process ID to optionally specified file. If no filename is specified, it uses the value of the &quot;pid_fname&quot; parameter.</p> <h3>pm_remove_pid_file</h3>
<pre> instance or export
 () pm_remove_pid_file()
</pre>
<p>DESCRIPTION:</p>
<p>Removes optionally specified file. If no filename is specified, it uses the value of the &quot;pid_fname&quot; parameter.</p> <h3>sig_sub</h3>
<pre> instance
 () sig_sub(string name)
</pre>
<p>DESCRIPTION:</p>
<p>The name of this method is passed to <b>POSIX::sigaction()</b>, and handles signals for the process manager. If $SIG_CODEREF is set, then the input arguments to this are passed to a call to that.</p> <h3>sig_manager</h3>
<pre> instance
 () sig_manager(string name)
</pre>
<p>DESCRIPTION:</p>
<p>Handles signals of the process manager. Takes as input the name of signal being handled.</p> <h2>Handler methods</h2> <h3>handling_init</h3>
<pre> instance or export
 () handling_init()
</pre>
<p>DESCRIPTION:</p> <h3>pm_pre_dispatch</h3>
<pre> instance or export
 () pm_pre_dispatch()
</pre>
<p>DESCRIPTION:</p> <h3>pm_post_dispatch</h3>
<pre> instance or export
 () pm_post_dispatch()
</pre>
<p>DESCRIPTION:</p> <h3>sig_handler</h3>
<pre> instance or export
 () sig_handler()
</pre>
<p>DESCRIPTION:</p> <h2>Common methods and routines</h2> <h3>self_or_default</h3>
<pre> private global
 (ProcManager, @args) self_or_default([ ProcManager, ] @args);
</pre>
<p>DESCRIPTION:</p>
<p>This is a helper subroutine to acquire or otherwise create a singleton default object if one is not passed in, e.g., a method call.</p> <h3>pm_change_process_name</h3>
<pre> instance or export
 () pm_change_process_name()
</pre>
<p>DESCRIPTION:</p> <h3>pm_received_signal</h3>
<pre> instance or export
 () pm_received signal()
</pre>
<p>DESCRIPTION:</p> <h2>parameters</h2> <h3>pm_parameter</h3>
<pre> instance or export
 () pm_parameter()
</pre>
<p>DESCRIPTION:</p> <h3>n_processes</h3> <h3>no_signals</h3> <h3>pid_fname</h3> <h3>die_timeout</h3> <h3>role</h3> <h3>start_delay</h3>
<p>DESCRIPTION:</p> <h2>notification and death</h2> <h3>pm_warn</h3>
<pre> instance or export
 () pm_warn()
</pre>
<p>DESCRIPTION:</p> <h3>pm_notify</h3>
<pre> instance or export
 () pm_notify()
</pre>
<p>DESCRIPTION:</p> <h3>pm_exit</h3>
<pre> instance or export
 () pm_exit(string msg[, int exit_status])
</pre>
<p>DESCRIPTION:</p> <h3>pm_abort</h3>
<pre> instance or export
 () pm_abort(string msg[, int exit_status])
</pre>
<p>DESCRIPTION:</p> <h2>BUGS</h2>
<p>No known bugs, but this does not mean no bugs exist.</p> <h2>SEE ALSO</h2>
<p>FCGI.</p> <h2>MAINTAINER</h2>
<p>Gareth Kirwan &lt;gbjk@thermeon.com&gt;</p> <h2>AUTHOR</h2>
<p>James E Jurach Jr.</p> <h2>COPYRIGHT</h2>
<pre> FCGI-ProcManager - A Perl FCGI Process Manager
 Copyright (c) 2000, FundsXpress Financial Network, Inc.
 This library is free software; you can redistribute it and/or
 modify it under the terms of the GNU Lesser General Public
 License as published by the Free Software Foundation; either
 version 2 of the License, or (at your option) any later version.
 BECAUSE THIS LIBRARY IS LICENSED FREE OF CHARGE, THIS LIBRARY IS
 BEING PROVIDED &quot;AS IS WITH ALL FAULTS,&quot; WITHOUT ANY WARRANTIES
 OF ANY KIND, EITHER EXPRESS OR IMPLIED, INCLUDING, WITHOUT
 LIMITATION, ANY IMPLIED WARRANTIES OF TITLE, NONINFRINGEMENT,
 MERCHANTABILITY OR FITNESS FOR A PARTICULAR PURPOSE, AND THE
 ENTIRE RISK AS TO SATISFACTORY QUALITY, PERFORMANCE, ACCURACY,
 AND EFFORT IS WITH THE YOU.  See the GNU Lesser General Public
 License for more details.
 You should have received a copy of the GNU Lesser General Public
 License along with this library; if not, write to the Free Software
 Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA 02111-1307  USA
</pre>
