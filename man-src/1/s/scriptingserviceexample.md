---
title: "scriptingserviceexample(1)"
name: "scriptingserviceexample"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scriptingserviceexample/"
description: "scriptingserviceexample – Example client script for the Scripting Service"
---

<p><code>scriptingserviceexample</code> – Example client script for the Scripting Service</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>scriptingserviceexample</code></td> <td>[ID]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>scriptingserviceexample</code> is a small shell script providing an example of how to use the scripting service PU and PE: it first creates a temporary directory with a name created from the given unique ID. In this directory, an input directory is created containing two files: an example input file &quot;my-input.data&quot; and a run script &quot;ssrun&quot; (the run script is written by echo commands within scriptingserviceexample). The input directory is archived by Tar/GZip and provided to scriptingclient as input file. scriptingclient distributes the input to a Scripting PE, which unpacks the archive and executes &quot;ssrun&quot;. &quot;ssrun&quot; gets the name of an output archive as its first argument; this archive is created by the example script and contains an example output file &quot;my-output.data&quot;. The output archive is transferred back to the PU. Finally, scriptingserviceexample dumps the content of &quot;my-output.data&quot;. <br/> <code>scriptingserviceexample</code> can be taken as an example to do something more useful with the scripting service: for example, simulation input could be packaged with a script actually executing a simulation program on the input and archiving the results. Then, the scripting service can be used to distribute a set of simulation runs to a pool of processing nodes. <br/> Important note on security: the scripting service does not include any security features yet. That is, arbitrary scripts will be executed. Without modifications (for example signatures), do NOT use it outside of a controlled environment!</p> <h2>ARGUMENTS</h2>
<p>The following options are available:</p>
<dl> 
<dt>ID</dt> 
<dd>Gives an unique identifier for the example run, for example: 1234.</dd>
</dl> <h2>SEE ALSO</h2>
<p>For a detailed introduction to RSerPool, see: <br/> https://duepublico.uni-duisburg-essen.de/servlets/DerivateServlet/Derivate-16326/Dre2006_final.pdf</p>
<p>Thomas Dreibholz's RSerPool Page: <br/> https://www.nntb.no/~dreibh/rserpool/</p>
