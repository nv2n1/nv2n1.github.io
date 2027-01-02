---
title: "bz2(3)"
name: "bz2"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bz2/"
description: "bz2 – Data compression \"bz2\""
---

<p>bz2 – Data compression &quot;bz2&quot;</p> <h2>SYNOPSIS</h2>
<p>package require Tcl ?8.2?</p><p>package require Trf ?2.1.3?</p><p>bz2 ?options...? ?data?</p><h2>DESCRIPTION</h2>
<p>The command <b>bz2</b> is one of several data compressions provided by the package <b>trf</b>. See <b>trf-intro</b> for an overview of the whole package.</p>
<p>The command is based on the Burroughs-Wheeler transformation as implemented by the bzip2 compression library (<i>http://sources.redhat.com/bzip2/</i>).</p>
<dl> 
<dt><b>bz2</b> ?<i>options...</i>? ?<i>data</i>?</dt> 

</dl> <dl> 
<dt><b>-mode</b> <b>compress</b>|<b>decompress</b></dt> 
<dd>This option has to be present and is always understood by the compression. <p>For <i>immediate</i> mode the argument value specifies the operation to use. For an <i>attached</i> compress it specifies the operation to use for <i>writing</i>. Reading will automatically use the reverse operation. See section <b>IMMEDIATE versus ATTACHED</b> for explanations of these two terms.</p> <p>Beyond the argument values listed above all unique abbreviations are recognized too.</p> <p><b>Compress</b> causes the compression of arbitrary (most likely binary) data. <b>Decompression</b> does the reverse .</p> </dd> 
<dt><b>-level</b> <i>integer</i></dt> 
<dd>Specifies the compression level. Is either the string <b>default</b> or an integer number in the range <b>1</b> (minimal compression) to <b>9</b> (maximal compression).</dd> 
<dt><b>-attach</b> <i>channel</i></dt> 
<dd>The presence/absence of this option determines the main operation mode of the transformation. <p>If present the transformation will be stacked onto the <i>channel</i> whose handle was given to the option and run in <i>attached</i> mode. More about this in section <b>IMMEDIATE versus ATTACHED</b>.</p> <p>If the option is absent the transformation is used in <i>immediate</i> mode and the options listed below are recognized. More about this in section <b>IMMEDIATE versus ATTACHED</b>.</p> </dd> 
<dt><b>-in</b> <i>channel</i></dt> 
<dd>This options is legal if and only if the transformation is used in <i>immediate</i> mode. It provides the handle of the channel the data to transform has to be read from. <p>If the transformation is in <i>immediate</i> mode and this option is absent the data to transform is expected as the last argument to the transformation.</p> </dd> 
<dt><b>-out</b> <i>channel</i></dt> 
<dd>This options is legal if and only if the transformation is used in <i>immediate</i> mode. It provides the handle of the channel the generated transformation result is written to. <p>If the transformation is in <i>immediate</i> mode and this option is absent the generated data is returned as the result of the command itself.</p> </dd>
</dl> <h2>IMMEDIATE VERSUS ATTACHED</h2>
<p>The transformation distinguishes between two main ways of using it. These are the <i>immediate</i> and <i>attached</i> operation modes.</p>
<p>For the <i>attached</i> mode the option <b>-attach</b> is used to associate the transformation with an existing channel. During the execution of the command no transformation is performed, instead the channel is changed in such a way, that from then on all data written to or read from it passes through the transformation and is modified by it according to the definition above. This attachment can be revoked by executing the command <b>unstack</b> for the chosen channel. This is the only way to do this at the Tcl level.</p>
<p>In the second mode, which can be detected by the absence of option <b>-attach</b>, the transformation immediately takes data from either its commandline or a channel, transforms it, and returns the result either as result of the command, or writes it into a channel. The mode is named after the immediate nature of its execution.</p>
<p>Where the data is taken from, and delivered to, is governed by the presence and absence of the options <b>-in</b> and <b>-out</b>. It should be noted that this ability to immediately read from and/or write to a channel is an historic artifact which was introduced at the beginning of Trf's life when Tcl version 7.6 was current as this and earlier versions have trouble to deal with \0 characters embedded into either input or output.</p> <h2>SEE ALSO</h2>
<p>bz2, trf-intro, zip</p> <h2>KEYWORDS</h2>
<p>Burroughs-Wheeler, bz2, compression, data compression, decompression</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 1996-2003, Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
