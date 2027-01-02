---
title: "MooseX::Daemonize::Core(3)"
name: "moosex-daemonize-core"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-daemonize-core/"
description: "MooseX::Daemonize::Core – A Role with the core daemonization features"
---

<p>MooseX::Daemonize::Core – A Role with the core daemonization features</p> <h2>VERSION</h2>
<p>version 0.22</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::Daemon;
  use Moose;
  with 'MooseX::Daemonize::Core';
  sub start {
      my $self = shift;
      # daemonize me ...
      $self-&gt;daemonize;
      # return from the parent,...
      return unless $self-&gt;is_daemon;
      # but continue on in the child (daemon)
  }</code></pre><h2>DESCRIPTION</h2>
<p>This is the basic daemonization Role, it provides a few methods (see below) and the minimum features needed to properly daemonize your code.</p> <h3>Important Notes</h3>
<p>None of the methods in this role will exit the parent process for you, it only forks and detaches your child (daemon) process. It is your responsibility to exit the parent process in some way.</p>
<p>There is no PID or PID file management in this role, that is your responsibility (see some of the other roles in this distro for that).</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt><i>is_daemon (is =</i> rw, isa =&gt; Bool)&gt;</dt> 
<dd>This attribute is used to signal if we are within the daemon process or not.</dd> 
<dt><i>no_double_fork (is =</i> rw, isa =&gt; Bool)&gt;</dt> 
<dd>Setting this attribute to true will cause this method to not perform the typical double-fork, which is extra added protection from your process accidentally acquiring a controlling terminal. More information can be found above, and by Googling &quot;double fork daemonize&quot;. <p>If you the double-fork behavior off, you might want to enable the <i>ignore_zombies</i>.</p> </dd> 
<dt><i>ignore_zombies (is =</i> rw, isa =&gt; Bool)&gt;</dt> 
<dd>Setting this attribute to a true value will result in setting the $SIG{CHLD} handler to &quot;IGNORE&quot;. This tells perl to clean up zombie processes. By default, and for the most part you don't <i>need</i> it, only when you turn off the double fork behavior (with the <i>no_double_fork</i> attribute) do you sometimes want this behavior.</dd> 
<dt><i>dont_close_all_files (is =</i> rw, isa =&gt; Bool)&gt;</dt> 
<dd>Setting this attribute to true will cause it to skip closing all the filehandles. This is useful if you are opening things like sockets and such in the pre-fork.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt><b>daemon_fork (?%options)</b></dt> 
<dd>This forks off the child process to be daemonized. Just as with the built in fork, it returns the child pid to the parent process, 0 to the child process. It will also set the is_daemon flag appropriately. <p>The %options argument remains for backwards compatibility, but it is suggested that you use the attributes listed above instead.</p> </dd> 
<dt><b>daemon_detach (?%options)</b></dt> 
<dd>This detaches the new child process from the terminal by doing the following things. <p>The %options argument remains for backwards compatibility, but it is suggested that you use the attributes listed above instead.</p> </dd>
</dl> <dl> 
<dt>Becomes a session leader</dt> 
<dd>This detaches the program from the controlling terminal, it is accomplished by calling &quot;POSIX::setsid&quot;.</dd> 
<dt>Performing the double-fork</dt> 
<dd>See below for information on how to change this part of the process.</dd> 
<dt>Changes the current working directory to &quot;/&quot;</dt> 
<dd>This is standard daemon behavior, if you want a different working directory then simply change it later in your daemons code.</dd> 
<dt>Clears the file creation mask.</dt> 
 
<dt>Closes all open file descriptors.</dt> 
<dd>See the <i>dont_close_all_files</i> attribute for information on how to change this part of the process.</dd> 
<dt>Reopen STDERR, STDOUT &amp; STDIN to /dev/null</dt> 
<dd>This behavior can be controlled slightly though the &quot;MX_DAEMON_STDERR&quot; and &quot;MX_DAEMON_STDOUT&quot; environment variables. It will look for a filename in either of these variables and redirect &quot;STDOUT&quot; and/or &quot;STDERR&quot; to those files. This is useful for debugging and/or testing purposes. <p><b>NOTE</b></p> <p>If called from within the parent process (the &quot;is_daemon&quot; flag is set to false), this method will simply return and do nothing.</p> </dd> 
<dt><b>daemonize (?%options)</b></dt> 
<dd>This will simply call &quot;daemon_fork&quot; followed by &quot;daemon_detach&quot;. <p>The %options argument remains for backwards compatibility, but it is suggested that you use the attributes listed above instead.</p> </dd> 
<dt><b>meta()</b></dt> 
<dd>The meta() method from Class::MOP::Class</dd>
</dl>  <h2>STUFF YOU SHOULD READ</h2>
<dl> 
<dt>Note about double fork</dt> 
<dd>Taken from &lt;http://aspn.activestate.com/ASPN/Cookbook/Python/Recipe/66012&gt; in a comment entitled <i>The second fork _is_ necessary by Jonathan Bartlett</i>, it is not the definitive statement on the issue, but it's clear and well written enough so I decided to reproduce it here.  <pre>  The first fork accomplishes two things - allow the shell to return,
  and allow you to do a setsid().
  The setsid() removes yourself from your controlling terminal. You
  see, before, you were still listed as a job of your previous process,
  and therefore the user might accidentally send you a signal. setsid()
  gives you a new session, and removes the existing controlling terminal.
  The problem is, you are now a session leader. As a session leader, if
  you open a file descriptor that is a terminal, it will become your
  controlling terminal (oops!). Therefore, the second fork makes you NOT
  be a session leader. Only session leaders can acquire a controlling
  terminal, so you can open up any file you wish without worrying that
  it will make you a controlling terminal.
  So - first fork - allow shell to return, and permit you to call setsid()
  Second fork - prevent you from accidentally reacquiring a controlling
  terminal.
    </pre> <p>That said, you don't always want this to be the behavior, so you are free to specify otherwise using the <i>no_double_fork</i> attribute.</p> </dd> 
<dt>Note about zombies</dt> 
<dd>Doing the double fork (see above) tends to get rid of your zombies since by the time you have double forked your daemon process is then owned by the init process. However, sometimes the double-fork is more than you really need, and you want to keep your daemon processes a little closer to you. In this case you have to watch out for zombies, you can avoid then by just setting the <i>ignore_zombies</i> attribute (see above).</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>These variables are best just used for debugging and/or testing, but not used for actual logging. For that, you should reopen &quot;STDOUT&quot;/&quot;STDERR&quot; on your own.</p>
<dl> 
<dt><b>MX_DAEMON_STDOUT</b></dt> 
<dd>A filename to redirect the daemon &quot;STDOUT&quot; to.</dd> 
<dt><b>MX_DAEMON_STDERR</b></dt> 
<dd>A filename to redirect the daemon &quot;STDERR&quot; to.</dd>
</dl> <h2>DEPENDENCIES</h2>
<p>Moose::Role, POSIX</p>  <h2>SEE ALSO</h2>
<p>Proc::Daemon</p>
<p>This code is based <b>HEAVILY</b> on Proc::Daemon, we originally depended on it, but we needed some more flexibility, so instead we just stole the code.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Daemonize&gt; (or bug-MooseX-Daemonize@rt.cpan.org &lt;mailto:bug-MooseX-Daemonize@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan.little@iinteractive.com&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2007 by Chris Prather.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>Portions heavily borrowed from Proc::Daemon which is copyright Earl Hood.</p>
