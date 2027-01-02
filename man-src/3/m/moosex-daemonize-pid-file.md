---
title: "MooseX::Daemonize::Pid::File(3)"
name: "moosex-daemonize-pid-file"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-daemonize-pid-file/"
description: "MooseX::Daemonize::Pid::File – PID file management for MooseX::Daemonize"
---

<p>MooseX::Daemonize::Pid::File – PID file management for MooseX::Daemonize</p> <h2>VERSION</h2>
<p>version 0.22</p> <h2>DESCRIPTION</h2>
<p>This object extends MooseX::Daemonize::Pid to add persistence in a Pidfile.</p>
<p>This class sets up some basic coercion routines for itself so that it can be created from a <i>Str</i> (a file name), <i>ArrayRef</i> (an array of path components for a filename) or a <i>Path::Class::File</i> object.</p>
<p>This class registers it's type with MooseX::Getopt as well, and is expected to be passed on the command line as a string (which will then go through the coercion routines mentioned above).</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt><i>pid Int</i></dt> 
<dd>This is inherited from &lt;MooseX:Daemonize::Pid&gt; and extended here to get it's default value from the Pidfile (if available).</dd> 
<dt><i>file Path::Class::File | Str</i></dt> 

</dl> <h2>METHODS</h2>
<dl> 
<dt><b>clear_pid</b></dt> 
 
<dt><b>has_pid</b></dt> 
<dd>Both of these methods are inherited from &lt;MooseX:Daemonize::Pid&gt; see that module for more information.</dd> 
<dt><b>remove</b></dt> 
<dd>This removes the Pidfile.</dd> 
<dt><b>write</b></dt> 
<dd>This writes the Pidfile.</dd> 
<dt><b>does_file_exist</b></dt> 
<dd>This checks if the Pidfile exists.</dd> 
<dt><b>is_running</b></dt> 
<dd>This checks if the Pidfile exists, if it does it checks to see if the process is running, if the Pidfile doesn't exist, it returns false.</dd> 
<dt><b>meta()</b></dt> 
<dd>The meta() method from Class::MOP::Class</dd>
</dl> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Daemonize&gt; (or bug-MooseX-Daemonize@rt.cpan.org &lt;mailto:bug-MooseX-Daemonize@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan.little@iinteractive.com&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2007 by Chris Prather.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
