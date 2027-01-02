---
title: "jigit-mkimage(1)"
name: "jigit-mkimage"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jigit-mkimage/"
description: "jigit-mkimage – Create an ISO image from jigdo files"
---

<p>jigit-mkimage – Create an ISO image from jigdo files</p> <h2>SYNOPSIS</h2>
<p>jigit-mkimage -j jigdo -t template [options]...</p><p>jigit-mkimage -t template -z [options]...</p><p>jigit-mkimage -f md5-list -t template -M missing-list [options]...</p><p>jigit-mkimage -F sha256-list -t template -M missing-list [options]...</p><h2>DESCRIPTION</h2>
<p>jigit-mkimage knows how to parse a jigdo template file, commonly used when creating Debian CDs and DVDs. It can be used to actually convert a template file and associated files into an ISO image (hence the name jigit-mkimage), or with some command line options it will output useful information about the template file instead.</p>
<dl> 
<dt><b>-t template file</b></dt> 
<dd>The jigdo .template file is the most important thing that jigit-mkimage needs, and must be specified for all operations.</dd> 
<dt><b>-j jigdo file</b></dt> 
<dd>The jigdo .jigdo file will normally acompany the .template file. To rebuild the image you must specify <b>at least</b> one of the jigdo file and an MD5 file (<b>-f</b>).</dd> 
<dt><b>-f MD5 file</b></dt> 
<dd>A file listing files available locally and their MD5 sums, in the same format as used by genisoimage:  </dd>
</dl> <pre>MD5sum   File size  Path
32 chars 12 chars   to end of line</pre> <p>The MD5sum must be written in standard hexadecimal notation, the file size must list the size of the file in bytes, and the path must list the absolute path to the file. For example:</p>

<pre>00006dcd58ff0756c36d2efae21be376         14736  /mirror/debian/file1
000635c69b254a1be8badcec3a8d05c1        211822  /mirror/debian/file2
00083436a3899a09633fc1026ef1e66e         22762  /mirror/debian/file3</pre>
<p>A SHA256 file uses a similar format, but needs more space for the bigger checksum output (64 characters rather than 32).</p>
<p>To rebuild an image you must specify <b>at least</b> one of the MD5/SHA256 file and a jigdo file (<b>-j</b>).</p>
<dl> 
<dt><b>-m item=path</b></dt> 
<dd>Used in conjunction with a jigdo file; specify where jigit-mkimage should look on the local filesystem to find the files it needs to make an image. (e.g. &quot;Debian=/mirror/debian&quot;).</dd> 
<dt><b>-M missing file</b></dt> 
<dd>If you're not sure if you have all the files needs to create an image, specify <b>both</b> the jigdo file and an MD5/SHA256 file along with the template file and -M &lt;file&gt;. jigit-mkimage will check to see that all the files are available <b>instead of</b> building the image. Any files that are missing will be listed in the file specified here. See jigit for usage examples.</dd> 
<dt><b>-v</b></dt> 
<dd>Make jigit-mkimage more verbose. Additional -v arguments will make it more verbose again. Default level is 0 (almost no output). 1 will print progress in % while the image is being created; 2 will list every file and data block that is appended to the image.</dd> 
<dt><b>-l logfile</b></dt> 
<dd>jigit-mkimage will normally write to stderr when it reports progress. Specify a logfile (or /dev/null) if you want it elsewhere.</dd> 
<dt><b>-O</b></dt> 
<dd>Skip checking the validity of specified jigdo files. jigit-mkimage will normally check for the &quot;JigsawDownload&quot; header as a sanity check, but some very old jigdo files produced by Debian pre-dated the addition of this header.</dd> 
<dt><b>-o outfile</b></dt> 
<dd>jigit-mkimage will normally write the ISO image to stdout, ready for piping into cdrecord or to iso-image.pl. Specify an output filename if you want it written to disk instead.</dd> 
<dt><b>-q</b></dt> 
<dd>jigit-mkimage will normally check the MD5/SHA256 sum of every file it reads and writes, and will fail if it finds any mismatches. Specify <b>-q</b> to tell it not to. This will normally run more quickly, but can leave you with a broken image so is <b>POTENTIALLY</b> <b>DANGEROUS</b>. Use with care!</dd> 
<dt><b>-s start offset</b></dt> 
<dd>Rather than start at the beginning of the image, skip to the specified offset and start output there. Probably only useful in iso-image.pl when resuming a download. Specifying a non-zero offset also implies <b>-q</b>, as it's difficult to check MD5/SHA256 sums when you're not checking the whole image. <b>-e end offset</b> Rather than end at the end of the image, stop at the specified offset. Probably only useful in iso-image.pl when resuming a download. Specifying an end offset also implies <b>-q</b>, as it's difficult to check MD5/SHA256 sums when you're not checking the whole image.</dd> 
<dt><b>-z</b></dt> 
<dd>Simply parse the template file and print the size of the image that would be generated, in bytes. Only needs the template file to be specified, any other arguments will ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>jigit-mkimage -f MD5 -j test.jigdo -t test.template -M missing</b></dt> 
<dd>Read in the files MD5, test.jigdo and test.template and check if all the needed files are available. If any are missing, list them in missing.</dd> 
<dt><b>jigit-mkimage -z -t test.template</b></dt> 
<dd>Find out how big the ISO image would be from expanding test.template.</dd> 
<dt><b>jigit-mkimage -v -f MD5 -t test.template -o test.iso</b></dt> 
<dd>Build the iso image in test.iso, using files listed in MD5 to fill in what's needed by the template file test.template. Show progress as the image is built.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-jigdo-file/">jigdo-file</a></b>(1), <b>jigit</b>(1), <b>jigsum</b>(1) and <b>jigdump</b>(1).</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004-2019 Steve McIntyre (steve@einval.com)</p>
<p>jigit-mkimage may be copied under the terms and conditions of version 2 of the GNU General Public License, as published by the Free Software Foundation (Cambridge, MA, USA).</p> <h2>AUTHOR</h2>
<p>Written by Steve McIntyre (steve@einval.com)</p>
