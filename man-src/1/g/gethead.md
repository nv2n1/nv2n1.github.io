---

title: "gethead(1)"
name: "gethead"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gethead/"
description: "gethead – Print FITS or IRAF header keyword values"
---

<p>gethead - Print FITS or IRAF header keyword values</p> <h2>Synopsis</h2>
<pre><code>gethead [-hptv] [-d pathname] [-n num] &lt;FITS or IRAF file&gt; kw1 kw2 ... kwn</code></pre><h2>Description</h2>
<p>Print values of the specified keywords from the given image header. By default they are all listed on one line, separated by spaces. The <i>-v</i> flag causes the keyword names and values to be printed, one keyword per line. To read keywords from a list of files, substitute @&lt;listfile&gt; for the file names on the command line. To read a lot of keywords, put them, one per line, in a file and substitute @&lt;keylistfile&gt; on the command line. If two @ commands are present, the program will figure out which contains file names and which contains keywords.</p>
 <h2>Options</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>List file name even if keywords are not found</dd> 
<dt><b>-d</b></dt> 
<dd>Root directory for input files (default is cwd)</dd> 
<dt><b>-e</b></dt> 
<dd>Output keyword=value's on one line per file</dd> 
<dt><b>-f</b></dt> 
<dd>Never print filenames (default is to print them if more than one)</dd> 
<dt><b>-g</b></dt> 
<dd>Output keyword=value's on one line per keyword</dd> 
<dt><b>-h</b></dt> 
<dd>flag causes the keyword names to be printed at top of columns.</dd> 
<dt><b>-n</b></dt> 
<dd>Number of decimal places in numeric output</dd> 
<dt><b>-o</b></dt> 
<dd>OR conditions instead of ANDing them</dd> 
<dt><b>-p</b></dt> 
<dd>Print full pathnames of files</dd> 
<dt><b>-t</b></dt> 
<dd>flag causes the output to be in tab-separated tables with keyword column headings.</dd> 
<dt><b>-u</b></dt> 
<dd>Always print ___ if keyword not found, event if only one keyword in search</dd> 
<dt><b>-v</b></dt> 
<dd>Print output as &lt;keyword&gt;=&lt;value&gt;, one per line  </dd>
</dl> <h2>Web Page</h2>
<p>http://tdc-www.harvard.edu/software/wcstools/gethead.html</p>
 <h2>Author</h2>
<p>Jessica Mink, SAO (jmink@cfa.harvard.edu)</p>
