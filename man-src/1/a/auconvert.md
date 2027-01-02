---
title: "auconvert(1)"
name: "auconvert"
section: "1"
letter: "a"
url: "/docs/linux/man/1-auconvert/"
description: "auconvert – perform various conversion operations on sound files"
---

<p>auconvert – perform various conversion operations on sound files</p> <h2>SYNOPSIS</h2>
<pre><code>auconvert [-file &lt;format&gt;] [-data &lt;format&gt;] [-rate &lt;sample rate&gt;] [-comment &lt;comment&gt;] [-raw &lt;data format&gt; &lt;num tracks&gt;] [-volume &lt;percent&gt;|`max'] [-?] [&lt;input file&gt;] [&lt;output file&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>auconvert</i> program can be used to convert from one sound file format, and/or data format to another. It can also change the comment, sampling rate, and volume of a sound file. Finally, <i>auconvert</i> can be used to convert raw audio data into a sound file. If no input file name is given, standard input will be used. If no output file name is given, the original file will be replaced by the converted file or standard out will be used if the input is coming from standard input.</p> <h2>OPTIONS</h2>
<p>The following options may be used with <i>auconvert</i>:</p>
<dl> 
<dt><b>-file</b> <i>format</i></dt> 
<dd>The output file format. The -? option will display a list of valid file formats.</dd> 
<dt><b>-data</b> <i>format</i></dt> 
<dd>The output data format. The -? option will display a list of valid data formats. Note that each file format may only support selected data formats.</dd> 
<dt><b>-rate</b> <i>sample rate</i></dt> 
<dd>The output sampling rate (in hertz).</dd> 
<dt><b>-comment</b> <i>comment</i></dt> 
<dd>The comment to be stored in the output file.</dd> 
<dt><b>-volume</b> <i>&lt;percent&gt;|`max'</i></dt> 
<dd>The volume option can be used in two ways. If the argument is a percentage, the output file volume will be converted to the specified percentage of the input volume. If the argument is the string `max', the output file volume will be converted to its maximum level.</dd> 
<dt><b>-raw</b> <i>&lt;data format&gt; &lt;num tracks&gt;</i></dt> 
<dd>This option is used to convert raw audio data into a sound file. <i>&lt;data format&gt;</i> is the data format of the raw data. <i>&lt;num tracks&gt;</i> specifies the number of tracks in the raw data. You must also use the <b>-file</b> and <b>-rate</b> options when converting raw data.</dd> 
<dt><b>-?</b></dt> 
<dd>Displays a usage message and a list of supported file and data formats.</dd>
</dl> <h2>SEE ALSO</h2>
<p>nas(1), auedit(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright 1993, 1994 Network Computing Devices, Inc.</p> <h2>AUTHOR</h2>
<p>Greg Renda, Network Computing Devices, Inc.</p>
