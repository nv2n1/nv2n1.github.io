---
title: "ffindex_build(1)"
name: "ffindex_build"
section: "1"
letter: "f"
url: "/docs/linux/man/1-ffindex_build/"
description: "ffindex_build – build file index from files in directories"
---

<p>ffindex_build – build file index from files in directories</p> <h2>DESCRIPTION</h2>
<p>USAGE: ffindex_build [-a|-v] [-s] [-f file]* OUT_DATA_FILE OUT_INDEX_FILE [-d 2ND_DATA_FILE <b>-i</b> 2ND_INDEX_FILE] [DIR_TO_INDEX|FILE]*</p>
<dl> 
<dt><b>-a</b></dt> 
<dd>append files/indexes, also needed for sorting an already existing ffindex</dd> 
<dt><b>-d</b> FFDATA_FILE</dt> 
<dd>a second ffindex data file for inserting/appending</dd>
</dl>
<p><b>-i</b> FFINDEX_FILE a second ffindex index file for inserting/appending</p>
<dl> 
<dt><b>-f</b> FILE</dt> 
<dd>file containing a list of file names, one per line <b>-f</b> can be specified up to 4096 times</dd> 
<dt><b>-s</b></dt> 
<dd>sort index file, so that the index can queried. Another append operations can be done without sorting.</dd> 
<dt><b>-v</b></dt> 
<dd>print version and other info then exit</dd> 
<dt><b>-h</b></dt> 
<dd>display this help message</dd>
</dl>
<p>ENVIRONMENT</p>
<dl> 
 
<dd>FFINDEX_MAX_INDEX_ENTRIES - allocate memory for this number of entries</dd>
</dl> <h3>EXAMPLES:</h3>
<dl> 
 
<dd>Create a new ffindex containing all files from the &quot;bar/&quot; directory containing say myfile1.txt, myfile2.txt and sort (<b>-s</b>) it so that e.g. ffindex_get can use it.</dd> 
 
<dd>$ ffindex_build -s foo.ffdata foo.ffindex bar/</dd> 
 
<dd>Add (<b>-a</b>) more files: myfile3.txt, myfile4.txt.</dd> 
 
<dd>$ ffindex_build -a foo.ffdata foo.ffindex myfile3.txt myfile4.txt</dd> 
 
<dd>Oops, forgot to sort it (<b>-s</b>) so do it afterwards:</dd> 
 
<dd>$ ffindex_build -as foo.ffdata foo.ffindex</dd>
</dl> <h3>NOTE:</h3>
<dl> 
 
<dd>Compiled with a maximum key/filename length is 63 and default maximum entries 80000000. This can be changed in the sources.</dd>
</dl>
<p>Designed and implemented by Andreas Hauser &lt;andy@splashground.de&gt;.</p> <h2>BUGS</h2>
<p>User feedback is welcome, especially bugs, performance issues and last but not least convenience of the programs and API.</p>
<p>Email Andreas Hauser hauser@genzentrum.lmu.de.</p>
