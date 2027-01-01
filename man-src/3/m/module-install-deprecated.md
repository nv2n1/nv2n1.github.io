---
title: "Module::Install::Deprecated(3)"
name: "module-install-deprecated"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-install-deprecated/"
description: "Module::Install::Deprecated – Warnings and help for deprecated commands"
---

<p>Module::Install::Deprecated – Warnings and help for deprecated commands</p> <h2>DESCRIPTION</h2>
<p>One of the nicest features of Module::Install is that as it improves, there is no need to take into account user compatibility, because users do not need to install Module::Install itself.</p>
<p>As a result, the Module::Install API changes at a faster rate than usual, and this results in deprecated commands.</p>
<p>&quot;Module::Install::Deprecated&quot; provides implementations of the deprecated commands, so that when an author is upgrading their Module::Install and they are using a deprecated command they will be told that the command has been deprecated, and what the author should use instead.</p>
<p>This extension should NEVER end up bundled into the distribution tarball.</p> <h2>COMMANDS</h2> <h3>c_files</h3>
<p>The &quot;c_files&quot; command has been changed to &quot;cc_files&quot; to reduce confusion and keep all compiler commands within a consistent &quot;ff_foo&quot; naming scheme.</p> <h3>inc_paths</h3>
<p>The &quot;inc_paths&quot; command has been changed to &quot;cc_inc_paths&quot; due to confusion between Perl and C.</p> <h3>lib_paths</h3>
<p>The &quot;lib_paths&quot; command has been changed to &quot;cc_lib_paths&quot; due to confusion between Perl and C.</p> <h3>lib_links</h3>
<p>The &quot;lib_links&quot; command has been changed to &quot;cc_lib_links&quot; due to confusion between Perl and C.</p> <h3>optimize_flags</h3>
<p>The &quot;optimize_flags&quot; command has been changed to &quot;cc_optimize_flags&quot; for consistency reasons.</p> <h2>AUTHORS</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>Module::Install</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
