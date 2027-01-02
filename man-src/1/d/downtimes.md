---
title: "downtimes(1)"
name: "downtimes"
section: "1"
letter: "d"
url: "/docs/linux/man/1-downtimes/"
description: "downtimes – display system downtime records made by downtimed(8)"
---

<p>downtimes – display system downtime records made by <b>downtimed</b>(8)</p> <h2>SYNOPSIS</h2>
<pre><code>downtimes [-d downtimedbfile] [-f timefmt] [-n num] [-s sleep] [-u]
downtimes -v
downtime [-d downtimedbfile] [-f timefmt] [-n num] [-s sleep] [-u]
downtime -v</code></pre><h2>DESCRIPTION</h2>
<p>The <b>downtimes</b> command displays the contents of the downtime database in human readable format. The downtime database is maintained by <b>downtimed</b>(8).</p>
<p>The singular form <b>downtime</b> displays details only about the last time the system was down, whereas the plural form <b>downtimes</b> displays all records in the database. The <b>-n</b> option can be used to specify the number of downtime records to display.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d <i>downtimedbfile</i></b></dt> 
<dd>Use the specified downtime database file instead of the system default.</dd> 
<dt><b>-f <i>timefmt</i></b></dt> 
<dd>Specify the time and date format to use when reporting using <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) syntax. The default is &quot;%F %T&quot;.</dd> 
<dt><b>-n <i>num</i></b></dt> 
<dd>Define how many latest downtime records to output. Default is all.</dd> 
<dt><b>-s <i>sleep</i></b></dt> 
<dd>Calculate the approximate crash time by specifying what was the sleep value of <b>downtimed</b>(8).</dd> 
<dt><b>-u</b></dt> 
<dd>Display times in UTC.</dd> 
<dt><b>-v</b></dt> 
<dd>Display the program version number, copyright message and the default settings.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The program exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p><b>downtimed</b>(8), <b><a href="/docs/linux/man/1-uptime/">uptime</a></b>(1), https://dist.epipe.com/downtimed/</p> <h2>BUGS</h2>
<p>The reporting accuracy in case of a system crash depends on how often the time stamp is updated.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009-2016 Janne Snabb. All rights reserved.</p>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<p>1. Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</p>
<p>2. Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</p>
<p>THIS SOFTWARE IS PROVIDED BY THE AUTHOR AND CONTRIBUTORS ``AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE AUTHOR OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
