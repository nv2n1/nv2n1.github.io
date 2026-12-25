---
title: "xfs_spaceman(8)"
name: "xfs_spaceman"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xfs_spaceman/"
description: "xfs_spaceman – show free space information about an XFS filesystem"
---

<p>xfs_spaceman – show free space information about an XFS filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>xfs_spaceman [ -c cmd ] file
  
  xfs_spaceman -V</code></pre><h2>DESCRIPTION</h2>
<p><b>xfs_spaceman</b> reports and controls free space usage in an XFS filesystem.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b><i> cmd</i></dt> 
<dd><b>xfs_spaceman</b> commands may be run interactively (the default) or as arguments on the command line. Multiple <b>-c</b> arguments may be given. The commands are run in the sequence given, then the program exits.  </dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt><b>freesp [ -dgrs ] [-a agno]... [ -b | -e bsize | -h bsize | -m factor ]</b></dt> 
<dd>With no arguments, <b>freesp</b> shows a histogram of all free space extents in the filesystem. The command takes the following options:  </dd>
</dl> <dl> 
<dt><b>-a agno</b></dt> 
<dd>Collect free space information from this allocation group. This option can be specified multiple times to collect from multiple groups.  </dd> 
<dt><b>-b</b></dt> 
<dd>This argument establishes that the histogram bin sizes are successive powers of two. This is the default, and is mutually exclusive with the <b>-e</b>, <b>-h</b>, and <b>-m</b> options.  </dd> 
<dt><b>-d</b></dt> 
<dd>Print debugging information such as the raw free space extent information.  </dd> 
<dt><b>-g</b></dt> 
<dd>Print the free space block and extent counts for each AG.  </dd> 
<dt><b>-e bsize</b></dt> 
<dd>Set all histogram bin sizes to a specific value. This option is mutually exclusive with the <b>-b</b>, <b>-h</b>, and <b>-m</b> options.  </dd> 
<dt><b>-h bsize</b></dt> 
<dd>Create a histogram bin with a lower bound of this value. The upper bound of this bin will be one less than the lower bound of the next highest histogram bin. This option can be given multiple times to control the exact bin sizes. This option is mutually exclusive with the <b>-b</b>, <b>-e</b>, and <b>-m</b> options.  </dd> 
<dt><b>-m factor</b></dt> 
<dd>Create each histogram bin with a size that is this many times the size of the prvious bin created. This option is mutually exclusive with the <b>-b</b>, <b>-e</b>, and <b>-h</b> options.  </dd> 
<dt><b>-r</b></dt> 
<dd>Query the realtime device for free space information.  </dd> 
<dt><b>-s</b></dt> 
<dd>Display a summary of the free space information found.</dd>
</dl> <dl> 
<dt><b>info</b></dt> 
<dd>Displays selected geometry information about the filesystem. The opened file must be a mount point of a XFS filesystem. The output will have the same format that <b><a href="/docs/linux/man/8-xfs_info/">xfs_info</a></b>(8) prints when querying a filesystem.</dd> 
<dt><b>health [ -a agno] [ -c ] [ -f ] [ -i inum ] [ -n ] [ -q ] [ -r rgno ] [ paths ]</b></dt> 
<dd>Reports the health of the given group of filesystem metadata.</dd>
</dl> <dl> 
<dt><b>-a agno</b></dt> 
<dd>Report on the health of the given allocation group.</dd> 
<dt><b>-c</b></dt> 
<dd>Scan all inodes in the filesystem and report each file's health status. If the <b>-a</b> option is given, scan only the inodes in that AG.</dd> 
<dt><b>-f</b></dt> 
<dd>Report on the health of metadata that affect the entire filesystem.</dd> 
<dt><b>-i inum</b></dt> 
<dd>Report on the health of a specific inode.</dd> 
<dt><b>-n</b></dt> 
<dd>When reporting on the health of a file, try to report the full file path, if possible. This option is disabled by default to minimize runtime.</dd> 
<dt><b>-q</b></dt> 
<dd>Report only unhealthy metadata.</dd> 
<dt><b>-r</b></dt> 
<dd>Report on the health of the given realtime group.</dd> 
<dt><b>paths</b></dt> 
<dd>Report on the health of the files at the given path.</dd>
</dl> <dl> 
<dt><b>help [ </b>command<b> ]</b></dt> 
<dd>Display a brief description of one or all commands.</dd> 
<dt><b>prealloc [ -u id ] [ -g id ] [ -p id ] [ -m minlen ] [ -s ]</b></dt> 
<dd>Removes speculative preallocation. If no <b>-u</b>, <b>-g</b>, or <b>-p</b> options are given, this command acts on all files. The command takes the following options:  </dd>
</dl> <dl> 
<dt><b>-u uid</b></dt> 
<dd>Clear all speculative preallocations for files with this user id. This option can be given in combination with the <b>-g and -p</b> options.  </dd> 
<dt><b>-g gid</b></dt> 
<dd>Clear all speculative preallocations for files with this group id. This option can be given in combination with the <b>-u and -p</b> options.  </dd> 
<dt><b>-p pid</b></dt> 
<dd>Clear all speculative preallocations for files with this project id. This option can be given in combination with the <b>-u and -g</b> options.  </dd> 
<dt><b>-m minlen</b></dt> 
<dd>Ignore all files smaller than this size. Units can be supplied for this argument.  </dd> 
<dt><b>-s</b></dt> 
<dd>Wait for removal to complete.</dd>
</dl> <dl> 
<dt><b>print</b></dt> 
<dd>Display a list of all open files.</dd> 
<dt><b>quit</b></dt> 
<dd>Exit <b>xfs_spaceman</b>.</dd> 
<dt><b>trim ( -a agno | -f | </b><i>offset</i><b> </b><i>length</i><b> ) [ -m minlen ]</b></dt> 
<dd>Instructs the underlying storage device to release all storage that may be backing free space in the filesystem. The command takes the following options: (One of <b>-a</b>, <b>-f</b>, or the <i>offset</i>/<i>length</i> pair are required.)  </dd>
</dl> <dl> 
<dt><b>-a agno</b></dt> 
<dd>Trim free space extents in the given allocation group. This option is mutually exclusive with the <b>-f</b> option and the <i>offset</i>/<i>length</i> options.  </dd> 
<dt><b>-f</b></dt> 
<dd>Trim all free space in the filesystem. This option is mutually exclusive with the <b>-a</b> option and the <i>offset</i>/<i>length</i> options.  </dd> 
<dt><i>option</i>, <i>length</i></dt> 
<dd>Trim all free space within the physical range defined by the <i>offset</i> and <i>length</i> from this filesystem. Units can be appended to these arguments. This option is mutually exclusive with the <b>-a</b> and <b>-f</b> options.  </dd> 
<dt><b>-m minlen</b></dt> 
<dd>Do not trim free space extents shorter than this length. Units can be appended to this argument.</dd>
</dl>
