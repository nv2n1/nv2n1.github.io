---
title: "UR::Exit(3)"
name: "ur-exit"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-exit/"
description: "UR::Exit – methods to allow clean application exits."
---

<p>UR::Exit – methods to allow clean application exits.</p> <h2>SYNOPSIS</h2>
<pre><code>  UR::Exit-&gt;exit_handler(\&amp;mysub);
  UR::Exit-&gt;clean_exit($value);</code></pre><h2>DESCRIPTION</h2>
<p>This module provides the ability to perform certain operations before an application exits.</p> <h2>METHODS</h2>
<p>These methods provide exit functionality.</p>
<dl> 
<dt>exit_handler</dt> 
<dd> <pre>  UR::Exit-&gt;exit_handler(\&amp;mysub);
    </pre> <p>Specifies that a given subroutine be run when the application exits. (Unimplimented!)</p> </dd> 
<dt>clean_exit</dt> 
<dd> <pre>  UR::Exit-&gt;clean_exit($value);
    </pre> <p>Exit the application, running all registered subroutines. (Unimplimented! Just exits the application directly.)</p> </dd> 
<dt>death</dt> 
<dd>Catch any die or warn calls. This is a universal place to catch die and warn if debugging.</dd> 
<dt>warning</dt> 
<dd>Give more informative warnings.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>UR</b>(3), <b><a href="/docs/linux/man/3-carp/">Carp</a></b>(3)</p>
