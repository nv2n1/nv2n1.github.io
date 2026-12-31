---

title: "tv_merge(1)"
name: "tv_merge"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tv_merge/"
description: "tv_merge – Merge (combine) two XMLTV files."
---

<p>tv_merge – Merge (combine) two XMLTV files.</p> <h2>SYNOPSIS</h2>
<pre><code>tv_merge [-t] -i FILE -m FILE -o FILE</code></pre><h2>DESCRIPTION</h2>
<p>Read XMLTV listings from two files and merge them together. Unlike tv_cat (which just joins files) this will update (add/replace/delete) the original XMLTV file with channels and programmes contained in the second file.</p>
<p>It works with multiple channels, and will insert any new programmes and delete any overlapping programmes.</p>
<p><b>IMPORTANT</b> The input files must be pre-sorted into datetime within channel order by using the &quot;--by-channel&quot; option to tv_sort:</p>

<pre>  tv_sort --by-channel --output FILE FILE
</pre>
<p>All programmes must have start and stop times.</p>
<p>(Note: programmes in the merged-in file <i>replace</i> any in the master file, i.e. data are not updated <i>within</i> programmes)</p>
<p>This program uses XML::TreePP which doesn't write &lt;DOCTYPE&gt; definitions in the output file. If you need to add a suitable &lt;DOCTYPE&gt; tag then use the optional -t parameter:</p>

<pre>  tv_merge -t -i FILE -m FILE -o FILE
</pre> <h2>EXAMPLE</h2>
<p>To merge all channels/programmes in <i>newadditions.xml</i> into <i>master.xml</i>, and write the output to <i>newmaster.xml</i> with a DOCTYPE tag:</p>

<pre>  tv_merge -t -i master.xml -m newadditions.xml -o newmaster.xml
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tv_sort/">tv_sort</a></b>(1), <b><a href="/docs/linux/man/3-xmltv/">XMLTV</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Copyright Geoff Westcott, February 2013.</p>
<p>This code is distributed under the GNU General Public License v2 (GPLv2).</p>
