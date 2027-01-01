---
title: "stapvars(3)"
name: "stapvars"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stapvars/"
description: "stapvars – systemtap variables"
---

<p>stapvars – systemtap variables</p>
 <h2>DESCRIPTION</h2>
<p>The following sections enumerate the public variables provided by standard tapsets installed, (the installation path is show in the stappaths (7) manual page). Each variable is described with a type, and its behavior/restrictions. The syntax is the same as printed with the <i>stap</i> option <i>-p2</i>. Examples:</p>

<dl> 
<dt>example1:long</dt> 
<dd>Variable &quot;example1&quot; contains an integer.  </dd> 
<dt>example2:string [long]</dt> 
<dd>Variable &quot;example2&quot; is an array of strings, indexed by integers.  </dd>
</dl> <h3>ARGV</h3>
<dl> 
<dt>argc:long</dt> 
<dd>Contains the value of the $# value: the number of command line arguments passed to the systemtap script. It is initialized with an implicit begin(-1) probe.  </dd> 
<dt>argv:string [long]</dt> 
<dd>Contains each command line argument as a string. argv[1] will equal @1 if there was at least one command line argument. Arguments beyond #32 are not transcribed, and produce a warning message within the begin(-1) probe that initializes this array.  </dd>
</dl> <h3>NULL</h3>
<dl> 
<dt>NULL:long</dt> 
<dd>Simply defined as the number 0.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>More files and their corresponding paths can be found in the stappaths (7) manual page.</dt> 

</dl> <h2>SEE ALSO</h2>
<pre><i>stap</i>(1)
<i>stappaths</i>(7)</pre>
