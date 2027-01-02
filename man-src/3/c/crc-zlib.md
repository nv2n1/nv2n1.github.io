---
title: "crc-zlib(3)"
name: "crc-zlib"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crc-zlib/"
description: "crc-zlib – Message digest \"crc-zlib\""
---

<p>crc-zlib – Message digest &quot;crc-zlib&quot;</p> <h2>SYNOPSIS</h2>
<p>package require Tcl ?8.2?</p><p>package require Trf ?2.1.3?</p><p>crc-zlib ?options...? ?data?</p><h2>DESCRIPTION</h2>
<p>The command <b>crc-zlib</b> is one of several message digests provided by the package <b>trf</b>. See <b>trf-intro</b> for an overview of the whole package.</p>
<dl> 
<dt><b>crc-zlib</b> ?<i>options...</i>? ?<i>data</i>?</dt> 
<dd>The options listed below are understood by the digest if and only if the digest is <i>attached</i> to a channel. See section <b>IMMEDIATE versus ATTACHED</b> for an explanation of the term <i>attached</i>.</dd>
</dl> <dl> 
<dt><b>-mode</b> <b>absorb</b>|<b>write</b>|<b>transparent</b></dt> 
<dd>This option has to be present. The specified argument determines the behaviour of the digest in <i>attached</i> mode. <p>Beyond the argument values listed above all unique abbreviations are recognized too. Their meaning is explained below:</p> </dd>
</dl> <dl> 
<dt><b>absorb</b></dt> 
<dd>All data written to the channel is used to calculate the value of the message digest and then passed unchanged to the next level in the stack of transformations for the channel the digest is attached to. When the channel is closed the completed digest is written out too, essentially attaching the vlaue of the diggest after the information actually written to the channel. <p>When reading from the channel a value for the digest is computed too, and after closing of the channel compared to the digest which was attached, i.e. came behind the actual data. The option <b>-matchflag</b> has to be specified so that the digest knows where to store the result of said comparison. This result is a string and either &quot;<b>ok</b>&quot;, or &quot;<b>failed</b>&quot;.</p> </dd> 
<dt><b>write</b></dt> 
<dd>All data read from or written to the channel the digest is attached to is ignored and thrown away. Only a value for the digest of the data is computed. When the channel is closed the computed values are stored as ordered through the options <b>-write-destination</b>, <b>-write-type</b>, <b>-read-destination</b>, and <b>-read-type</b>.</dd> 
<dt><b>transparent</b></dt> 
<dd>This mode is a mixture of both <b>absorb</b> and <b>write</b> modes. As for <b>absorb</b> all data, read or written, passes through the digest unchanged. The generated values for the digest however are handled in the same way as for <b>write</b>.</dd>
</dl> 
<dl> 
<dt><b>-matchflag</b> <i>varname</i></dt> 
<dd>This option can be used if and only if the option &quot;<b>-mode</b> <b>absorb</b>&quot; is present. In that situation the argument is the name of a global or namespaced variable. The digest will write the result of comparing two digest values into this variable. The option will be ignored if the channel is write-only, because in that case there will be no comparison of digest values.</dd> 
<dt><b>-write-type</b> <b>variable</b>|<b>channel</b></dt> 
<dd>This option can be used for digests in mode <b>write</b> or <b>transparent</b>. Beyond the values listed above all their unique abbreviations are also allowed as argument values. The option determines the type of the argument to option <b>-write-destination</b>. It defaults to <b>variable</b>.</dd> 
<dt><b>-read-type</b> <b>variable</b>|<b>channel</b></dt> 
<dd>Like option <b>-write-type</b>, but for option <b>-read-destination</b>.</dd> 
<dt><b>-write-destination</b> <i>data</i></dt> 
<dd>This option can be used for digests in mode <b>write</b> or <b>transparent</b>. The value <i>data</i> is either the name of a global (or namespaced) variable or the handle of a writable channel, dependent on the value of option <b>-write-type</b>. The message digest computed for data written to the attached channel is written into it after the attached channel was closed. The option is ignored if the channel is read-only. <p><i>Note</i> that using a variable may yield incorrect results under tcl 7.6, due to embedded \0's.</p> </dd> 
<dt><b>-read-destination</b> <i>data</i></dt> 
<dd>This option can be used for digests in mode <b>write</b> or <b>transparent</b>. The value <i>data</i> is either the name of a global (or namespaced) variable or the handle of a writable channel, dependent on the value of option <b>-read-type</b>. The message digest computed for data read from the attached channel is written into it after the attached channel was closed. The option is ignored if the channel is write-only. <p><i>Note</i> that using a variable may yield incorrect results under tcl 7.6, due to embedded \0's.</p> </dd>
</dl> <p>The options listed below are always understood by the digest, <i>attached</i> versus <i>immediate</i> does not matter. See section <b>IMMEDIATE versus ATTACHED</b> for explanations of these two terms.</p> <dl> 
<dt><b>-attach</b> <i>channel</i></dt> 
<dd>The presence/absence of this option determines the main operation mode of the transformation. <p>If present the transformation will be stacked onto the <i>channel</i> whose handle was given to the option and run in <i>attached</i> mode. More about this in section <b>IMMEDIATE versus ATTACHED</b>.</p> <p>If the option is absent the transformation is used in <i>immediate</i> mode and the options listed below are recognized. More about this in section <b>IMMEDIATE versus ATTACHED</b>.</p> </dd> 
<dt><b>-in</b> <i>channel</i></dt> 
<dd>This options is legal if and only if the transformation is used in <i>immediate</i> mode. It provides the handle of the channel the data to transform has to be read from. <p>If the transformation is in <i>immediate</i> mode and this option is absent the data to transform is expected as the last argument to the transformation.</p> </dd> 
<dt><b>-out</b> <i>channel</i></dt> 
<dd>This options is legal if and only if the transformation is used in <i>immediate</i> mode. It provides the handle of the channel the generated transformation result is written to. <p>If the transformation is in <i>immediate</i> mode and this option is absent the generated data is returned as the result of the command itself.</p> </dd>
</dl> <h2>NOTES</h2>
<p>This command uses the same CRC polynomial as the CRC algorithm used by the zlib compression library (<i>http://www.gzip.org/zlib/</i>).</p> <h2>IMMEDIATE VERSUS ATTACHED</h2>
<p>The transformation distinguishes between two main ways of using it. These are the <i>immediate</i> and <i>attached</i> operation modes.</p>
<p>For the <i>attached</i> mode the option <b>-attach</b> is used to associate the transformation with an existing channel. During the execution of the command no transformation is performed, instead the channel is changed in such a way, that from then on all data written to or read from it passes through the transformation and is modified by it according to the definition above. This attachment can be revoked by executing the command <b>unstack</b> for the chosen channel. This is the only way to do this at the Tcl level.</p>
<p>In the second mode, which can be detected by the absence of option <b>-attach</b>, the transformation immediately takes data from either its commandline or a channel, transforms it, and returns the result either as result of the command, or writes it into a channel. The mode is named after the immediate nature of its execution.</p>
<p>Where the data is taken from, and delivered to, is governed by the presence and absence of the options <b>-in</b> and <b>-out</b>. It should be noted that this ability to immediately read from and/or write to a channel is an historic artifact which was introduced at the beginning of Trf's life when Tcl version 7.6 was current as this and earlier versions have trouble to deal with \0 characters embedded into either input or output.</p> <h2>SEE ALSO</h2>
<p>adler, crc, crc-zlib, haval, md2, md5, md5_otp, ripemd-128, ripemd-160, sha, sha1, sha1_otp, trf-intro</p> <h2>KEYWORDS</h2>
<p>authentication, crc, crc-zlib, hash, hashing, mac, message digest, zip, zlib</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 1996-2003, Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
