---
title: "SmtEngine(3)"
name: "smtengine"
section: "3"
letter: "s"
url: "/docs/linux/man/3-smtengine/"
description: "SmtEngine – the primary interface to CVC4's theorem-proving capabilities"
---

<p>SmtEngine – the primary interface to CVC4's theorem-proving capabilities</p> <h2>DESCRIPTION</h2>
<p><b>SmtEngine</b> is the main entry point into the CVC4 theorem prover API.</p>
 <h2>SMTENGINE OPTIONS</h2>
<p>The SmtEngine is in charge of setting and getting information and options. Numerous options are available via the <i>SmtEngine::setOption()</i> call. <i>SmtEngine::setOption()</i> and <i>SmtEngine::getOption()</i> use the following option keys.</p>

 <dl> 
<dt><i>COMMON OPTIONS</i></dt> 
<dd>$ <p>$</p> </dd>
</dl> 
 <h2>VERSION</h2>
<p>This manual page refers to <b>CVC4</b> version CVC4_RELEASE_STRING.</p> <h2>BUGS</h2>
<p>An issue tracker for the CVC4 project is maintained at <b>https://github.com/CVC4/CVC4/issues</b>.</p> <h2>AUTHORS</h2>
<p><b>CVC4</b> is developed by a team of researchers at Stanford University and the University of Iowa. See the AUTHORS file in the distribution for a full list of contributors.</p> <h2>SEE ALSO</h2>
<p><b>libcvc4</b>(3), <b>libcvc4parser</b>(3)</p>
<p>Additionally, the CVC4 wiki contains useful information about the design and internals of CVC4. It is maintained at <b>http://cvc4.cs.stanford.edu/wiki/</b>.</p>
