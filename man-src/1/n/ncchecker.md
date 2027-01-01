---
title: "ncchecker(1)"
name: "ncchecker"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ncchecker/"
description: "ncchecker – netCDF Compliance Checker"
---

<p>ncchecker – netCDF Compliance Checker</p> <h2>SYNTAX</h2>
<p>ncchecker [-d <i>dbg_lvl</i>] [-i <i>drc_in</i>] [--tests= <i>tst_lst</i>] [-x] [-v <i>var_lst</i>] [--version ] <i>input-files</i></p>
 <h2>DESCRIPTION</h2>
<p><b>ncchecker</b> checks files for compliance with best practices rules and recommendations from various data and metadata standards bodies. These include the Climate &amp; Forecast (CF) Metadata Conventions and the NASA Dataset Interoperability Working Group (DIWG) recommendations. It reads <i>input-files</i> from <b>stdin,</b> or the command, performs checks requested in the <i>tests</i> option, if any (otherwise it performs all tests), and writes the results to <b>stdout.</b> Some standard <b>NCO</b> options are supported, including increasing the verbosity level with [-D <i>dbg_lvl</i>], excluding variables with [-x] variable subsetting with [-v <i>var_lst</i>], and printing the version with [--version]. The output contains counts of the location and number of failed tests, or prints &quot;SUCCESS&quot; for tests with no failures.</p>
 <h2>AUTHOR</h2>
<p><b>NCO</b> manual pages written by Charlie Zender.</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;http://sf.net/bugs/?group_id=3331&gt;.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2023-present Charlie Zender <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p>The full documentation for <b>NCO</b> is maintained as a Texinfo manual called the <b>NCO Users Guide.</b> Because <b>NCO</b> is mathematical in nature, the documentation includes TeX-intensive portions not viewable on character-based displays. Hence the only complete and authoritative versions of the <b>NCO Users Guide</b> are the PDF (recommended), DVI, and Postscript versions at &lt;http://nco.sf.net/nco.pdf&gt;, &lt;http://nco.sf.net/nco.dvi&gt;, and &lt;http://nco.sf.net/nco.ps&gt;, respectively. HTML and XML versions are available at &lt;http://nco.sf.net/nco.html&gt; and &lt;http://nco.sf.net/nco.xml&gt;, respectively.</p>
<p>If the <b>info</b> and <b>NCO</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info nco</b></dd>
</dl>
<p>should give you access to the complete manual, except for the TeX-intensive portions.</p>
<p><b><a href="/docs/linux/man/1-ncap/">ncap</a></b>(1), <b><a href="/docs/linux/man/1-ncap2/">ncap2</a></b>(1), <b><a href="/docs/linux/man/1-ncatted/">ncatted</a></b>(1), <b><a href="/docs/linux/man/1-ncbo/">ncbo</a></b>(1), <b>ncclimo</b>(1), <b><a href="/docs/linux/man/1-nces/">nces</a></b>(1), <b><a href="/docs/linux/man/1-ncecat/">ncecat</a></b>(1), <b><a href="/docs/linux/man/1-ncflint/">ncflint</a></b>(1), <b>ncz2psx</b>(1), <b><a href="/docs/linux/man/1-ncks/">ncks</a></b>(1), <b><a href="/docs/linux/man/1-nco/">nco</a></b>(1), <b><a href="/docs/linux/man/1-ncpdq/">ncpdq</a></b>(1), <b><a href="/docs/linux/man/1-ncra/">ncra</a></b>(1), <b><a href="/docs/linux/man/1-ncrcat/">ncrcat</a></b>(1), <b>ncremap</b>(1), <b><a href="/docs/linux/man/1-ncrename/">ncrename</a></b>(1), <b><a href="/docs/linux/man/1-ncwa/">ncwa</a></b>(1)</p>
 <h2>HOMEPAGE</h2>
<p>The <b>NCO</b> homepage at &lt;http://nco.sf.net&gt; contains more information.</p>
