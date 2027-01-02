---
title: "fexget(1)"
name: "fexget"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fexget/"
description: "fexget – F*EX client"
---

<p>fexget – F*EX client</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>fexget</code></td> <td>[<i>OPTION</i>]... &lt;<i>F*EX-URL</i>&gt;...</td> </tr>
</table><table> <tr> <td><code>fexget</code></td> <td>[-v] -d &lt;<i>F*EX-URL</i>&gt;...</td> </tr>
</table><table> <tr> <td><code>fexget</code></td> <td>[-v] -f &lt;<i>F*EX-URL</i>&gt; &lt;<i>email-address</i>&gt;</td> </tr>
</table><table> <tr> <td><code>fexget</code></td> <td>[-v] -a</td> </tr>
</table><table> <tr> <td><code>fexget</code></td> <td>-l [-i <i>tag</i>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>F*EX (Frams' Fast File EXchange) is a service to send big (large, huge, giant, ...) files from a user A to a user B. This manual page documents briefly the <b>fexget</b> command.</p>
<p>This manual page was written for the Debian distribution because the original program does not have a manual page.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>runs fexget in verbose mode.</dd> 
<dt><b>-m </b><i>&lt;limit&gt;</i></dt> 
<dd>limit bandwidth to <i>limit</i> kB/s</dd> 
<dt><b>-s</b></dt> 
<dd>save to filename (-s- means: write to STDOUT/pipe)</dd> 
<dt><b>-o</b></dt> 
<dd>overwrite existing file</dd> 
<dt><b>-k</b></dt> 
<dd>keep the file on server after download</dd> 
<dt><b>-X</b></dt> 
<dd>do not extract archive files</dd> 
<dt><b>-d</b></dt> 
<dd>delete file on server</dd> 
<dt><b>-f </b><i>&lt;F*EX-URL&gt;</i></dt> 
<dd>forward a file to another recipient</dd> 
<dt><b>-a</b></dt> 
<dd>get all files (implies -X)</dd> 
<dt><b>-l</b></dt> 
<dd>list files on server</dd> 
<dt><b>-i </b><i>&lt;id&gt;</i></dt> 
<dd>tag alternate server/account</dd> 
<dt><b>-P </b><i>&lt;proxy&gt;:&lt;port&gt;</i></dt> 
<dd>use proxy for connection to the F*EX server</dd>
</dl>
<p>F*EX-URL may be a file number (see: fexget -l)</p> <h2>AUTHOR</h2>
<p>fexget was written by Ulli Horlacher &lt;framstag@rus.uni-stuttgart.de&gt;</p>
<p>This manual page was written by Giuseppe Iuculano &lt;giuseppe@iuculano.it&gt; and Michael Bussmann &lt;debian@mb-net.net&gt; for the Debian project (but may be used by others).</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006-2014 Ulli Horlacher &lt;framstag@rus.uni-stuttgart.de&gt;. License: Perl Artistic</p> <h2>SEE ALSO</h2>
<p>fexsend(1)</p>
