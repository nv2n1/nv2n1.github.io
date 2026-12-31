---

title: "nco(1)"
name: "nco"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nco/"
description: "NCO – netCDF Operators"
---

<p>NCO – netCDF Operators</p> <h2>SYNTAX</h2>
<p>operator [ <i>options</i>] <i>input-files</i> <i>output-file</i></p> <h2>DESCRIPTION</h2>
<p>The netCDF Operators, or <b>NCO</b> are a suite of programs known as <i>operators</i>. Each operator is a standalone, command line program which is executed at the UNIX shell-level like, e.g., <b>ls</b> or <b>mkdir</b>. The operators take netCDF (&lt;http://www.unidata.ucar.edu/packages/netcdf&gt;) files as input, then perform a set of operations (e.g., deriving new data, averaging, hyperslabbing, or metadata manipulation) and produce a netCDF file as output. The operators are primarily designed to aid manipulation and analysis of gridded scientific data. The single command style of <b>NCO</b> allows users to manipulate and analyze files interactively and with simple scripts, avoiding the overhead (and some of the power) of a higher level programming environment. The <b>NCO Users Guide</b> illustrates their use with examples from the field of climate modeling and analysis.</p>
<p>The available <i>operators</i> are:</p>

<p><b>ncap2</b>, netCDF Arithmetic Processor</p>
<p><b>ncatted</b>, netCDF Attribute Editor</p>
<p><b>ncbo</b>, netCDF Binary Operator (includes <b>ncadd</b>, <b>ncsubtract</b>, <b>ncmultiply</b>, <b>ncdivide</b>)</p>
<p><b>nces</b>, netCDF Ensemble Averager</p>
<p><b>ncecat</b>, netCDF Ensemble Concatenator</p>
<p><b>ncflint</b>, netCDF File Interpolator</p>
<p><b>ncks</b>, netCDF Kitchen Sink</p>
<p><b>ncpdq</b>, netCDF Permute Dimensions Quickly, Pack Data Quietly</p>
<p><b>ncra</b>, netCDF Record Averager</p>
<p><b>ncrcat</b>, netCDF Record Concatenator</p>
<p><b>ncrename</b>, netCDF Renamer</p>
<p><b>ncwa</b>, netCDF Weighted Averager.</p><p>(Note that the &quot;averagers&quot; are misnamed because they perform many non-linear operations as well, e.g., total, minimum, maximum, RMS).</p><p>The operators are as general as netCDF itself: there are no restrictions on the contents of the netCDF file(s) used as input. <b>NCO</b>'s internal routines are completely dynamic and impose no limit on the number or sizes of dimensions, variables, and files. <b>NCO</b> is designed to be used both interactively and with large batch jobs. The default operator behavior is often sufficient for everyday needs, and there are numerous command line (i.e., run-time) options, for special cases. <b>NCO</b> works well on all modern operating systems.</p>
 <h2>AUTHOR</h2>
<p><b>NCO</b> manual pages written by Charlie Zender and originally formatted by Brian Mays.</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;http://sf.net/bugs/?group_id=3331&gt;.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 1995-present Charlie Zender <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p>The full documentation for <b>NCO</b> is maintained as a Texinfo manual called the <b>NCO Users Guide.</b> Because <b>NCO</b> is mathematical in nature, the documentation includes TeX-intensive portions not viewable on character-based displays. Hence the only complete and authoritative versions of the <b>NCO Users Guide</b> are the PDF (recommended), DVI, and Postscript versions at &lt;http://nco.sf.net/nco.pdf&gt;, &lt;http://nco.sf.net/nco.dvi&gt;, and &lt;http://nco.sf.net/nco.ps&gt;, respectively. HTML and XML versions are available at &lt;http://nco.sf.net/nco.html&gt; and &lt;http://nco.sf.net/nco.xml&gt;, respectively.</p>
<p>If the <b>info</b> and <b>NCO</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info nco</b></dd>
</dl>
<p>should give you access to the complete manual, except for the TeX-intensive portions.</p>
<p><b><a href="/docs/linux/man/1-ncap2/">ncap2</a></b>(1), <b><a href="/docs/linux/man/1-ncatted/">ncatted</a></b>(1), <b><a href="/docs/linux/man/1-ncbo/">ncbo</a></b>(1), <b>ncclimo</b>(1), <b><a href="/docs/linux/man/1-nces/">nces</a></b>(1), <b><a href="/docs/linux/man/1-ncecat/">ncecat</a></b>(1), <b><a href="/docs/linux/man/1-ncflint/">ncflint</a></b>(1), <b>ncz2psx</b>(1), <b><a href="/docs/linux/man/1-ncks/">ncks</a></b>(1), <b><a href="/docs/linux/man/1-nco/">nco</a></b>(1), <b><a href="/docs/linux/man/1-ncpdq/">ncpdq</a></b>(1), <b><a href="/docs/linux/man/1-ncra/">ncra</a></b>(1), <b><a href="/docs/linux/man/1-ncrcat/">ncrcat</a></b>(1), <b>ncremap</b>(1), <b><a href="/docs/linux/man/1-ncrename/">ncrename</a></b>(1), <b><a href="/docs/linux/man/1-ncwa/">ncwa</a></b>(1)</p>
 <h2>HOMEPAGE</h2>
<p>The <b>NCO</b> homepage at &lt;http://nco.sf.net&gt; contains more information.</p>
