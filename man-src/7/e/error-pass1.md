---
title: "error::pass1(7)"
name: "error-pass1"
section: "7"
letter: "e"
url: "/docs/linux/man/7-error-pass1/"
description: "error::pass1 – systemtap pass-1 errors"
---

<p>error::pass1 – systemtap pass-1 errors</p>
 <h2>DESCRIPTION</h2>
<p>Errors that occur during pass 1 (parsing) usually mean a basic syntax error of some sort occurred in the systemtap script. There are several classes of problems possible:</p>

<dl> 
<dt>plain syntax error</dt> 
<dd>The systemtap script parser detects a large variety of errors, such as missing operands, bad punctuation. It tries to list what kinds of tokens it was expecting to see, and will show the region of the source code with the problem. Please review the <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1) man page and/or the tutorial, to correct the script's syntax.  </dd> 
<dt>grammar ambiguities</dt> 
<dd>There is at least one known ambiguity in the systemtap grammar. It relates to the optionality of <i>;</i> (semicolon) separators between statements, and the <i>++</i> and <i>--</i> increment/decrement operators. If the parser indicates an error, consider adding some explicit <i>;</i> separators between nearby statements and try again.  </dd> 
<dt>missing command line arguments</dt> 
<dd>A systemtap script that uses the <i>$N</i> and <i>@N</i> constructs for substituting in command-line options may fail if not enough options were given on the stap command line.  </dd> 
<dt>compatibility changes</dt> 
<dd>Some versions of systemtap have changed the language incompatibly, for example by adding the try/catch keywords for exception handling. In such cases, rerun systemtap with the <i>--compatibility=VERSION</i> option, substituting the last systemtap version where your script was known to work. You may also check the release-history NEWS file for compatibility changes.  </dd>
</dl> <h2>GATHERING MORE INFORMATION</h2>
<p>Increasing the verbosity of pass-1 with an option such as <i>--vp 1</i> can help pinpoint the problem.</p>
 <h2>SEE ALSO</h2>
<pre><i>stap</i>(1),
<i>error::reporting</i>(7stap)</pre>
