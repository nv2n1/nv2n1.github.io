---

title: "hugin_hdrmerge(1)"
name: "hugin_hdrmerge"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hugin_hdrmerge/"
description: "hugin_hdrmerge – Merge overlapping images"
---

<p>hugin_hdrmerge – Merge overlapping images</p> <h2>SYNOPSIS</h2>
<pre><code>hugin_hdrmerge [options] -o output.exr input-files</code></pre><h2>DESCRIPTION</h2>
<p>TODO.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-o</b> <i>prefix</i></dt> 
<dd>Output file</dd> 
<dt><b>-m</b> <i>mode</i></dt> 
<dd>Merge mode, can be one of: avg, avg_slow, khan (default), if avg, no <b>-i</b>, <b>-s</b>, or <b>-d</b> options apply</dd> 
<dt><b>-i</b> <i>iter</i></dt> 
<dd>Number of iterations to execute (default is 1)</dd> 
<dt><b>-c</b></dt> 
<dd>Only consider pixels that are defined in all images (avg mode only)</dd> 
<dt><b>-s</b> <i>file</i></dt> 
<dd>Debug files to save each iteration, can be one of:</dd>
</dl> <dl> 
<dt>a - all debug files (can only be used alone)</dt> 
 
<dt>w - calculated weights from each iteration</dt> 
 
<dt>r - result image from each iteration</dt> 
 
<dt>s - source images before processing</dt> 

</dl> <p>If verbose &gt;= 3, all debug files are output unless specified</p> <dl> 
<dt><b>-a</b> <i>calcs</i></dt> 
<dd>Apply one or more advanced calculations, can be one or more of:</dd>
</dl> <dl> 
<dt>b - biasing weights logarithmically</dt> 
 
<dt>c - choose pixels with highest weight instead of averaging (overrides options <b>-a</b> <i>b</i> and <b>-a</b> <i>d</i>)</dt> 
 
<dt>d - choose a pixel with the highest weight instead of averaging when all pixel weights are within 10% of each other</dt> 
 
<dt>h - favour a high signal to noise ratio</dt> 
 
<dt>i - ignore alpha channel</dt> 

</dl> 
<dl> 
<dt><b>-e</b></dt> 
<dd>Export each initial weight to &lt;input_file_paths&gt;_iw.&lt;ext&gt;</dd> 
<dt><b>-l</b></dt> 
<dd>Load a previously exported initial weight with respect to the input file names <p>NOTE: if both <b>-e</b> and <b>-l</b> options are on, the program will calculate and save the initial weights, then wait until user indicates that it can continue by loading the previously saved weights</p> </dd> 
<dt><b>-v</b></dt> 
<dd>Verbose, print progress messages, repeat for even more verbose output</dd> 
<dt><b>-h</b></dt> 
<dd>Display help summary.</dd>
</dl> <h2>AUTHORS</h2>
<p>Written by Jing Jin. Also contains contributions from Pablo d'Angelo, Douglas Wilkins, Ippei Ukai, Ed Halley, Bruno Postle, Gerry Patterson and Brent Townshend.</p>
<p>This man page was written by Cyril Brulebois &lt;cyril.brulebois@enst-bretagne.fr&gt; and is licensed under the same terms as the hugin package itself.</p>
