---
title: "MooseX::Daemonize::WithPidFile(3)"
name: "moosex-daemonize-withpidfile"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-daemonize-withpidfile/"
description: "MooseX::Daemonize::WithPidFile – A Role with the core daemonization and pidfile management"
---

<p>MooseX::Daemonize::WithPidFile – A Role with the core daemonization and pidfile management</p> <h2>VERSION</h2>
<p>version 0.22</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::Daemon;
  use Moose;
  with 'MooseX::Daemonize::WithPidFile';
  sub start {
      my $self = shift;
      # daemonize me ...
      $self-&gt;daemonize; # &lt;&lt; this will write the pidfile for you
      # return from the parent,...
      return unless $self-&gt;is_daemon;
      # but continue on in the child (daemon)
  }</code></pre><h2>DESCRIPTION</h2>
<p>This is a slightly extended basic daemonization Role, it provides Pidfile management along with the core daemonization features found in MooseX::Daemonize::Core.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt><i>pidfile (is =</i> rw, isa =&gt; MooseX::Daemonize::Pid::File)&gt;</dt> 
<dd>This attribute holds the MooseX::Daemonize::Pid::File object used to manage the Pidfile. It will initialize the object using the &quot;init_pidfile&quot; method (which is required by this role).</dd>
</dl> <h2>REQUIRED METHODS</h2>
<dl> 
<dt><i>init_pidfile</i></dt> 
<dd>This method is used to build the <i>pidfile</i> attribute's object. It should return a MooseX::Daemonize::Pid::File object.</dd> 
<dt><b>has_pidfile</b></dt> 
<dd>This is a predicate method to tell you if your <i>pidfile</i> attribute has been initialized yet.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt><b>daemonize</b></dt> 
<dd>This adds an &quot;after&quot; method modifier to the &quot;daemonize&quot; method (from MooseX::Daemonize::Core) and handles writing your Pidfile for you.</dd> 
<dt><b>meta</b></dt> 
<dd>The meta() method from Class::MOP::Class</dd>
</dl> <h2>DEPENDENCIES</h2>
<p>Moose::Role, MooseX::Getopt and MooseX::Daemonize::Pid::File</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Daemonize&gt; (or bug-MooseX-Daemonize@rt.cpan.org &lt;mailto:bug-MooseX-Daemonize@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan.little@iinteractive.com&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2007 by Chris Prather.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>Portions heavily borrowed from Proc::Daemon which is copyright Earl Hood.</p>
