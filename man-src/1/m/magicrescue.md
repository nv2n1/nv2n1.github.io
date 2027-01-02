---
title: "magicrescue(1)"
name: "magicrescue"
section: "1"
letter: "m"
url: "/docs/linux/man/1-magicrescue/"
description: "magicrescue – Scans a block device and extracts known file types by looking at magic bytes."
---

<p>magicrescue – Scans a block device and extracts known file types by looking at magic bytes.</p> <h2>SYNOPSIS</h2>
<pre><code>magicrescue [ options ] devices</code></pre><h2>DESCRIPTION</h2>
<p>Magic Rescue opens <i>devices</i> for reading, scans them for file types it knows how to recover and calls an external program to extract them. It looks at &quot;magic bytes&quot; in file contents, so it can be used both as an undelete utility and for recovering a corrupted drive or partition. It works on any file system, but on very fragmented file systems it can only recover the first chunk of each file. These chunks are sometimes as big as 50MB, however.</p>
<p>To invoke <b>magicrescue</b>, you must specify at least one device and the <b>-d</b> and <b>-r</b> options. See the &quot;USAGE&quot; section in this manual for getting started.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b> <i>blocksize</i></dt> 
<dd>Default: 1. This will direct <b>magicrescue</b> to only consider files that start at a multiple of the <i>blocksize</i> argument. The option applies only to the recipes following it, so by specifying it multiple times it can be used to get different behavior for different recipes. <p>Using this option you can usually get better performance, but fewer files will be found. In particular, files with leading garbage (e.g. many mp3 files) and files contained inside other files are likely to be skipped. Also, some file systems don't align small files to block boundaries, so those won't be found this way either.</p> <p>If you don't know your file system's block size, just use the value 512, which is almost always the hardware sector size.</p> </dd> 
<dt><b>-d</b> <i>directory</i></dt> 
<dd>Mandatory. Output directory for found files. Make sure you have plenty of free space in this directory, especially when extracting very common file types such as jpeg or gzip files. Also make sure the file system is able to handle thousands of files in a single directory, i.e. don't use FAT if you are extracting many files. <p>You should not place the output directory on the same block device you are trying to rescue files from. This might add the same file to the block device ahead of the current reading position, causing <b>magicrescue</b> to find the same file again later. In the worst theoretical case, this could cause a loop where the same file is extracted thousands of times until disk space is exhausted. You are also likely to overwrite the deleted files you were looking for in the first place.</p> </dd> 
<dt><b>-r</b> <i>recipe</i></dt> 
<dd>Mandatory. Recipe name, file, or directory. Specify this as either a plain name (e.g. &quot;jpeg-jfif&quot;) or a path (e.g. <i>recipes/jpeg-jfif</i>). If it doesn't find such a file in the current directory, it will look in <i>./recipes</i> and <i>/usr/share/magicrescue/recipes</i>. <p>If <i>recipe</i> is a directory, all files in that directory will be treated as recipes.</p> <p>Browse the <i>/usr/share/magicrescue/recipes</i> directory to see what recipes are available. A recipe is a text file, and you should read the comments inside it before using it. Either use the recipe as it is or copy it somewhere and modify it.</p> <p>For information on creating your own recipes, see the &quot;RECIPES&quot; section.</p> </dd> 
<dt><b>-I</b> <i>file</i></dt> 
<dd>Reads input files from <i>file</i> in addition to those listed on the command line. If <i>file</i> is &quot;-&quot;, read from standard input. Each line will be interpreted as a file name.</dd> 
<dt><b>-M</b> <i>output_mode</i></dt> 
<dd>Produce machine-readable output to stdout. <i>output_mode</i> can be:</dd>
</dl> <dl> 
<dt><b>i</b></dt> 
<dd>Print each input file name before processing</dd> 
<dt><b>o</b></dt> 
<dd>Print each output file name after processing</dd> 
<dt><b>io</b></dt> 
<dd>Print both input and output file names. Input file names will be prefixed by &quot;i&quot; and a space. Output file names will be prefixed by &quot;o&quot; and a space.</dd>
</dl> <p>Nothing else will be written to standard output in this mode.</p> <dl> 
<dt><b>-O</b> [<b>+</b>|<b>-</b>|<b>=</b>][<b>0x</b>]<i>offset</i></dt> 
<dd>Resume from the specified <i>offset</i> in the first device. If prefixed with <b>0x</b> it will be interpreted as a hex number. <p>The number may be prefixed with a sign:</p> </dd>
</dl> <dl> 
<dt><b>=</b></dt> 
<dd>Seek to an absolute position (default)</dd> 
<dt><b>+</b></dt> 
<dd>Seek to a relative position. On regular files this does the same as the above.</dd> 
<dt><b>-</b></dt> 
<dd>Seek to EOF, minus the offset.</dd>
</dl>  <h2>USAGE</h2>
<p>Say you have destroyed the file system on /dev/hdb1 and you want to extract all the jpeg files you lost. This guide assumes you have installed Magic Rescue in <i>/usr/local</i>, which is the default.</p>
<p>Make sure DMA and other optimizations are enabled on your disk, or it will take hours. In Linux, use hdparm to set these options:</p>

