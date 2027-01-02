---
title: "fexsend(1)"
name: "fexsend"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fexsend/"
description: "fexsend – CLI client for the F*EX service"
---

<p>fexsend – CLI client for the F*EX service</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>fexsend</code></td> <td>[<i>OPTIONS</i>] <i>file</i>... [@] <i>recipient</i>...</td> </tr>
</table><table> <tr> <td><code>fexsend</code></td> <td>[<i>special options</i>]</td> </tr>
</table><table> <tr> <td><code>fexsend</code></td> <td><i>-f #</i> <i>recipient</i>...</td> </tr>
</table><table> <tr> <td><code>fexsend</code></td> <td><i>-x #</i> [-C -k -D- K]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>F*EX (Frams' Fast File EXchange) is a service to send big (large, huge, giant, ...) files from a user A to a user B. This manual page documents briefly the <b>fexsend</b> command.</p>
<p>This manual page was written for the Debian distribution because the original program does not have a manual page.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>runs fexsend in verbose mode</dd> 
<dt><b>-d</b></dt> 
<dd>delete file on fex server</dd> 
<dt><b>-c</b></dt> 
<dd>compress file with gzip</dd> 
<dt><b>-g</b></dt> 
<dd>encrypt file with gpg</dd> 
<dt><b>-m </b><i>&lt;limit&gt;</i></dt> 
<dd>limit throughput to limit kB/s</dd> 
<dt><b>-i </b><i>&lt;tag&gt;</i></dt> 
<dd>use ID data <i>tag</i> from ID file</dd> 
<dt><b>-C </b><i>&lt;comment&gt;</i></dt> 
<dd>add comment to notification e-mail</dd> 
<dt><b>-k </b><i>&lt;max&gt;</i></dt> 
<dd>keep file <i>max</i> days on fex server</dd> 
<dt><b>-D</b></dt> 
<dd>delay auto-delete after download (until next cleanup)</dd> 
<dt><b>-K</b></dt> 
<dd>no auto-delete after download</dd> 
<dt><b>-M</b></dt> 
<dd>MIME-file (to be displayed in recipient's webbrowser)</dd> 
<dt><b>-o</b></dt> 
<dd>overwrite mode, do not resume</dd> 
<dt><b>-a </b><i>&lt;archive&gt;</i></dt> 
<dd>put files in archive (.zip .7z .tar .tgz)</dd> 
<dt><b>-s </b><i>&lt;stream&gt;</i></dt> 
<dd>read data from pipe and upload it with stream name</dd>
</dl> <h3>special options</h3>
<dl> 
<dt><b>-I</b></dt> 
<dd>initialize ID file or show ID</dd> 
<dt><b>-I </b><i>&lt;tag&gt;</i></dt> 
<dd>add alternate ID data (secondary logins) to ID file</dd> 
<dt><b>-l</b></dt> 
<dd>list sent files numbered (# needed for <b>-f</b> , <b>-x</b> and <b>-d</b> )</dd> 
<dt><b>-f </b><i>#</i></dt> 
<dd>forward already uploaded file to another recipient</dd> 
<dt><b>-x </b><i>#</i></dt> 
<dd>modify options <b>-C</b> <b>-k</b> <b>-D</b> <b>-K</b> for already uploaded file</dd> 
<dt><b>-d </b><i>#</i></dt> 
<dd>delete file on fex server (# file number, see output from fexsend -l)</dd> 
<dt><b>-Q</b></dt> 
<dd>check quotas</dd> 
<dt><b>-A</b></dt> 
<dd>edit server address book (aliases)</dd> 
<dt><b>-U</b></dt> 
<dd>generate and show authorized URL</dd> 
<dt><b>-H</b></dt> 
<dd>show hints and tips</dd> 
<dt><b>-V</b></dt> 
<dd>show version</dd>
</dl> <h2>EXAMPLES</h2>
<p>fexsend visualization.mpg framstag@domain.example <br/> fexsend -a images.zip *.jpg webmaster@domain.example,metoo <br/> lshw | fexsend -s hardware.list admin@domain.example</p> <h2>AUTHOR</h2>
<p>fexsend was written by Ulli Horlacher &lt;framstag@rus.uni-stuttgart.de&gt;</p>
<p>This manual page was written by Giuseppe Iuculano &lt;giuseppe@iuculano.it&gt; and Michael Bussmann &lt;debian@mb-net.net&gt; for the Debian project (but may be used by others).</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006-2014 Ulli Horlacher &lt;framstag@rus.uni-stuttgart.de&gt;. License: Perl Artistic</p> <h2>SEE ALSO</h2>
<p>fexget(1)</p>
