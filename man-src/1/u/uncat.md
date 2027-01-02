---
title: "uncat(1)"
name: "uncat"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uncat/"
description: "uncat – continuously reads stdin, splits up the data either by timeout or number of bytes read to process it"
---

<p>uncat – continuously reads stdin, splits up the data either by timeout or number of bytes read to process it</p> <h2>SYNOPSIS</h2>
<pre><code>uncat [-vo] [-t seconds] [-s size] prog</code></pre><h2>DESCRIPTION</h2>
<p><b>uncat</b> continuously reads stdin and repeatedly processes the data either after <i>seconds</i> timeout or maximal number of bytes <i>size</i> read. To process the data, <b>uncat</b> starts <i>prog</i> and feeds the data into <i>prog</i>'s standard input. <i>prog</i>'s standard output is redirected to standard error. <b>uncat</b> never writes to standard output.</p>
<p><i>prog</i> consist of one or more arguments.</p>
<p>If <i>prog</i> exits non-zero, <b>uncat</b> prints an error message, discards the data and continues to read stdin.</p>
<p>Note that <b>uncat</b> is not crash proof.</p>
<p><b>uncat</b> is used to run the <i>socklog-notify</i> service.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>verbose. Print verbose messages to stderr.</dd> 
<dt><b>-o</b></dt> 
<dd>once. Exit on end of input. Normally <b>uncat</b> continues waiting for data on standard input, even on end of file.</dd> 
<dt><b>-t <i>seconds</i></b></dt> 
<dd>timeout. Set the timeout to <i>seconds</i> seconds. Default is 300.</dd> 
<dt><b>-s <i>size</i></b></dt> 
<dd>Set the maximal number of bytes to <i>size</i>. Default is 1024.</dd>
</dl> <h2>SIGNALS</h2>
<p>If <b>uncat</b> receives a TERM signal, it starts to process the data in memory and exits as soon as possible.</p>
<p><b>uncat</b> also does this on end of input if the <b>-o</b> option was given.</p> <h2>EXIT CODES</h2>
<p><b>uncat</b> returns 0 after receiving a TERM signal. <b>uncat</b> returns 111 on error.</p> <h2>SEE ALSO</h2>
<p>socklog(8), socklog-conf(8), sv(8), runsv(8), svlogd(8), tryto(1)</p>
<p> <br/> https://smarden.org/socklog/ <br/> https://smarden.org/runit/</p> <h2>AUTHOR</h2>
<p>Gerrit Pape &lt;pape@smarden.org&gt;</p>
