---
title: "expack(1)"
name: "expack"
section: "1"
letter: "e"
url: "/docs/linux/man/1-expack/"
description: "expack – manipulate Flex files"
---

<p>expack – manipulate Flex files</p>
 <h2>SYNOPSIS</h2>
<p>expack -a FLEXFILE FILE...</p><p>expack -c FLEXFILE FILE...</p><p>expack -x FLEXFILE [INDEX]</p><p>expack -i MANIFEST</p><p>expack -l FLEXFILE</p><h2>DESCRIPTION</h2>
<p><b>expack</b> is a command-line utility that lets you extract and create Flex files. Flex files are archives (which means that they act as containers for other files, somewhat like directories) used by <i>Ultima VII</i> to store most of its data. Note that the names of the original files are not stored in the Flex — files are only retrievable by their index.</p>
 <h3>Modes of operation</h3>
<dl> 
<dt><b>-a</b> Add</dt> 
<dd>--NOT IMPLEMENTED YET. FUTURE ENHANCEMENT-- This command adds one or more <i>FILE</i>s to the end of <i>FLEXFILE</i>.  </dd> 
<dt><b>-c</b> Create</dt> 
<dd>This command takes one or more <i>FILE</i>s and bundles them into <i>FLEXFILE</i>, overwriting it in the process.  </dd> 
<dt><b>-x</b> Extract</dt> 
<dd>Lets you extract the files contained within <i>FLEXFILE</i>. If <i>INDEX</i> is given only the file at this position will be unpacked, otherwise all files are extracted. The created files will be named <i>index</i><b>.u7o</b>.  </dd> 
<dt><b>-i</b> Input</dt> 
<dd>Similar to &quot;Create&quot;, this command creates <i>FLEXFILE</i> from a number of input files. However, &quot;Input&quot; takes the names of the input files from <i>MANIFEST</i> instead of the command line. <p><i>MANIFEST</i> must be a list of file names, one per line. The first name is that of the Flex file that is to be created, the rest are the input files used in building it.</p>  </dd> 
<dt><b>-l</b> List</dt> 
<dd>This command lists the contents of a <i>FLEXFILE</i>. It gives you the number of files contained within the Flex file, as well as the length of each file.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>expack -a animals.flx bee.wav</b></dt> 
<dd>Adds <b>bee.wav</b> to the Flex file <b>animals.flx</b>.  </dd> 
<dt><b>expack -a animals.flx hamster.wav snake.wav donkey.wav</b></dt> 
<dd>Adds <b>hamster.wav</b>, <b>snake.wav</b>, and <b>donkey.wav</b> to the Flex file <b>animals.flx</b>.  </dd> 
<dt><b>expack -c animals.flx duck.wav cat.wav cow.wav dog.wav</b></dt> 
<dd>Creates a new Flex file <b>animals.flx</b> containing <b>duck.wav</b>, <b>cat.wav</b>, <b>cow.wav</b>, and <b>dog.wav</b>.  </dd> 
<dt><b>expack -x text.flx 17</b></dt> 
<dd>Extracts the file at position <b>17</b>from<b>text.flx</b>into<b>17.u7o</b>.  </dd> 
<dt><b>expack -x text.flx</b></dt> 
<dd>Extracts all files from <b>text.flx</b> into files named <b>0.u7o</b>, <b>1.u7o</b>, <b>2.u7o</b>, etc.  </dd> 
<dt><b>expack -i wavlist</b></dt> 
<dd>With <b>wavlist</b> reading: <p>jmsfx.flx <br/> ant.wav <br/> bee.wav <br/> cat.wav</p> <p>will create a new Flex file <b>jmsfx.flx</b> consisting of <b>ant.wav</b>, <b>bee.wav</b>, and<b>cat.wav</b>.</p>  </dd> 
<dt><b>expack -l text.flx</b></dt> 
<dd>Lists the number and lenghts of files contained in <b>text.flx</b>.  </dd>
</dl> <h2>BUGS</h2>
<p>The &quot;Add&quot; command (<b>-a</b>) does not work yet.</p>
 <h2>AUTHOR</h2>
<p>This manpage was written by Robert Bihlmeyer based on a text by Marc Winterrowd. It may be freely redistributed and modified under the terms of the GNU General Public License version 2 or higher.</p>
