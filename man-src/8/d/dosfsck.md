---
title: "dosfsck(8)"
name: "dosfsck"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dosfsck/"
description: "fsck.fat – check and repair MS-DOS FAT filesystems"
---

<p>fsck.fat – check and repair MS-DOS FAT filesystems</p> <h2>SYNOPSIS</h2>
<pre><code>fsck.fat [OPTIONS] DEVICE</code></pre><h2>DESCRIPTION</h2>
<p><b>fsck.fat</b> verifies the consistency of MS-DOS filesystems and optionally tries to repair them.</p>
<p>The following filesystem problems can be corrected (in this order):</p>
<ul> <li>FAT contains invalid cluster numbers. Cluster is changed to EOF.</li> <li>File's cluster chain contains a loop. The loop is broken.</li> <li>Bad clusters (read errors). The clusters are marked bad and they are removed from files owning them. This check is optional.</li> <li>Directories with a large number of bad entries (probably corrupt). The directory can be deleted.</li> <li>Files . and .. are non-directories. They can be deleted or renamed.</li> <li>Directories . and .. in root directory. They are deleted.</li> <li>Bad filenames. They can be renamed.</li> <li>Duplicate directory entries. They can be deleted or renamed.</li> <li>Directories with non-zero size field. Size is set to zero.</li> <li>Directory . does not point to parent directory. The start pointer is adjusted.</li> <li>Directory .. does not point to parent of parent directory. The start pointer is adjusted.</li> <li>. and .. are not the two first entries in a non-root directory. The entries are created, moving occupied slots if necessary.</li> <li>Start cluster number of a file is invalid. The file is truncated.</li> <li>File contains bad or free clusters. The file is truncated.</li> <li>File's cluster chain is longer than indicated by the size fields. The file is truncated.</li> <li>Two or more files share the same cluster(s). All but one of the files are truncated. If the file being truncated is a directory file that has already been read, the filesystem check is restarted after truncation.</li> <li>File's cluster chain is shorter than indicated by the size fields. The file is truncated.</li> <li>Volume label in root directory or label in boot sector is invalid. Invalid labels are removed.</li> <li>Volume label in root directory and label in boot sector are different. Volume label from root directory is copied to boot sector.</li> <li>Clusters are marked as used but are not owned by a file. They are marked as free.</li>
</ul>
<p>Additionally, the following problems are detected, but not repaired:</p>
<dl> 
<dt>•</dt> 
<dd>Invalid parameters in boot sector</dd>
</dl>
<p>When <b>fsck.fat</b> checks a filesystem, it accumulates all changes in memory and performs them only after all checks are complete. This can be disabled with the <b>-w</b> option.</p>
<p>Two different variants of the FAT filesystem are supported. Standard is the FAT12, FAT16 and FAT32 filesystems as defined by Microsoft and widely used on hard disks and removable media like USB sticks and SD cards. The other is the legacy Atari variant used on Atari ST.</p>
<p>There are some minor differences in Atari format: Some boot sector fields are interpreted slightly different, and the special FAT entries for end-of-file and bad cluster can be different. Under MS-DOS 0xfff8 is used for EOF and Atari employs 0xffff by default, but both systems recognize all values from 0xfff8–0xffff as end-of-file. MS-DOS uses only 0xfff7 for bad clusters, where on Atari values 0xfff0–0xfff7 are for this purpose (but the standard value is still 0xfff7).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>Automatically repair the filesystem. No user intervention is necessary. Whenever there is more than one method to solve a problem, the least destructive approach is used.</dd> 
<dt><b>-A</b></dt> 
<dd>Select using the Atari variation of the FAT filesystem if that isn't active already, otherwise select standard FAT filesystem. This is selected by default if <b>mkfs.fat</b> is run on 68k Atari Linux.</dd> 
<dt><b>-b</b></dt> 
<dd>Make read-only boot sector check.</dd> 
<dt><b>-c</b> <i>PAGE</i></dt> 
<dd>Use DOS codepage <i>PAGE</i> to decode short file names. By default codepage 850 is used.</dd> 
<dt><b>-d</b> <i>PATH</i></dt> 
<dd>Delete the specified file. If more than one file with that name exist, the first one is deleted. This option can be given more than once.</dd> 
<dt><b>-f</b></dt> 
<dd>Salvage unused cluster chains to files. By default, unused clusters are added to the free disk space except in auto mode (<b>-a</b>).</dd> 
<dt><b>-F</b> <i>NUM</i></dt> 
<dd>Specify FAT table <i>NUM</i> for filesystem access. By default value <i>0</i> is assumed and then the first uncorrupted FAT table is chosen. Uncorrupted means that FAT table has valid first cluster. If default value <i>0</i> is used and all FAT tables are corrupted then <b>fsck.fat</b> gives up and does not try to repair FAT filesystem. If non-zero <i>NUM</i> value is specified then <b>fsck.fat</b> uses FAT table <i>NUM</i> for repairing FAT filesystem. If FAT table <i>NUM</i> has corrupted first cluster then <b>fsck.fat</b> will repair it. In any case, if FAT filesystem has more FAT tables then repaired content of chosen FAT table is copied to other FAT tables. To repair corrupted first cluster it is required to call <b>fsck.fat</b> with non-zero <i>NUM</i> value.</dd> 
<dt><b>-l</b></dt> 
<dd>List path names of files being processed.</dd> 
<dt><b>-n</b></dt> 
<dd>No-operation mode: non-interactively check for errors, but don't write anything to the filesystem.</dd> 
<dt><b>-p</b></dt> 
<dd>Same as <b>-a</b>, for compatibility with other *fsck.</dd> 
<dt><b>-r</b></dt> 
<dd>Interactively repair the filesystem. The user is asked for advice whenever there is more than one approach to fix an inconsistency. This is the default mode and the option is only retained for backwards compatibility.</dd> 
<dt><b>-S</b></dt> 
<dd>Consider short (8.3) file names with spaces in the middle to be invalid, like previous versions of this program did. While such file names are not forbidden by the FAT specification, and were never treated as errors by Microsoft file system checking tools, many DOS programs are unable to handle files with such names. Using this option can make them accessible to these programs.</dd> 
 
