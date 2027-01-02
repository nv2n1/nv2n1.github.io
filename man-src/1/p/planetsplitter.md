---
title: "planetsplitter(1)"
name: "planetsplitter"
section: "1"
letter: "p"
url: "/docs/linux/man/1-planetsplitter/"
description: "planetsplitter – split OSM XML data into routino database"
---

<p>planetsplitter – split OSM XML data into routino database</p> <h2>SYNOPSIS</h2>
<pre><code>planetsplitter
[--help] [--dir=dirname] [--prefix=name] [--sort-ram-size=size] [--sort-threads=number] [--tmpdir=dirname] [--tagging=filename] [--loggable] [--logtime] [--logmemory] [--errorlog=name] [--parse-only | --process-only] [--append] [--keep] [--changes] [--max-iterations=number] [--prune-none] [--prune-isolated=len] [--prune-short=len] [--prune-straight=len] [filename.osm ... | filename.osc ... | filename.pbf ... | filename.o5m ... | filename.o5c ... | filename.(o5m|osc|os5m|o5c).bz2 ... | filename.(o5m|osc|os5m|o5c).gz ... | filename.(o5m|osc|os5m|o5c).xz ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>planetsplitter</b> reads in the OSM format XML file and splits it up to create the <b>routino</b> database that is for routing.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Prints usage information</dd> 
<dt><b>--dir</b>=<i>dirname</i></dt> 
<dd>Sets the directory name in which to save the results. Defaults to the current directory.</dd> 
<dt><b>--prefix</b>=<i>name</i></dt> 
<dd>Sets the filename prefix for the files that are created. Defaults to no prefix.</dd> 
<dt><b>--sort-ram-size</b>=<i>size</i></dt> 
<dd>Specifies the amount of RAM (in MB) to use for sorting the data. If not specified then 64 MB will be used in slim mode or 256 MB otherwise.</dd> 
<dt><b>--sort-threads</b>=<i>number</i></dt> 
<dd>The number of threads to use for data sorting (the sorting memory is shared between the threads \- too many threads and not enough memory will reduce the performance).</dd> 
<dt><b>--tmpdir</b>=<i>dirname</i></dt> 
<dd>Specifies the name of the directory to store the temporary disk files. If not specified then it defaults to either the value of the <b>--dir</b> option or the current directory.</dd> 
<dt><b>--tagging</b>=<i>filename</i></dt> 
<dd>Sets the filename containing the list of tagging rules in XML format for the parsing the input files. If the file doesn't exist then <i>dirname</i>, <i>prefix</i> and &quot;tagging.xml&quot; will be combined and used, if that doesn't exist then the file <i>/usr/share/routino/tagging.xml</i> will be used.</dd> 
<dt><b>--loggable</b></dt> 
<dd>Print progress messages that are suitable for logging to a file; normally an incrementing counter is printed which is more suitable for real-time display than logging.</dd> 
<dt><b>--logtime</b>&gt;</dt> 
<dd>Print the elapsed time for each processing step (minutes, seconds and milliseconds).</dd> 
<dt><b>--logmemory</b></dt> 
<dd>Print the maximum allocated and mapped memory for each processing step (MBytes).</dd> 
<dt><b>--errorlog[=</b><i>name</i><b>]</b></dt> 
<dd>Log OSM parsing and processing errors to <i>error.log</i> or the specified file name (the <b>--dir</b> and <b>--prefix</b> options are applied). If the <b>--append</b> option is used then the existing log file will be appended, otherwise a new one will be created. If the <b>--keep</b> option is also used a geographically searchable database of error logs is created for use in the visualiser.</dd> 
<dt><b>--parse-only</b></dt> 
<dd>Parse the input files and store the data in intermediate files but don't process the data into a routing database. This option must be used with the <b>--append</b> option for all except the first file.</dd> 
<dt><b>--process-only</b></dt> 
<dd>Don't read in any files but process the existing intermediate files created by using the <b>--parse-only</b> option.</dd> 
<dt><b>--append</b></dt> 
<dd>Parse the input file and append the result to the existing intermediate files; the appended file can be either an OSM file or an OSC change file.</dd> 
<dt><b>--keep</b></dt> 
<dd>Store a set of intermediate files after parsing the OSM files, sorting and removing duplicates; this allows appending an OSC file and re-processing later.</dd> 
<dt><b>--changes</b></dt> 
<dd>This option indicates that the data being processed contains one or more OSC (OSM changes) files, they must be applied in time sequence if more than one is used. This option implies <b>--append</b> when parsing data files and <b>--keep</b> when processing data.</dd> 
<dt><b>--max-iterations</b>=<i>number</i></dt> 
<dd>The maximum number of iterations to use when generating super-nodes and super-segments. Defaults to 5 which is normally enough.</dd> 
<dt><b>--prune-none</b></dt> 
<dd>Disable the prune options below, they can be re-enabled by adding them to the command line after this option.</dd> 
<dt><b>--prune-isolated</b>=<i>length</i></dt> 
<dd>Remove the access permissions for a transport type from small disconnected groups of segments and remove the segments if they end up with no access permission (defaults to removing groups under 500m).</dd> 
<dt><b>--prune-short</b>=<i>length</i></dt> 
<dd>Remove short segments (defaults to removing segments up to a maximum length of 5m).</dd> 
<dt><b>--prune-straight=</b>=<i>length</i></dt> 
<dd>Remove nodes in almost straight highways (defaults to removing nodes up to 3m offset from a straight line).</dd> 
<dt><i>filename.osm</i>, <i>filename.osc</i>, <i>filename.pbf</i>, <i>filename.o5m</i>, <i>filename.o5c</i></dt> 
<dd>Specifies the filename(s) to read data from. Filenames ending '.pbf' will be read as PBF, filenames ending in '.o5m' or '.o5c' will be read as O5M/O5C, otherwise as XML. Filenames ending '.bz2' will be bzip2 uncompressed (if bzip2 support compiled in). Filenames ending '.gz' will be gzip uncompressed (if gzip support compiled in). Filenames ending '.xz' will be xz uncompressed (if xz support compiled in). <p>Note: In version 2.5 of Routino the ability to read data from the standard input has been removed. This is because there is now the ability to read compressed files (bzip2, gzip, xz) and PBF files directly. Also using standard input the file type cannot be auto-detected from the filename.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<p>Example usage 1:</p>

<pre><b>planetsplitter</b> <b>--dir</b>=<i>data</i> <b>--prefix</b>=gb <i>great_britain.osm</i>
      </pre>
<p>This will generate the output files <i>data/gb-nodes.mem</i>, <i>data/gb-segments.mem</i> and <i>data/gb-ways.mem</i>. Multiple filenames can be specified on the command line and they will all be read in, combined and processed together.</p>
<p>Example usage 2:</p>

<pre><b>planetsplitter</b> <b>--dir</b>=data <b>--prefix</b>=gb <b>--parse-only</b>          <i>great_britain_part1.osm</i>
<b>planetsplitter</b> <b>--dir</b>=data <b>--prefix</b>=gb <b>--parse-only</b> <b>--append</b> <i>great_britain_part2.osm</i>
<b>planetsplitter</b> <b>--dir</b>=data <b>--prefix</b>=gb <b>--parse-only</b> <b>--append</b> ...
<b>planetsplitter</b> <b>--dir</b>=data <b>--prefix</b>=gb <b>--process-only</b>
      </pre>
<p>This will generate the same output files as the first example but parsing the input files is performed separately from the data processing. The first file read in must not use the <b>--append</b> option but the later ones must.</p>
<p>Example usage 3:</p>

<pre><b>planetsplitter</b> <b>--dir</b>=<i>data</i> <b>--prefix</b>=gb <b>--keep</b>    <i>great_britain.osm</i>
<b>planetsplitter</b> <b>--dir</b>=<i>data</i> <b>--prefix</b>=gb <b>--changes</b> <i>great_britain.osc</i>
      </pre>
<p>This will generate the same output files as the first example. The first command will process the complete file and keep some intermediate data for later. The second command will apply a set of changes to the stored intermediate data and keep the updated intermediate files for repeating this step later with more change data.</p>
<p>The parsing and processing can be split into multiple commands as it was in example 2 with the <b>--keep</b> option used with <b>--process-only</b> for the initial OSM file(s) and the <b>--changes</b> option used with <b>--parse-only</b> or <b>--process-only</b> for every OSC file.</p>
