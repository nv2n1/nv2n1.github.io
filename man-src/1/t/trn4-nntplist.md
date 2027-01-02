---
title: "trn4-nntplist(1)"
name: "trn4-nntplist"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trn4-nntplist/"
description: "nntplist – obtain newsgroup list and other information from an NNTP server"
---

<p>nntplist – obtain newsgroup list and other information from an NNTP server</p> <h2>SYNOPSIS</h2>
<pre><code>nntplist [-x WildSpec] [-o OutputFile] [type]</code></pre><h2>DESCRIPTION</h2>
<p><b>nntplist</b> provides a convenient interface to the 'LIST' command of an NNTP server, allowing the downloading of information such as lists of newsgroups. It is in fact mostly intended to be used internally by various shell scripts which are in turn used by the <b>trn(1)</b> newsreader.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-x </b><i>WildSpec</i></dt> 
<dd>This option allows a wildcard specification to be passed to the server to limit the amount of information produced.</dd> 
<dt><b>-o </b><i>OutputFile</i></dt> 
<dd>This option specifies an output file into which the data from the server is saved. If this option is not given, the default is to write the data to standard output.</dd> 
<dt><i>type</i></dt> 
<dd>This specifies the type of information to be obtained from the server. It can be any of the LIST command arguments your server accepts. If <i>type</i> is not specified it defaults to ACTIVE.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>nntplist -x 'alt.*'</b></dt> 
<dd> <p>This lists all the alt. newsgroups your newsserver currently handles (ie those in its active file).</p>  </dd>
</dl> <h2>AUTHOR</h2>
<p>Stan Barber was the original author of nntplist.</p>
<p>Peter Maydell &lt;pmaydell@chiark.greenend.org.uk&gt; wrote this manual page.</p>
 <h2>SEE ALSO</h2>
<p><b>newsgroups</b>(1), <b>trn</b>(1)</p>
