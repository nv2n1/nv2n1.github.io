---
title: "Task::Weaken(3)"
name: "task-weaken"
section: "3"
letter: "t"
url: "/docs/linux/man/3-task-weaken/"
description: "Task::Weaken – Ensure that a platform has weaken support"
---

<p>Task::Weaken – Ensure that a platform has weaken support</p> <h2>VERSION</h2>
<p>version 1.06</p> <h2>DESCRIPTION</h2>
<p>One recurring problem in modules that use Scalar::Util's &quot;weaken&quot; function is that it is not present in the pure-perl variant.</p>
<p>While this isn't necessarily always a problem in a straight CPAN-based Perl environment, some operating system distributions only include the pure-Perl versions, don't include the XS version, and so weaken is then &quot;missing&quot; from the platform, <b>despite</b> passing a dependency on Scalar::Util successfully.</p>
<p>Most notably this is RedHat Linux at time of writing, but other come and go and do the same thing, hence &quot;recurring problem&quot;.</p>
<p>The normal solution is to manually write tests in each distribution to ensure that &quot;weaken&quot; is available.</p>
<p>This restores the functionality testing to a dependency you do once in your <i>Makefile.PL</i>, rather than something you have to write extra tests for each time you write a module.</p>
<p>It should also help make the package auto-generators for the various operating systems play more nicely, because it introduces a dependency that they <b>have</b> to have a proper weaken in order to work.</p> <h3>How this Task works</h3>
<p>Part of the problem seems to stem from the fact that some distributions continue to include modules even if they fail some of their tests.</p>
<p>To get around that for this module, it will do a few dirty tricks.</p>
<p>If Scalar::Util is not available at all, it will issue a normal dependency on the module. However, if Scalar::Util is relatively new ( it is &gt;= 1.19 ) and the module does <b>not</b> have weaken, the install will bail out altogether with a long error encouraging the user to seek support from their vendor (this problem happens most often in vendor-packaged Perl versions).</p>
<p>This distribution also contains tests to ensure that weaken is available using more normal methods.</p>
<p>So if your module uses &quot;weaken&quot;, you can just add the following to your Module::Install-based <i>Makefile.PL</i> (or equivalent).</p>

<pre>  requires 'Task::Weaken' =&gt; 0;
</pre> <h2>SUPPORT</h2>
<p>Bugs should be always be reported via the CPAN bug tracker at</p>
<p>&lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Task-Weaken&gt;</p>
<p>For other issues,contact the author.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>Task, Scalar::Util, &lt;http://ali.as/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
