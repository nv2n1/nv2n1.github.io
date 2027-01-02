---
title: "srec_cmp(1)"
name: "srec_cmp"
section: "1"
letter: "s"
url: "/docs/linux/man/1-srec_cmp/"
description: "srec_cmp – compare two EPROM load files for equality"
---

<p>srec_cmp – compare two EPROM load files for equality</p> <h2>SYNOPSIS</h2>
<pre><code>srec_cmp [ option... ] filename...
srec_cmp -Help
srec_cmp -VERSion</code></pre><h2>DESCRIPTION</h2>
<p>The <i>srec_cmp</i> program is used to compare two EPROM load files for equality. This comparison is performed irrespective of the load order of the data in each of the files.</p> <h2>INPUT FILE SPECIFICATIONS</h2>
<p>Input may be qualified in two ways: you may specify a data file or a data generator. format and you may specify filters to apply to them. An input file specification looks like this:</p>
<p><i>data‐file</i> [ <i>filter</i> ... ]
<br/>
<i>data‐generator</i> [ <i>filter</i> ... ]</p> <h3>Data Files</h3>
<p>Input from data files is specified by file name and format name. An input file specification looks like this:</p>
<p><i>filename</i> [ <i>format</i> ][ -ignore‐checksums ]</p><p>The default format is Motorola S‐Record format, but <i>many</i> others are also understood.</p><h3>Data Generators</h3>
<p>It is also possible to generate data, rather than read it from a file. You may use a generator anywhere you could use a file. An input generator specification looks like this:</p>
<p><b>-GENerate</b> <i>address‐range</i> <b>-</b><i>data‐source</i></p><p>Generators include random data and various forms of constant data.</p><h3>Common Manual Page</h3>
<p>See <i>srec_input</i>(1) for complete details of input specifiers. This description is in a separate manual page because it is common to more than one SRecord command.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<dl> 
<dt><b>@</b><i>filename</i></dt> 
<dd>The named text file is read for additional command line arguments. Arguments are separated by white space (space, tab, newline, <i>etc</i>). There is no wildcard mechanism. There is no quoting mechanism. Comments, which start with '<b>#</b>' and extend to the end of the line, are ignored. Blank lines are ignored.</dd> 
<dt><b>-Help</b></dt> 
<dd>Provide some help with using the <i>srec_cmp</i> program.</dd> 
<dt><b>-IGnore_Checksums</b></dt> 
<dd>The <b>-IGnore‐Checksums</b> option may be used to disable checksum validation of input files, for those formats which have checksums at all. Note that the checksum values are still read in and parsed (so it is still an error if they are missing) but their values are not checked. Used after an input file name, the option affects that file alone; used anywhere else on the command line, it applies to all following files.</dd> 
<dt><b>-Enable_Sequence_Warnings</b></dt> 

</dl>
<p>This option may be used to enable warnings about input files where the data records are not in strictly ascending address order. Only one warning is issued per input file. This is the default.</p><p><b>Note:</b> the output of <i>srec_cat</i>(1) is always in this order.</p>
<p><b>Note:</b> This option must be used <i>before</i> the input file. This is because if there are several files on the command line, each may need different settings. The setting remains in force until the next <b>-Disable_Sequence_Warnings</b> option.</p> <dl> 
<dt><b>-Disable_Sequence_Warnings</b></dt> 

</dl>
<p>This option may be used to disable warnings about input files where the data records are not in strictly ascending address order.</p><p><b>Note:</b> This option must be used <i>before</i> the offending input file. This is because if there are several files on the command line, each may need different settings. The setting remains in force until the next <b>-Ensable_Sequence_Warnings</b> option.</p> <dl> 
<dt><b>-redundant‐bytes=</b><i>value</i></dt> 

</dl>
<p>Use this option to permit a file to contain redundant values for some memory locations. The default is for this condition to be a warning.</p><dl> 
<dt>ignore</dt> 
<dd>No warning or error is issued whena redundant settings are detected.</dd> 
<dt>warning</dt> 
<dd>A warning is issued when a redundant settings are observed, the warning includes the problematic address.</dd> 
<dt>error</dt> 
<dd>A fatal error is issued when a redundant settings are observed, the fatal error message includes the problematic address and byte value.</dd>
</dl> <dl> 
<dt><b>-contradictory‐bytes=</b><i>value</i></dt> 

</dl>
<p>Use this option to permit a file to contain contradictory values for some memory locations. The last value in the input(s) will be used. The default is for this condition to be a fatal error.</p><dl> 
<dt>ignore</dt> 
<dd>No warning or error is issued when contradictory setting is detected.</dd> 
<dt>warning</dt> 
<dd>A warning is issued when a vontradictory settings are observed, the warning includes the problematic address, and values.</dd> 
<dt>error</dt> 
<dd>A fatal error is issued when contradictory settings are observed, the fatal error message includes the problematic address and byte values.</dd>
</dl> <dl> 
<dt><b>-VERSion</b></dt> 
<dd>Print the version of the <i>srec_cmp</i> program being executed.</dd> 
<dt><b>-Verbose</b></dt> 
<dd>This option may be used to obtain more information about how and where the two files differ. Please note that this takes longer, and the output can be voluminous.</dd>
</dl>
<p>All other options will produce a diagnostic error.</p>
<p>All options may be abbreviated; the abbreviation is documented as the upper case letters, all lower case letters and underscores (_) are optional. You must use consecutive sequences of optional letters.</p>
<p>All options are case insensitive, you may type them in upper case or lower case or a combination of both, case is not important.</p>
<p>For example: the arguments “-help”, “-HEL” and “-h” are all interpreted to mean the <b>-Help</b> option. The argument “-hlp” will not be understood, because consecutive optional characters were not supplied.</p>
<p>Options and other command line arguments may be mixed arbitrarily on the command line. <br/>
</p>
<p>The GNU long option names are understood. Since all option names for <i>srec_cmp</i> are long, this means ignoring the extra leading “-”. The “<b>--</b><i>option</i><b>=</b><i>value</i>” convention is also understood. <br/>
</p> <h2>EXIT STATUS</h2>
<p>The <i>srec_cmp</i> command will exit with a status of 1 on any error. The <i>srec_cmp</i> command will only exit with a status of 0 if there are no errors.</p> <h2>EXAMPLE</h2>
<p>A common use for the <i>srec_cmp</i> command is to verify that a particular signature is present in the code. In this example, the signature is in a file called “signature[rq], and the EPROM image is in a file called “image[rq]. We assume they are both Motorola S‐Record format, although this will work for all formats:</p>

<p>srec_cmp signature image -crop -within signature</p>
<p>The signature need not be at the start of memory, nor need it be one single contiguous piece of memory. In the above example, the portions of the image which have the same address range as the signature are compared with the signature.</p> <h2>COPYRIGHT</h2>
<p><i>srec_cmp</i> version 1.64 <br/> Copyright (C) 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014 Peter Miller <br/>
</p>
<p>The <i>srec_cmp</i> program comes with ABSOLUTELY NO WARRANTY; for details use the '<i>srec_cmp -VERSion License</i>' command. This is free software and you are welcome to redistribute it under certain conditions; for details use the '<i>srec_cmp -VERSion License</i>' command. <br/>
</p> <h2>MAINTAINER</h2>
<table> <tr> <td>Scott Finneran</td> <td style="text-align: right;">E‐Mail:</td> <td>scottfinneran@yahoo.com.au</td> </tr> <tr> <td>Peter Miller</td> <td style="text-align: right;">E‐Mail:</td> <td>pmiller@opensource.org.au</td> </tr>
</table>
