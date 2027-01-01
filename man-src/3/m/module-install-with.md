---
title: "Module::Install::With(3)"
name: "module-install-with"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-install-with/"
description: "Module::Install::With – find environnement for Module::Install"
---

<p>Module::Install::With – find environnement for Module::Install</p> <h3>interactive</h3>
<p>The &quot;interactive&quot; function tests for an install that has a user present (or at least, one in which it is reasonable for us to present prompts and other similar types of things).</p>
<p>Returns true if in an interactive environment, or false otherwise.</p> <h3>automated_testing</h3>
<p>Are we currently running in an automated testing environment, such as CPAN Testers.</p>
<p>This is primarily a cleaner and more human-readable equivalent of checking $ENV{AUTOMATED_TESTING} yourself, but may be improved in line with best practices at a later date.</p> <h3>release_testing</h3>
<p>Are we currently running in an release testing environment. That is, are we in the process of running in a potential highly-intensive and high dependency bloat testing process prior to packaging a module for release.</p>
<p>This is primarily a cleaner and more human-readable equivalent of checking $ENV{RELEASE_TESTING} yourself, but may be improved in line with best practices at a later date.</p> <h3>win32</h3>
<p>The &quot;win32&quot; function tests if the Makefile.PL is currently running in a native Microsoft Windows Perl, such as ActivePerl or Strawberry Perl.</p>
<p>This is primarily a cleaner and more human-readable equivalent of checking &quot;$^O eq 'MSWin32'&quot; yourself, but may be improved in line with best practices at a later date.</p> <h3>winlike</h3>
<p>The &quot;winlike&quot; function tests if the Makefile.PL is currently running in a Microsoft Windows Perl, under either cygwin or a native Win32 Perl.</p>
<p>This is primarily a cleaner and more human-readable equivalent of checking &quot;$^O eq 'MSWin32' or $^O eq 'cygwin'&quot;yourself, but may be improved in line with best practices at a later date.</p> <h2>SEE ALSO</h2>
<p>Module::Install</p> <h2>AUTHORS</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007 - 2012 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
