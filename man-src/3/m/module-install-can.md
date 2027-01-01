---
title: "Module::Install::Can(3)"
name: "module-install-can"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-install-can/"
description: "Module::Install::Can – Utility functions for capability detection"
---

<p>Module::Install::Can – Utility functions for capability detection</p> <h2>DESCRIPTION</h2>
<p>&quot;Module::Install::Can&quot; contains a number of functions for authors to use when creating customised smarter installers. The functions simplify standard tests so that you can express your dependencies and conditions much more simply, and make your installer much easier to maintain.</p> <h2>COMMANDS</h2> <h3>can_use</h3>
<pre>  can_use('Module::Name');
  can_use('Module::Name', 1.23);
</pre>
<p>The &quot;can_use&quot; function tests the ability to load a specific named module. Currently it will also actually load the module in the process, although this may change in the future.</p>
<p>Takes an optional second param of a version number. The currently installed version of the module will be tested to make sure it is equal to or greater than the specified version.</p>
<p>Returns true if the module can be loaded, or false (in both scalar or list context) if not.</p> <h3>can_run</h3>
<pre>  can_run('cvs');
</pre>
<p>The &quot;can_run&quot; function tests the ability to run a named command or program on the local system.</p>
<p>Returns true if so, or false (both in scalar and list context) if not.</p> <h3>can_cc</h3>
<pre>  can_cc();
</pre>
<p>The &quot;can_cc&quot; function tests the ability to locate a functioning C compiler on the local system. Returns true if the C compiler can be found, or false (both in scalar and list context) if not.</p> <h3>can_xs</h3>
<pre>  can_xs();
</pre>
<p>The &quot;can_xs&quot; function tests for a functioning C compiler and the correct headers to build XS modules against the current instance of Perl.</p> <h2>TO DO</h2>
<p>Currently, the use of a &quot;can_foo&quot; command in a single problem domain (for example &quot;can_use&quot;) results in the inclusion of additional functionality from different problem domains (for example &quot;can_run&quot;).</p>
<p>This module should ultimately be broken up, and the individual functions redistributed to different domain-specific extensions.</p> <h2>AUTHORS</h2>
<p>Audrey Tang &lt;autrijus@autrijus.org&gt;</p>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>Module::Install, Class::Inspector</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006 - 2012 Audrey Tang, Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
