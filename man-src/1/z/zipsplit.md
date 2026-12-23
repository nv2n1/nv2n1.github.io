---

title: "zipsplit(1)"
name: "zipsplit"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zipsplit/"
description: "zipsplit – split a zipfile into smaller zipfiles"
---

<p>zipsplit – split a zipfile into smaller zipfiles</p>
 <h2>SYNOPSIS</h2>
<pre><code>zipsplit [-t] [-i] [-p] [-s]
    [-n size] [-r room] [-b path]
    [-h] [-v] [-L] zipfile</code></pre><h2>ARGUMENTS</h2><p>zipfile Zipfile to split.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b></dt> 
<dd>Report how many files it will take, but don't make them.</dd> 
<dt><b>-i</b></dt> 
<dd>Make index (zipsplit.idx) and count its size against first zip file.</dd> 
<dt><b>-n size</b></dt> 
<dd>Make zip files no larger than &quot;size&quot; (default = 36000).</dd> 
<dt><b>-r room</b></dt> 
<dd>Leave room for &quot;room&quot; bytes on the first disk (default = 0).</dd> 
<dt><b>-b path</b></dt> 
<dd>Use path for the output zip files.</dd> 
<dt><b>-p</b></dt> 
<dd>Pause between output zip files.</dd> 
<dt><b>-s</b></dt> 
<dd>Do a sequential split even if it takes more zip files.</dd> 
<dt><b>-h</b></dt> 
<dd>Show a short help.</dd> 
<dt><b>-v</b></dt> 
<dd>Show version information.</dd> 
<dt><b>-L</b></dt> 
<dd>Show software license.  </dd>
</dl> <h2>DESCRIPTION</h2>
<p><i>zipsplit</i> reads a zipfile and splits it into smaller zipfiles.</p>
 <h2>EXAMPLES</h2>
<p>To be filled in.</p>
 <h2>BUGS</h2>
<p>Does not yet support large (&gt; 2 GB) or split archives.</p>
 <h2>SEE ALSO</h2>
<p>zip(1), <a href="/docs/linux/man/1-unzip/">unzip</a>(1)</p> <h2>AUTHOR</h2>
<p>Info-ZIP</p>
