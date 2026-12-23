---

title: "ps2epsi(1)"
name: "ps2epsi"
section: "1"
letter: "p"
url: "/docs/linux/man/1-ps2epsi/"
description: "ps2epsi – generate conforming Encapsulated PostScript"
---

<p>ps2epsi – generate conforming Encapsulated PostScript</p> <h2>SYNOPSIS</h2>
<pre><code>ps2epsi infile.ps [ outfile.epsi ]
    (Unix)
  
  ps2epsi infile.ps [ outfile.epi ] (DOS)</code></pre><h2>DESCRIPTION</h2>
<p><b>ps2epsi</b> uses <b><a href="/docs/linux/man/1-gs/">gs</a></b>(1) to process a <b>PostScript</b>(tm) file and generate as output a new file which conforms to Adobe's <b>Encapsulated</b> <b>PostScript Interchange</b> (EPSI) format. EPSI is a special form of encapsulated PostScript (EPS) which adds to the beginning of the file in the form of PostScript comments a bitmapped version of the final displayed page. Programs which understand EPSI (usually word processors or DTP programs) can use this bitmap to give a preview version on screen of the PostScript. The displayed quality is often not very good (e.g., low resolution, no colours), but the final printed version uses the real PostScript, and thus has the normal PostScript quality.</p> <h2>USAGE</h2>
<p>On Unix systems invoke <b>ps2epsi</b> like this:</p>
<p>	<b>ps2epsi</b> <i>infile.ps</i> [ <i>outfile.epsi</i> ]</p>
<p>where &quot;infile.ps&quot; is the input file and &quot;outfile.epsi&quot; is the resulting EPSI file. If the output filename is omitted, it is generated from the input filename. When a standard extension (&quot;.ps&quot;, &quot;.cps&quot;, &quot;.eps&quot; or &quot;.epsf&quot;) is used, it is replaced with the output extension &quot;.epsi&quot;. On DOS systems the command is:</p>
<p>	<b>ps2epsi</b> <i>infile.ps outfile.epi</i></p>
<p>where &quot;infile.ps&quot; is the original PostScript file, and &quot;outfile.epi&quot; is the name of the output file.</p> <h2>LIMITATIONS</h2>
<p>Not every PostScript file can be encapsulated successfully, because there are restrictions on what PostScript constructs a correct encapsulated file may contain. <b>ps2epsi</b> does a little extra work to try to help encapsulation, and it automatically calculates the bounding box required for all encapsulated PostScript files, so most of the time it does a pretty good job. There are certain to be cases, however, where the encapsulation does not work because of the content of the original PostScript file.</p> <h2>COMPATIBILITY</h2>
<p>The <b>Framemaker</b> DTP system is one application which understands EPSI files, and <b>ps2epsi</b> has been tested on a number of PostScript diagrams from a variety of sources, using Framemaker 3.0 on a Sun workstation. Framemaker on other platforms should be able to use these files, although I have not been able to test this.</p> <h2>FILES</h2>
<table> <tr> <td>ps2epsi</td> <td>Unix shell script</td> </tr> <tr> <td>ps2epsi.bat</td> <td>DOS batch file</td> </tr> <tr> <td>ps2epsi.ps</td> <td>the Ghostscript program which does the work</td> </tr>
</table><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gs/">gs</a></b>(1)</p> <h2>VERSION</h2>
<p>This document was last revised for Ghostscript version 10.04.0. However, the content may be obsolete, or inconsistent with ps2epsi.txt.</p> <h2>AUTHOR</h2>
<p>George Cameron</p>
