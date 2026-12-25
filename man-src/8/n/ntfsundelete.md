---
title: "ntfsundelete(8)"
name: "ntfsundelete"
section: "8"
letter: "n"
url: "/docs/linux/man/8-ntfsundelete/"
description: "ntfsundelete – recover a deleted file from an NTFS volume."
---

<p>ntfsundelete – recover a deleted file from an NTFS volume.</p> <h2>SYNOPSIS</h2>
<pre><code>ntfsundelete [options] device</code></pre><h2>DESCRIPTION</h2>
<p><b>ntfsundelete</b> has three modes of operation: <i>scan</i>, <i>undelete</i> and <i>copy</i>.</p> <h3>Scan</h3>
<p>The default mode, <i>scan</i> simply reads an NTFS Volume and looks for files that have been deleted. Then it will print a list giving the inode number, name and size.</p> <h3>Undelete</h3>
<p>The <i>undelete</i> mode takes the files either matching the regular expression (option -m) or specified by the inode-expressions and recovers as much of the data as possible. It saves the result to another location. Partly for safety, but mostly because NTFS write support isn't finished.</p> <h3>Copy</h3>
<p>This is a wizard's option. It will save a portion of the MFT to a file. This probably only be useful when debugging <i>ntfsundelete</i></p> <h3>Notes</h3>
<p><b>ntfsundelete</b> only ever <b>reads</b> from the NTFS Volume. <b>ntfsundelete</b> will never change the volume.</p> <h2>CAVEATS</h2> <h3>Miracles</h3>
<p><b>ntfsundelete</b> cannot perform the impossible.</p>
<p>When a file is deleted the MFT Record is marked as not in use and the bitmap representing the disk usage is updated. If the power isn't turned off immediately, the free space, where the file used to live, may become overwritten. Worse, the MFT Record may be reused for another file. If this happens it is impossible to tell where the file was on disk.</p>
<p>Even if all the clusters of a file are not in use, there is no guarantee that they haven't been overwritten by some short-lived file.</p> <h3>Locale</h3>
<p>In NTFS all the filenames are stored as Unicode. They will be converted into the current locale for display by <b>ntfsundelete</b>. The utility has successfully displayed some Chinese pictogram filenames and then correctly recovered them.</p> <h3>Extended MFT Records</h3>
<p>In rare circumstances, a single MFT Record will not be large enough to hold the metadata describing a file (a file would have to be in hundreds of fragments for this to happen). In these cases one MFT record may hold the filename, but another will hold the information about the data. <b>ntfsundelete</b> will not try and piece together such records. It will simply show unnamed files with data.</p> <h3>Compressed and Encrypted Files</h3>
<p><b>ntfsundelete</b> cannot recover compressed or encrypted files. When scanning for them, it will display as being 0% recoverable.</p> <h3>The Recovered File's Size and Date</h3>
<p>To recover a file <b>ntfsundelete</b> has to read the file's metadata. Unfortunately, this isn't always intact. When a file is deleted, the metadata can be left in an inconsistent state. e.g. the file size may be zero; the dates of the file may be set to the time it was deleted, or random. <br/> To be safe <b>ntfsundelete</b> will pick the largest file size it finds and write that to disk. It will also try and set the file's date to the last modified date. This date may be the correct last modified date, or something unexpected.</p> <h2>OPTIONS</h2>
<p>Below is a summary of all the options that <b>ntfsundelete</b> accepts. Nearly all options have two equivalent names. The short name is preceded by <b>-</b> and the long name is preceded by <b>--</b>. Any single letter options, that don't take an argument, can be combined into a single command, e.g. <b>-fv</b> is equivalent to <b>-f -v</b>. Long named options can be abbreviated to any unique prefix of their name.</p>
<dl> 
<dt><b>-b</b>, <b>--byte</b> NUM</dt> 
<dd>If any clusters of the file cannot be recovered, the missing parts will be filled with this byte. The default is zeros.</dd> 
<dt><b>-C</b>, <b>--case</b></dt> 
<dd>When scanning an NTFS volume, any filename matching (using the <b>--match</b> option) is case-insensitive. This option makes the matching case-sensitive.</dd> 
<dt><b>-c</b>, <b>--copy</b> RANGE</dt> 
<dd>This wizard's option will write a block of MFT FILE records to a file. The default file is <i>mft</i> which will be created in the current directory. This option can be combined with the <b>--output</b> and <b>--destination</b> options.</dd> 
<dt><b>-d</b>, <b>--destination</b> DIR</dt> 
<dd>This option controls where to put the output file of the <b>--undelete</b> and <b>--copy</b> options.</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>This will override some sensible defaults, such as not overwriting an existing file. Use this option with caution.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show a list of options with a brief description of each one.</dd> 
<dt><b>-i</b>, <b>--inodes</b> RANGE</dt> 
<dd>Recover the files with these inode numbers. <i>RANGE</i> can be a single inode number, several numbers separated by commas &quot;,&quot; or a range separated by a dash &quot;-&quot;.</dd> 
<dt><b>-m</b>, <b>--match</b> PATTERN</dt> 
<dd>Filter the output by only looking for matching filenames. The pattern can include the wildcards '?', match exactly one character or '*', match zero or more characters. By default the matching is case-insensitive. To make the search case sensitive, use the <b>--case</b> option.</dd> 
<dt><b>-O</b>, <b>--optimistic</b></dt> 
<dd>Recover parts of the file even if they are currently marked as in use.</dd> 
<dt><b>-o</b>, <b>--output</b> FILE</dt> 
<dd>Use this option to set name of output file that <b>--undelete</b> or <b>--copy</b> will create.</dd> 
<dt><b>-P</b>, <b>--parent</b></dt> 
<dd>Display the parent directory of a deleted file.</dd> 
<dt><b>-p</b>, <b>--percentage</b> NUM</dt> 
<dd>Filter the output of the <b>--scan</b> option, by only matching files with a certain amount of recoverable content. <b>Please read the caveats section for more details.</b></dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Reduce the amount of output to a minimum. Naturally, it doesn't make sense to combine this option with <b>--scan</b>.</dd> 
<dt><b>-s</b>, <b>--scan</b></dt> 
<dd>Search through an NTFS volume and print a list of files that could be recovered. This is the default action of <b>ntfsundelete</b>. This list can be filtered by filename, size, percentage recoverable or last modification time, using the <b>--match</b>, <b>--size</b>, <b>--percent</b> and <b>--time</b> options, respectively. <p>The output of scan will be:</p>  <pre>Inode  Flags  %age     Date    Time    Size  Filename
 6038  FN..    93%  2002-07-17 13:42  26629  thesis.doc</pre> <table style="border-style: solid;"> <tr> <td><b>Flag</b></td> <td><b>Description</b></td> </tr> <tr> <td>F/D</td> <td>File/Directory</td> </tr> <tr> <td>N/R</td> <td>(Non-)Resident data stream</td> </tr> <tr> <td>C/E</td> <td>Compressed/Encrypted data stream</td> </tr> <tr> <td>!</td> <td>Missing attributes</td> </tr> </table>  <p>The percentage field shows how much of the file can potentially be recovered.</p> </dd> 
