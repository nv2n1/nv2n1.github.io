---

title: "gnustep-tests(1)"
name: "gnustep-tests"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnustep-tests/"
description: "gnustep-tests – script to run a GNUstep testsuite"
---

<p>gnustep-tests – script to run a GNUstep testsuite</p> <h2>SYNOPSIS</h2>
<pre><code>gnustep-tests [ directory | test.m ]</code></pre><h2>DESCRIPTION</h2>
<p><b>gnustep-tests</b> runs the specified tests, or any tests found in the directory. If no arguments are given, the current directory and its subdirectories are scanned and processed accordingly.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--documentation</b></dt> 
<dd>prints full details about the testing framework  </dd> 
<dt><b>--clean</b></dt> 
<dd>deletes old logs and any leftover files  </dd> 
<dt><b>--failfast</b></dt> 
<dd>stops after the first encountered test failure  </dd> 
<dt><b>--debug</b></dt> 
<dd>runs any failed tests in <b><a href="/docs/linux/man/1-gdb/">gdb</a></b>(1)  </dd> 
<dt><b>--developer</b></dt> 
<dd>treats any hopes as real tests  </dd> 
<dt><b>--verbose</b></dt> 
<dd>detailed log output  </dd> 
<dt><b>--sequential</b></dt> 
<dd>disables parallel building</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-gnustep/">GNUstep</a></b>(7)</p> <h2>AUTHORS</h2>
<p><b>gnustep-tests</b> was written by Alexander Malmberg &lt;alexander@malmberg.org&gt; and Richard Frith-Macdonald &lt;rfm@gnu.org&gt;.</p>
<p>This man page was written by Yavor Doganov &lt;yavor@gnu.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2014 Free Software Foundation, Inc.</p>
<p>Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>
