---
title: "MooseX::Daemonize::Pid(3)"
name: "moosex-daemonize-pid"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-daemonize-pid/"
description: "MooseX::Daemonize::Pid – PID management for MooseX::Daemonize"
---

<p>MooseX::Daemonize::Pid – PID management for MooseX::Daemonize</p> <h2>VERSION</h2>
<p>version 0.22</p> <h2>DESCRIPTION</h2>
<p>This is a very basic Pid management object, it doesn't do all that much, and mostly just serves as a base class for MooseX::Daemonize::Pid::File.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt><i>pid Int</i></dt> 

</dl> <h2>METHODS</h2>
<dl> 
<dt><b>clear_pid</b></dt> 
<dd>This will clear the value of the <i>pid</i> attribute. It is useful for making sure that the parent process does not have a bad value stored in it.</dd> 
<dt><b>has_pid</b></dt> 
<dd>This is a predicate method to tell you if your <i>pid</i> attribute has been initialized yet.</dd> 
<dt><b>is_running</b></dt> 
<dd>This checks to see if the <i>pid</i> is running.</dd> 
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
