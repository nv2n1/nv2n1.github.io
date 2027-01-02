---
title: "ecattominc(1)"
name: "ecattominc"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecattominc/"
description: "ecattominc – convert an ecat format file (version 6.x or 7.x) to a minc format file"
---

<p>ecattominc – convert an ecat format file (version 6.x or 7.x) to a minc format file</p> <h2>SYNOPSIS</h2>
<p>ecattominc [&lt;options&gt;] &lt;infile&gt; &lt;outfile.mnc&gt;</p><p>ecattominc [-help]</p><h2>DESCRIPTION</h2>
<p><i>ecattominc</i> will convert an ecat data file (version 6.x or 7.x) to a minc file format Unless the <b>-small_header</b> option is specified, <b>ecattominc</b> will conserve the maximum information from the ecat header and subheader fields which will be respectively stored as attributes of the ecat-main and ecat-subhdr minc variables. By default the whole 3D or 4D volume is converted, however, <b>ecattominc</b> allows for the selection of slice and frame ranges to be copied. The voxel values of the generated minc file are decay corrected, unless the <b>nodecay_correct</b> flag is specified. Finally, blood data file can be inserted within the minc file with the <b>-bloodfile</b> option.</p> <h2>OPTIONS</h2>
<p>Note that options can be specified in abbreviated form (as long as they are unique) and can be given anywhere on the command line.</p> <h2>General options</h2>
<dl> 
<dt><i>-byte:</i> Write out data as bytes (default).</dt> 
 
<dt><i>-short:</i> Write out data as short integers.</dt> 
 
<dt><i>-clobber:</i> Overwrite existing file.</dt> 
 
<dt><i>-noclobber:</i> Don't overwrite existing file (default).</dt> 
 
<dt><i>-verbose:</i> List files as they are converted (default)</dt> 
 
<dt><i>-quiet:</i> Do not list files as they are converted.</dt> 

</dl> <h2>Command specific options</h2>
<p><i>-decay_correct:</i> Do decay correction on images (default).</p>
<dl> 
<dt><i>-nodecay_correct:</i> Don't do decay correction.</dt> 
 
<dt><i>-slices:</i>Range of slices to copy (counting from 0).</dt> 
<dd>Default value: -2147483648 -2147483648</dd> 
<dt><i>-frames:</i> Range of frames to copy (counting from 0).</dt> 
<dd>Default value: -2147483648 -2147483648</dd> 
<dt><i>-frame:</i> Single frame to copy (counting from 0).</dt> 
<dd>Default value: -2147483648</dd> 
<dt><i>-small_header:</i> Copy only basic header information.</dt> 
 
<dt><i>-all_header:</i> Copy all header information (default).</dt> 
 
<dt><i>-bloodfile:</i> Insert blood data from this file.</dt> 

</dl> <h2>Generic options for all commands</h2>
<dl> 
<dt><i>-help:</i> Print summary of command-line options and abort</dt> 

</dl> <h2>KNOWN BUGS</h2>
<p>No bug listed so far :=)</p> <h2>SEE ALSO</h2>
<p>minctoecat(1), rawtominc(1), minctoraw(1), dicomtominc(1)</p> <h2>AUTHOR</h2>
<p>Peter Neelin and Anthonin Reilhac (anthonin.reilhac@cermep.fr)</p> <h2>COPYRIGHTS</h2>
<p>Copyrights 2005 by Peter Neelin</p>