<pre>    $ hdparm -d 1 -c 1 -u 1 /dev/hdb
</pre>
<p>Choose your output directory, somewhere with lots of disk space.</p>

<pre>    $ mkdir ~/output
</pre>
<p>Look in the <i>/usr/local/share/magicrescue/recipes</i> directory for the recipes you want. Magic Rescue comes with recipes for some common file types, and you can make your own too (see the next section). Open the recipes you want to use in a text editor and read their comments. Most recipes require 3rd party software to work, and you may want to modify some parameters (such as <b>min_output_file</b>) to suit your needs.</p>
<p>Then invoke <b>magicrescue</b></p>

<pre>    $ magicrescue -r jpeg-jfif -r jpeg-exif -d ~/output /dev/hdb1
</pre>
<p>It will scan through your entire hard disk, so it may take a while. You can stop it and resume later of you want to. To do so, interrupt it (with CTRL+C) and note the progress information saying what address it got to. Then restart it later with the <b>-O</b> option.</p>
<p>When it has finished you will probably find thousands of .jpg files in <i>~/output</i>, including things you never knew was in your browser cache. Sorting through all those files can be a huge task, so you may want to use software or scripts to do it.</p>
<p>First, try to eliminate duplicates with the <b>dupemap</b>(1) tool included in this package.</p>

<pre>    $ dupemap delete,report ~/output
</pre>
<p>If you are performing an undelete operation you will want to get rid of all the rescued files that also appear on the live file system. See the <b>dupemap</b>(1) manual for instructions on doing this.</p>
<p>If that's not enough, you can use use <b>magicsort</b>(1) to get a better overview:</p>

