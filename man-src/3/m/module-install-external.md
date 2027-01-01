---
title: "Module::Install::External(3)"
name: "module-install-external"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-install-external/"
description: "Module::Install::External – Specify dependencies on external non-Perl things"
---

<p>Module::Install::External – Specify dependencies on external non-Perl things</p> <h2>DESCRIPTION</h2>
<p>&quot;Module::Install::External&quot; provides command that allow you to declaratively specify a dependency on a program or system that is not Perl.</p>
<p>The commands it provides are similar to those in Module::Install::Can, except that they implement an explicit dependency, in addition to just working out if the particular thing is available.</p> <h2>COMMANDS</h2> <h3>requires_xs</h3>
<pre>  requires_xs;
</pre>
<p>The &quot;requires_xs&quot; command explicitly specifies that a C compiler and the perl header files are required in order to build (at <i>make</i>-time) the distribution (specifically XS files).</p>
<p>It does not take any params, and aborts the <i>Makefile.PL</i> execution in a way that an automated installation or testing system will interpret as a &quot;NA&quot; (&quot;not applicable to this platform&quot;) result.</p>
<p>This may be changed to an alternative abort result at a later time.</p>
<p>Returns true as a convenience.</p> <h3>requires_external_cc</h3>
<pre>  requires_external_cc;
</pre>
<p>The &quot;requires_external_cc&quot; command explicitly specifies that a C compiler is required in order to build (at <i>make</i>-time) the distribution.</p>
<p>It does not take any params, and aborts the <i>Makefile.PL</i> execution in a way that an automated installation or testing system will interpret as a &quot;NA&quot; (&quot;not applicable to this platform&quot;) result.</p>
<p>This may be changed to an alternative abort result at a later time.</p>
<p>Returns true as a convenience.</p> <h3>requires_external_bin</h3>
<pre>  requires_external_bin 'cvs';
</pre>
<p>The &quot;requires_external_bin&quot; command takes the name of a system command or program, similar to the &quot;can_run&quot; command, except that &quot;requires_external_bin&quot; checks in a way that is a declarative explicit dependency.</p>
<p>The takes a single param of the command/program name, and aborts the &quot;Makefile.PL&quot; execution in a way that an automated installation or testing system will interpret as a &quot;NA&quot; (&quot;not applicable to this platform&quot;) result.</p>
<p>Returns true as a convenience.</p> <h2>TO DO</h2>
<p>Work out how to save the external dependency metadata, in agreement with the larger Perl community.</p>
<p>Implement the agreed external dependency metadata solution.</p> <h2>AUTHORS</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>Module::Install</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
