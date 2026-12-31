---

title: "ftff(1)"
name: "ftff"
section: "1"
letter: "f"
url: "/docs/linux/man/1-ftff/"
description: "ftff – fault tolerant file find utility"
---

<p>ftff – fault tolerant file find utility</p> <h2>SYNOPSIS</h2>
<pre><code>ftff [-#fFhIpq][-t#][start_directory] file_to_find</code></pre><h2>DESCRIPTION</h2>
<p><b>ftff</b> recursively descends the directory hierarchy and reports all objects in the file system with a name that approximately matches the given filename.</p>
<p><b>ftff</b> achieves fault tolerance by calculating the so called Weighted Levenshtein Distance. The Levenshtein Distance is defined as the minimum number of character insertions, deletions and replacements that transform a string <i>A</i> into a string <i>B.</i></p>
<p><b>ftff</b> behaves like</p>
<p>'find start_directory -name file_to_find -print'</p>
<p>with the following differences:</p>
<dl> 
<dt>-</dt> 
<dd>ftff is fault tolerant</dd> 
<dt>-</dt> 
<dd>ftff is NOT case sensitive</dd> 
<dt>-</dt> 
<dd>the level of fault tolerance can be adjusted by specifying the optional parameter <b>tolerance.</b> A <b>tolerance</b> of 0 specifies exact match.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><i>-h</i></dt> 
<dd>Prints a little help/usage information.</dd> 
<dt><i>-f</i></dt> 
<dd>Follow symbolic links on directories. Note: a symbolic link like &quot;somewhere -&gt; ..&quot; causes naturally an endless loop. By default <b>ftff</b> does not follow symbolic links to directories.</dd> 
<dt><i>-F</i></dt> 
<dd>Classify the file type by appending a character to each file name. This character is: <br/> <i>'*'</i> for regular files that are executable <br/> <i>'/'</i> for directories <br/> <i>'@'</i> for symbolic links <br/> <i>'|'</i> for FIFOs <br/> <i>'='</i> for sockets</dd> 
<dt><i>-p</i></dt> 
<dd>print the actual distance value in front of the filename. This value is equal to the number of insertions, deletions and replacements necessary to transform the file that was found into the search key (the file_to_find).</dd> 
<dt><i>-q</i></dt> 
<dd>keep quiet and do not print any warning about non readable directories.</dd> 
<dt><i>-# or -t#</i></dt> 
<dd>Set the fault tolerance level to #. The fault tolerance level is an integer in the range 0-255. It specifies the maximum number of errors permitted in finding the approximate match. The default tolerance is (strlen(searchpattern) - number of wildcards)/6 + 1</dd> 
<dt><i>-I</i></dt> 
<dd>Do case sensitive search (default is case in-sensitive)</dd> 
<dt><i>file_to_find</i></dt> 
<dd>The filename to search for. '*' and '?' can be used as wildcards. <br/> '?' denotes one single character. <br/> '*' denotes an arbitrary number of characters.</dd> 
<dt><i>start_directory</i></dt> 
<dd>The directory to start the search. The current directory is the default.</dd>
</dl>
<p>The last argument to ftff is not parsed for options as the program needs at least one file-name argument. This means that <i>ftff -x</i> will not complain about a wrong option but search for the file named -x.</p> <h2>EXAMPLE</h2>
<p><i>ftff</i> samething</p>
<p>This will e.g. find a file called something or sameting or sum-thing or ...</p>
<p>To find all files that start with any prefix, have something like IOComm in between and end on a two letter suffix:</p>
<p><i>ftff</i> '*iocomm.??'</p>
<p>To find all files that exactly start with the prefix DuPeg:</p>
<p><i>ftff -0</i> 'dupeg*'</p> <h2>BUGS</h2>
<p>The wildcards <b>'?'</b> and <b>'*'</b> can not be escaped. These characters function always as wildcards. This is however not a big problem since there is normally hardly any file that has these characters in its name.</p> <h2>AUTHOR</h2>
<p>Guido Socher (guido@linuxfocus.org)</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-whichman/">whichman</a></b>(1), <b><a href="/docs/linux/man/1-find/">find</a></b>(1)</p>
