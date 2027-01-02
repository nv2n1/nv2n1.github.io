---
title: "hierarch28(1)"
name: "hierarch28"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hierarch28/"
description: "hierarch28 – header conversion from ESO to standard FITS"
---

<p>hierarch28 – header conversion from ESO to standard FITS</p> <h2>SYNOPSIS</h2>
<pre><code>hierarch28 [options] &lt;FITS&gt; [table]</code></pre><h2>DESCRIPTION</h2>
<p><b>hierarch28</b> will convert keyword names in a FITS header to new names, using a user-provided ASCII conversion table. It is especially aimed at removing no-standard FITS features, such as the HIERARCH ESO keyword names.</p>
<p><b>hierarch28</b> can also perform a translation to the IRAF convention on the following four keywords: 'RA', 'DEC', 'UT' and 'LST'. IRAF requires these keywords to contain the string representation of their values, e.g. <br/> RA = ' 09:45:14.594' <br/> DEC = '-33:47:09.420' <br/> UT = ' 01:17:21.950' <br/> LST = ' 08:19:59.688'</p>
<p>The ESO standard (see http://archive.eso.org/dicb) defines these keywords as floating point values with the units degrees for RA/DEC and elapsed seconds since midnight for UT/LST.</p>
<p>In order to have this translation performed, add <br/> RA = RA <br/> DEC = DEC <br/> UT = UT <br/> LST = LST <br/> to the conversion table.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-g </b></dt> 
<dd>This option is used to generate default translation tables.</dd>
</dl> <h2>FILES</h2>
<p><b>hierarch28</b> expects a conversion table in input. Default name for this table is <i>table.conv</i> in the current working directory. Indicate another name for this file as last argument on the command-line. This ASCII file contains a list of keywords to replace, in the following format:</p>
<p># <br/> # Comment lines start with a hash '#' <br/> # Blank lines would be ignored <br/> # <br/> OLDKEYWORD1 = NEWKEYWORD1 <br/> OLDKEYWORD2 = NEWKEYWORD2 <br/> etc.</p>
<p>Input keywords are character strings, they may contain blanks. Example:</p>
<p>HIERARCH ESO DET DIT = DETDIT</p>
<p>One important restriction is that the new keyword name may not be longer than the initial one. The program will complain that it cannot achieve search and replace if this is the case.</p> <h2>IMPORTANT</h2>
<p>This programs achieves maximal speed to operate because it modifies the input file directly. Be aware that using <b>hierarch28</b> on a file will modify its contents in an irreversible way!</p>
