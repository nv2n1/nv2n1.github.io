---
title: "CPAN::Reporter::PrereqCheck(3)"
name: "cpan-reporter-prereqcheck"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-reporter-prereqcheck/"
description: "CPAN::Reporter::PrereqCheck – Modulino for prerequisite tests"
---

<p>CPAN::Reporter::PrereqCheck – Modulino for prerequisite tests</p> <h2>VERSION</h2>
<p>version 1.2020</p> <h2>SYNOPSIS</h2>
<pre><code>  require CPAN::Reporter::PrereqCheck;
  my $prereq_check = $INC{'CPAN/Reporter/PrereqCheck.pm'};
  my $result = qx/$perl $prereq_check &lt; $prereq_file/;</code></pre><h2>DESCRIPTION</h2>
<p>This modulino determines whether a list of prerequisite modules are available and, if so, their version number. It is designed to be run as a script in order to provide this information from the perspective of a subprocess, just like CPAN::Reporter's invocation of &quot;perl Makefile.PL&quot; and so on.</p>
<p>It reads a module name and prerequisite string pair from each line of input and prints out the module name, 0 or 1 depending on whether the prerequisite is satisfied, and the installed module version. If the module is not available, it will print &quot;n/a&quot; for the version. If the module is available but can't be loaded, it will print &quot;broken&quot; for the version. Modules without a version will be treated as being of version &quot;0&quot;.</p>
<p>No user serviceable parts are inside. This modulino is packaged for internal use by CPAN::Reporter.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature using the CPAN Request Tracker. Bugs can be submitted through the web interface at &lt;http://rt.cpan.org/Dist/Display.html?Queue=CPAN-Reporter&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>CPAN::Reporter -- main documentation</dd>
</dl> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2023 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
