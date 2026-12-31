---

title: "condor_version(1)"
name: "condor_version"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_version/"
description: "Display current HTCondor installation details."
---

<p>condor_version – HTCondor Manual</p>
<p>Display current HTCondor installation details.</p>

 <h2>SYNOPSIS</h2>
<p>condor_version [-help]</p><p>condor_version [-arch] [-opsys]</p><h2>DESCRIPTION</h2>
<p>Display the current HTCondor installation's version number and platform information.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-help</b></dt> 
<dd>Print usage information.</dd> 
<dt><b>-arch</b></dt> 
<dd>Print this machine's computer architecture (Arch &lt;href=&quot;../classad-attributes/machine-classad-attributes.html#Arch&quot;&gt;).</dd> 
<dt><b>-opsys</b></dt> 
<dd>Print this machine's operating system (OpSys &lt;href=&quot;../classad-attributes/machine-classad-attributes.html#OpSys&quot;&gt;).</dd>
</dl>
<h2>GENERAL REMARKS</h2>
<p>The version number includes the following information:</p> <ul> <li>The build date.</li> <li>A build identification number.</li> <li>A package identification string.</li> <li>The GitSHA for the build.</li>
</ul>
<h2>EXIT STATUS</h2>
<p>0 - Success</p>
<p>1 - Failure has occurred</p> <h2>EXAMPLES</h2>
<p>Get current HTCondor installation's version and platform information:</p> 
<pre>$ condor_version
</pre>
<p>Get current machine's computer architecture:</p> 
<pre>$ condor_version -arch
</pre>
<h2>SEE ALSO</h2>
<p>None</p> <h2>AVAILABILITY</h2>
<p>Linux, MacOS, Windows</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
