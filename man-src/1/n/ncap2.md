---

title: "ncap2(1)"
name: "ncap2"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ncap2/"
description: "ncap2 – netCDF Arithmetic Processor, Next Generation"
---

<p>ncap2 – netCDF Arithmetic Processor, Next Generation</p> <h2>SYNTAX</h2>
<p>ncap2 [-3] [-4] [-5] [-6] [-7] [-A] [--bfr <i>sz_byt</i>]<i>[-C]</i>[-c]<i>[-D</i> <i>dbg_lvl</i>] [-F] [--fl_fmt=fmt] [-f] [--gaa <i>att_name=</i> <i>att_val</i>]] [--gad <i>att1</i>[,...]] [-H] [-h] [--hdf] [--hdr_pad <i>sz_byt</i>]<i>[--hpss_try]</i> [-l <i>path</i>] [--no_tmp_fl] [-O] [-o <i>output-file</i>] [-p <i>path</i>] [-R] [-r] [--ram_all] [-S <i>script-file</i>]<i>[-s</i> <i>script</i>]<i>[-t</i> <i>thr_nbr</i>]<i>[--uio]</i>[-v <i>var</i>[,...]] <i>[ input-file ]</i> <i>output-file</i></p> <h2>DESCRIPTION</h2>
<p><b>ncap2</b> supersedes and is backwards-compatible with <b>ncap</b> which is now deprecated. Both operators arithmetically process netCDF files. The primary <b>ncap2</b> documentation is currently the sample script &lt;http://nco.sf.net/ncap2.in&gt; The remainder of this manpage is identical to the <b>ncap</b> manpage.</p>
<p>The processing instructions are contained either in the <b>NCO</b> script file <b>fl.nco</b> or in a sequence of command line arguments. The options <b>-s</b> (or long options <b>--spt</b> or <b>--script)</b> are used for in-line scripts and <b>-S</b> (or long options <b>--fl_spt</b> or <b>--script-file)</b> are used to provide the filename where (usually multiple) scripting commands are pre-stored. <b>ncap2</b> was written to perform arbitrary albebraic transformations of data and archive the results as easily as possible. Missing values are treated correctly. The results of the algebraic manipulations are called <i>derived fields.</i></p>
<p>Unlike the other operators, <b>ncap2</b> does not accept a list of variables to be operated on as an argument to <b>-v.</b> Rather, the <b>-v</b> switch takes no arguments and indicates that <b>ncap2</b> should output <i>only</i> user-defined variables. <b>ncap2</b> does not accept or understand the <b>-x</b> switch.</p> <h2>EXAMPLES</h2>
<p>Compute the square of variable <b>T</b></p>
<p>ncap2 -s &quot;T2=T*T&quot; in.nc out.nc</p>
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