<dt><b>-S</b>, <b>--size</b> RANGE</dt> 
<dd>Filter the output of the <b>--scan</b> option, by looking for a particular range of file sizes. The range may be specified as two numbers separated by a '-'. The sizes may be abbreviated using the suffixes k, m, g, t, for kilobytes, megabytes, gigabytes and terabytes respectively.</dd> 
<dt><b>-t</b>, <b>--time</b> SINCE</dt> 
<dd>Filter the output of the <b>--scan</b> option. Only match files that have been altered since this time. The time must be given as number using a suffix of d, w, m, y for days, weeks, months or years ago.</dd> 
<dt><b>-T</b>, <b>--truncate</b></dt> 
<dd>If <b>ntfsundelete</b> is confident about the size of a deleted file, then it will restore the file to exactly that size. The default behaviour is to round up the size to the nearest cluster (which will be a multiple of 512 bytes).</dd> 
<dt><b>-u</b>, <b>--undelete</b></dt> 
<dd>Select <b>undelete</b> mode. You can specify the files to be recovered using by using <b>--match</b> or <b>--inodes</b> options. This option can be combined with <b>--output</b>, <b>--destination</b>, and <b>--byte</b>. <p>When the file is recovered it will be given its original name, unless the <b>--output</b> option is used.</p> </dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Increase the amount of output that <b>ntfsundelete</b> prints.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show the version number, copyright and license for <b>ntfsundelete</b>.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Look for deleted files on /dev/hda1.</p> <p><b>ntfsundelete /dev/hda1</b></p>
<p>Look for deleted documents on /dev/hda1.</p><p><b>ntfsundelete /dev/hda1 -s -m '*.doc'</b></p>
<p>Look for deleted files between 5000 and 6000000 bytes, with at least 90% of the data recoverable, on /dev/hda1.</p><p><b>ntfsundelete /dev/hda1 -S 5k-6m -p 90</b></p>
<p>Look for deleted files altered in the last two days</p><p><b>ntfsundelete /dev/hda1 -t 2d</b></p>
<p>Undelete inodes 2, 5 and 100 to 131 of device /dev/sda1</p><p><b>ntfsundelete /dev/sda1 -u -i 2,5,100-131</b></p>
<p>Undelete inode number 3689, call the file 'work.doc', set it to recovered size and put it in the user's home directory.</p><p><b>ntfsundelete /dev/hda1 -u -T -i 3689 -o work.doc -d ~</b></p>
<p>Save MFT Records 3689 to 3690 to a file 'debug'</p><p><b>ntfsundelete /dev/hda1 -c 3689-3690 -o debug</b></p>
 <h2>BUGS</h2>
<p>There are some small limitations to <b>ntfsundelete</b>, but currently no known bugs. If you find a bug please send an email describing the problem to the development team: <br/> ntfs-3g-devel@lists.sf.net</p> <h2>AUTHORS</h2>
<p><b>ntfsundelete</b> was written by Richard Russon and Holger Ohmacht, with contributions from Anton Altaparmakov. It was ported to ntfs-3g by Erik Larsson and Jean-Pierre Andre.</p> <h2>AVAILABILITY</h2>
<p><b>ntfsundelete</b> is part of the <b>ntfs-3g</b> package and is available from: <br/> https://github.com/tuxera/ntfs-3g/wiki/</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ntfsinfo/">ntfsinfo</a></b>(8), <b><a href="/docs/linux/man/8-ntfsprogs/">ntfsprogs</a></b>(8)</p>