<pre>    $ magicsort ~/output
</pre> <h2>RECIPES</h2> <h3>Creating recipe files</h3>
<p>A recipe file is a relatively simple file of 3-5 lines of text. It describes how to recognise the beginning of the file and what to do when a file is recognised. For example, all jfif images start with the bytes &quot;0xff 0xd8&quot;. At the 6th byte will be the string &quot;JFIF&quot;. Look at <i>recipes/jpeg-jfif</i> in the source distribution to follow this example.</p>
<p>Matching magic data is done with a &quot;match operation&quot; that looks like this:</p>
<p><i>offset</i> <i>operation</i> <i>parameter</i></p>
<p>where <i>offset</i> is a decimal integer saying how many bytes from the beginning of the file this data is located, <i>operation</i> refers to a built-in match operation in <b>magicrescue</b>, and <i>parameter</i> is specific to that operation.</p>
<ul> <li>The <b>string</b> operation matches a string of any length. In the jfif example this is four bytes. You can use escape characters, like &quot;\n&quot; or &quot;\xA7&quot;.</li> <li>The <b>int32</b> operation matches 4 bytes ANDed with a bit mask. To match all four bytes, use the bit mask &quot;FFFFFFFF&quot;. If you have no idea what a bit mask is, just use the <b>string</b> operation instead. The mask &quot;FFFF0000&quot; in the jfif example matches the first two bytes.</li> <li>The <b>char</b> operation is like &quot;string&quot;, except it only matches a single character.</li>
</ul>
<p>To learn these patterns for a given file type, look at files of the desired type in a hex editor, search through the resource files for the <b><a href="/docs/linux/man/1-file/">file</a></b>(1) utility (&lt;http://freshmeat.net/projects/file&gt;) and/or search the Internet for a reference on the format.</p>
<p>If all the operations match, we have found the start of the file. Finding the end of the file is a much harder problem, and therefore it is delegated to an external shell command, which is named by the <b>command</b> directive. This command receives the block device's file descriptor on stdin and must write to the file given to it in the $1 variable. Apart from that, the command can do anything it wants to try and extract the file.</p>
<p>For some file types (such as jpeg), a tool already exists that can do this. However, many programs misbehave when told to read from the middle of a huge block device. Some seek to byte 0 before reading (can be fixed by prefixing cat|, but some refuse to work on a file they can't seek in). Others try to read the whole file into memory before doing anything, which will of course fail on a muti-gigabyte block device. And some fail completely to parse a partially corrupted file.</p>
<p>This means that you may have to write your own tool or wrap an existing program in some scripts that make it behave better. For example, this could be to extract the first 10MB into a temporary file and let the program work on that. Or perhaps you can use <i>tools/safecat</i> if the file may be very large.</p> <h3>Recipe format reference</h3>
<p>Empty lines and lines starting with &quot;#&quot; will be skipped. A recipe contains a series of match operations to find the content and a series of directives to specify what to do with it.</p>
<p>Lines of the format <i>offset</i> <i>operation</i> <i>parameter</i> will add a match operation to the list. Match operations will be tried in the order they appear in the recipe, and they must all match for the recipe to succeed. The <i>offset</i> describes what offset this data will be found at, counting from the beginning of the file. <i>operation</i> can have the following values:</p>
<dl> 
<dt><b>string</b> <i>string</i></dt> 
<dd>The parameter is a character sequence that may contain escape sequences such as \xFF.</dd> 
<dt><b>char</b> <i>character</i></dt> 
<dd>The parameter is a single character (byte), or an escape sequence.</dd> 
<dt><b>int32</b> <i>value</i> <i>bitmask</i></dt> 
<dd>Both <i>value</i> and <i>bitmask</i> are expressed as 8-character hex strings. <i>bitmask</i> will be ANDed with the data, and the result will be compared to <i>value</i>. The byte order is as you see it in the hex editor, i.e. big-endian.</dd>
</dl>
<p>The first match operation in a recipe is special, it will be used to scan through the file. Only the <b>char</b> and <b>string</b> operations can be used there. To add more operation types, look at the instructions in <i>magicrescue.c</i>.</p>
<p>A line that doesn't start with an integer is a directive. This can be:</p>
<dl> 
<dt><b>extension</b> <i>ext</i></dt> 
<dd>Mandatory. <i>ext</i> names the file extension for this type, such as &quot;jpg&quot;.</dd> 
<dt><b>command</b> <i>command</i></dt> 
<dd>Mandatory. When all the match operations succeed, this <i>command</i> will be executed to extract the file from the block device. <i>command</i> is passed to the shell with the block device's file descriptor (seeked to the right byte) on stdin. The shell variable $1 will contain the file its output should be written to, and it must respect this. Otherwise <b>magicrescue</b> cannot tell whether it succeeded.</dd> 
<dt><b>rename</b> <i>command</i></dt> 
<dd>Optional. After a successful extraction this command will be run. Its purpose is to gather enough information about the file to rename it to something more meaningful. The script must not perform the rename command itself, but it should write to standard output the string &quot;RENAME&quot;, followed by a space, followed by the new file name. Nothing else must be written to standard output. If the file should not be renamed, nothing should be written to standard output. Standard input and $1 will work like with the <b>command</b> directive.</dd> 
<dt><b>min_output_file</b> <i>size</i></dt> 
<dd>Default: 100. Output files less than this size will be deleted.</dd> 
<dt><b>allow_overlap</b> <i>bytes</i></dt> 
<dd>By default, recipes will not match on overlapping byte ranges. <b>allow_overlap</b> disables this, and it should always be used for recipes where the extracted file may be larger than it was on disk. If <i>bytes</i> is negative, overlap checking will be completely disabled. Otherwise, overlap checking will be in effect for everything but the last <i>bytes</i> of the output. For example, if the output may be up to 512 bytes bigger than the input, <b>allow_overlap</b> should be set to 512.</dd>
</dl>
<p>To test whether your recipe actually works, either just run it on your hard disk or use the <i>tools/checkrecipe</i> script to pick out files that should match but don't.</p>
<p>If you have created a recipe that works, please mail it to me at jbj@knef.dk so I can include it in the distribution.</p> <h2>WHEN TO NOT USE MAGIC RESCUE</h2>
<p>Magic Rescue is not meant to be a universal application for file recovery. It will give good results when you are extracting known file types from an unusable file system, but for many other cases there are better tools available.</p>
<ul> <li>If there are intact partitions present somewhere, use <b>gpart</b> to find them.</li> <li>If file system's internal data structures are more or less undamaged, use <b>The Sleuth Kit</b>. At the time of writing, it only supports NTFS, FAT, ext[23] and FFS, though.</li> <li>If Magic Rescue does not have a recipe for the file type you are trying to recover, try <b>foremost</b> instead. It recognizes more file types, but in most cases it extracts them simply by copying out a fixed number of bytes after it has found the start of the file. This makes postprocessing the output files more difficult.</li>
</ul>
<p>In many cases you will want to use Magic Rescue in addition to the tools mentioned above. They are not mutually exclusive, e.g. combining <b>magicrescue</b> with <b>dls</b> from The Sleuth Kit could give good results. In many cases you'll want to use <b>magicrescue</b> to extract its known file types and another utility to extract the rest.</p>
<p>When combining the results of more than one tool, <b>dupemap</b>(1) can be used to eliminate duplicates.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Similar programs</dt> 

</dl> <dl> 
<dt><b>gpart</b>(8)</dt> 
<dd>&lt;http://www.stud.uni-hannover.de/user/76201/gpart/&gt;. Tries to rebuild the partition table by scanning the disk for lost partitions.</dd> 
<dt><b>foremost</b>(1)</dt> 
<dd>&lt;http://foremost.sourceforge.net&gt;. Does the same thing as <b>magicrescue</b>, except that its &quot;recipes&quot; are less complex. Finding the end of the file must happen by either matching an EOF string or just extracting a fixed number of bytes every time. It supports more file types than Magic Rescue, but extracted files usually have lots of trailing garbage, so removal of duplicates and sorting by size is not possible.</dd> 
<dt><b>The Sleuth Kit</b></dt> 
<dd>&lt;http://www.sleuthkit.org/sleuthkit/&gt;. This popular package of utilities is extremely useful for undeleting files from a FAT/NTFS/ext2/ext3/FFS file system that's not completely corrupted. Most of the utilities are not very useful if the file system has been corrupted or overwritten. It is based on The Coroner's Toolkit (&lt;http://www.porcupine.org/forensics/tct.html&gt;).</dd> 
<dt>JPEG recovery tools</dt> 
<dd>This seems to be the file type most people are trying to recover. Available utilities include &lt;http://www.cgsecurity.org/?photorec.html&gt;, &lt;http://codesink.org/recover.html&gt;, and &lt;http://www.vanheusden.com/findfile/&gt;.</dd>
</dl> 
<dl> 
<dt>Getting disk images from failed disks</dt> 
<dd><b><a href="/docs/linux/man/1-dd/">dd</a></b>(1), <b>rescuept</b>(1), &lt;http://www.garloff.de/kurt/linux/ddrescue/&gt;, &lt;http://www.kalysto.org/utilities/dd_rhelp/&gt;, &lt;http://vanheusden.com/recoverdm/&gt;, &lt;http://myrescue.sourceforge.net&gt;</dd> 
<dt>Processing <b>magicrescue</b>'s output</dt> 
<dd><b>dupemap</b>(1), <b><a href="/docs/linux/man/1-file/">file</a></b>(1), <b>magicsort</b>(1), &lt;http://ccorr.sourceforge.net&gt;</dd> 
<dt>Authoring recipes</dt> 
<dd><b>magic</b>(4), <b><a href="/docs/linux/man/1-hexedit/">hexedit</a></b>(1), &lt;http://wotsit.org&gt;</dd> 
<dt>Filesystem-specific undelete utilities</dt> 
<dd>There are too many to count them, especially for ext2 and FAT. Find them on Google and Freshmeat.</dd>
</dl> <h2>AUTHOR</h2>
<p>Jonas Jensen &lt;jbj@knef.dk&gt;</p> <h2>LATEST VERSION</h2>
<p>You can find the latest version at &lt;https://github.com/jbj/magicrescue&gt;</p>
