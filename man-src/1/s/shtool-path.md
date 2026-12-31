---

title: "shtool-path(1)"
name: "shtool-path"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shtool-path/"
description: "shtool-path – GNU shtool command dealing with shell path variables"
---

<p>shtool-path – GNU shtool command dealing with shell path variables</p> <h2>SYNOPSIS</h2>
<pre><code>shtool path [-s|--suppress] [-r|--reverse] [-d|--dirname] [-b|--basename] [-m|--magic] [-p|--path path] str [str ...]</code></pre><h2>DESCRIPTION</h2>
<p>This command deals with shell $PATH variables. It can find a program through one or more filenames given by one or more <i>str</i> arguments. It prints the absolute filesystem path to the program displayed on &quot;stdout&quot; plus an exit code of 0 if it was really found.</p> <h2>OPTIONS</h2>
<p>The following command line options are available.</p>
<dl> 
<dt><b>-s</b>, <b>--suppress</b></dt> 
<dd>Suppress output. Useful to only test whether a program exists with the help of the return code.</dd> 
<dt><b>-r</b>, <b>--reverse</b></dt> 
<dd>Transform a forward path to a subdirectory into a reverse path.</dd> 
<dt><b>-d</b>, <b>--dirname</b></dt> 
<dd>Output the directory name of <i>str</i>.</dd> 
<dt><b>-b</b>, <b>--basename</b></dt> 
<dd>Output the base name of <i>str</i>.</dd> 
<dt><b>-m</b>, <b>--magic</b></dt> 
<dd>Enable advanced magic search for &quot;&quot;perl&quot;&quot; and &quot;&quot;cpp&quot;&quot;.</dd> 
<dt><b>-p</b>, <b>--path</b> <i>path</i></dt> 
<dd>Search in <i>path</i>. Default is to search in $PATH.</dd>
</dl> <h2>EXAMPLE</h2>
<pre> #   shell script
 awk=`shtool path -p &quot;${PATH}:.&quot; gawk nawk awk`
 perl=`shtool path -m perl`
 cpp=`shtool path -m cpp`
 revpath=`shtool path -r path/to/subdir`
</pre> <h2>HISTORY</h2>
<p>The <b>GNU shtool</b> <b>path</b> command was originally written by Ralf S. Engelschall &lt;rse@engelschall.com&gt; in 1998 for <b>Apache</b>. It was later taken over into <b>GNU shtool</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-shtool/">shtool</a></b>(1), <b><a href="/docs/linux/man/1-which/">which</a></b>(1).</p>
