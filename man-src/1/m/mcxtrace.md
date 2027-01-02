---
title: "mcxtrace(1)"
name: "mcxtrace"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mcxtrace/"
description: "mcxtrace Compiler of the mcxtrace xray ray-trace simulation package"
---

<p><b>mcxtrace</b> Compiler of the mcxtrace xray ray-trace simulation package</p> <h2>SYNOPSIS</h2>
<pre><code>mcxtrace [-o file] [-I dir1 ...] [-t] [-p] [-v] [–no-main] [–no-runtime] [–verbose] file</code></pre><h2>DESCRIPTION</h2>
<p>The compiler for the mcxtrace instrument definition is invoked by typing a command of the form mcxtrace name.instr in a shell or command prompt. This will read the beamline definition name.instr which is written in the mcxtrace meta-language. The compiler will translate the instrument definition into a Monte Carlo simulation program provided in ISO-C. The output is by default written to a file in the current directory with the same name as the instrument file, but with extension .c rather than .instr. This can be overridden using the -o option as follows: mcxtrace -o code.c name.instr which gives the output in the file code.c. A single dash - may be used for both input and output filename to represent standard input and standard output, respectively. The default component search list is usually defined by the environment variable MCXTRACE (default is /usr/share/mcxtrace/resources).</p>
<p>Often, it will be more convenient to use the front-end program mxgui or mxrun. These front-ends will compile and run the simulations automatically.</p>
<p>The usual instrument syntax is:</p>
<dl> 
 
<dd> <pre>DEFINE INSTRUMENT name(parameters)
DECLARE %{
  <i>// C_code</i>
%}
INITIALIZE %{
  <i>// C_code</i>
%}
TRACE
COMPONENT name = comp(parameters)
WHEN (condition)
AT (...) [RELATIVE reference
{ROTATED {RELATIVE reference }
EXTEND %{
  <i>// C_code</i>
%}
FINALLY %{
  <i>// C_code</i>
%}
END
    </pre> </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-o FILE –output-file=FILE</b></dt> 
<dd>Place C output in file FILE.</dd> 
<dt><b>-I DIR –search-dir=DIR</b></dt> 
<dd>Append DIR to the component search list.</dd> 
<dt><b>-t –trace</b></dt> 
<dd>Enable `trace' mode for instrument display.</dd> 
<dt><b>-v –version</b></dt> 
<dd>Prints mcxtrace version.</dd> 
<dt><b>–no-main</b></dt> 
<dd>Do not create main(), for external embedding.</dd> 
<dt><b>–no-runtime</b></dt> 
<dd>Do not embed run-time libraries.</dd> 
<dt><b>–verbose</b></dt> 
<dd>Display compilation process steps.</dd> 
<dt><b>–source</b></dt> 
<dd>Embed the instrument source code in executable.</dd>
</dl> <h2>FILES</h2>
<p>/usr/share/mcxtrace/resources /usr/share/mcxtrace/tools/Python/mccodelib/mccode_config.json ~/.mcxtrace/mccode_config.json http://www.mcxtrace.org</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Translate the <i>Test_SX</i> example (Single crystal diffraction) into C</dt> 

</dl>
<ul> <li>mcxtrace Test_SX.instr</li> <li>gcc Test_SX.instr -o Test_SX.out -lm</li>
</ul> <h2>AUTHORS</h2>
<p>mcxtrace Team (mcxtrace.org)</p> <h2>SEE ALSO</h2>
<p>mcxtrace(1), mxdoc(1), mxplot(1), mxrun(1), mxgui(1), mxdisplay(1)</p> <h2>AUTHORS</h2>
<p>MCXTRACE xray Ray Tracing Team.</p>