<dd>Short file names which <i>start</i> with a space are considered invalid regardless of this option's setting.</dd> 
 
<dd>Previous versions of this program exceptionally treated <i>EA DATA. SF</i> and <i>WP ROOT. SF</i> as valid short names; using this option does not preserve that exception.</dd> 
<dt><b>-t</b></dt> 
<dd>Mark unreadable clusters as bad.</dd> 
<dt><b>-u</b> <i>PATH</i></dt> 
<dd>Try to undelete the specified file. <b>fsck.fat</b> tries to allocate a chain of contiguous unallocated clusters beginning with the start cluster of the undeleted file. This option can be given more than once.</dd> 
<dt><b>-U</b></dt> 
<dd>Consider lowercase volume and boot label as invalid and allow only uppercase characters. Such labels are forbidden by the FAT specification, but they are widely used by Linux tools. Moreover MS-DOS and Windows systems do not have problems to read them. Therefore volume and boot labels with lowercase characters are by default permitted.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose mode. Generates slightly more output.</dd> 
<dt><b>-V</b></dt> 
<dd>Perform a verification pass. The filesystem check is repeated after the first run. The second pass should never report any fixable errors. It may take considerably longer than the first pass, because the first pass may have generated long list of modifications that have to be scanned for each disk read.</dd> 
<dt><b>--variant</b> <i>TYPE</i></dt> 
<dd>Create a filesystem of variant <i>TYPE</i>. Acceptable values are <i>standard</i> and <i>atari</i> (in any combination of upper/lower case). See above under DESCRIPTION for the differences.</dd> 
<dt><b>-w</b></dt> 
<dd>Write changes to disk immediately.</dd> 
<dt><b>-y</b></dt> 
<dd>Same as <b>-a</b> (automatically repair filesystem) for compatibility with other fsck tools.</dd> 
<dt><b>--help</b></dt> 
<dd>Display help message describing usage and options then exit.</dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt>0</dt> 
<dd>No recoverable errors have been detected.</dd> 
<dt>1</dt> 
<dd>Recoverable errors have been detected or <b>fsck.fat</b> has discovered an internal inconsistency.</dd> 
<dt>2</dt> 
<dd>Usage error. <b>fsck.fat</b> did not access the filesystem.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>fsck0000.rec</i>, <i>fsck0001.rec</i>, ...</dt> 
<dd>When recovering from a corrupted filesystem, <b>fsck.fat</b> dumps recovered data into files named <i>fsckNNNN.rec</i> in the top level directory of the filesystem.</dd>
</dl> <h2>BUGS</h2>
<ul> <li>Does not remove entirely empty directories.</li> <li>Should give more diagnostic messages.</li> <li>Undeleting files should use a more sophisticated algorithm.</li>
</ul> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-fatlabel/">fatlabel</a></b>(8), <b><a href="/docs/linux/man/8-mkfs-fat/">mkfs.fat</a></b>(8)</p> <h2>HOMEPAGE</h2>
<p>The home for the <b>dosfstools</b> project is its <a href="https://github.com/dosfstools/dosfstools">GitHub project page</a>.</p> <h2>AUTHORS</h2>
<p><b>dosfstools</b> were written by <a href="mailto:werner.almesberger@lrc.di.epfl.ch">Werner Almesberger</a>, <a href="mailto:Roman.Hodek@informatik.uni-erlangen.de">Roman Hodek</a>, and others. Current maintainers are <a href="mailto:aeb@debian.org">Andreas Bombe</a> and <a href="mailto:pali.rohar@gmail.com">Pali Rohár</a>.</p>
