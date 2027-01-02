---
title: "latexmlc(1)"
name: "latexmlc"
section: "1"
letter: "l"
url: "/docs/linux/man/1-latexmlc/"
description: "\"latexmlc\" – An omni-executable for LaTeXML, capable of stand-alone, socket-server and web service conversion. Supports both core processing and post-processing."
---

<p>&quot;latexmlc&quot; – An omni-executable for LaTeXML, capable of <br/> stand-alone, socket-server and web service conversion. <br/> Supports both core processing and post-processing.</p> <h2>SYNOPSYS</h2>
<p>See the OPTIONS section in LaTeXML::Common::Config for usage information.</p> <h2>DESCRIPTION</h2>
<p>latexmlc provides a client which automatically sets up a LaTeXML local server <br/> if necessary (via latexmls).</p>

<pre>  If such server already exists, the client proceeds to communicate normally.
  A stand-alone conversion (the default) can also be requested via --expire=-1
</pre> <h2>SEE ALSO</h2>
<p>LaTeXML::Common::Config</p>
