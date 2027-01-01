---
title: "mgetty-fax(1)"
name: "mgetty-fax"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mgetty-fax/"
description: "fax – fax sending and receiving with mgetty+sendfax"
---

<p>fax – fax sending and receiving with mgetty+sendfax</p> <h2>SYNOPSIS</h2>
<p>faxspool [options] phone-number file</p><p>faxrm job-id</p><p>faxq [options]</p><p>faxrunq [options]</p><p>faxrunqd [options]</p><p>sendfax [options] phone-number file</p><p>mgetty [options] tty</p><p>pbm2g3 [options] [pbm-file]</p><p>g32pbm [options] [pbm-file]</p><p>g3cat [options] [g3-file(s)]</p><h2>DESCRIPTION</h2>
<p>This manpage very briefly describes every program from the mgetty+sendfax fax/modem software suite. For details, see the manpages for each program.</p>
<p><i>faxspool</i> is used to queue jobs for later transmission by fax. <i>faxspool</i> accepts different input formats, converts them into the proper format required by <i>sendfax</i> and places the jobs into the outgoing spool directory.</p>
<p><i>faxq</i> displays the current FAX work queue.</p>
<p><i>faxrm</i> removes one or more jobs from the current fax work queue. You have to specify the job id (returned by faxq) on the command line.</p>
<p><i>faxrunq</i> processes all the faxes in the fax work queue, and sends them one-by-one. If transmission isn't possible, the job will be retried later. While meant to be run from <i>cron,</i> <i>faxrunq</i> can as well be started from the shell (but you must have access to the fax queue and the modems, which means you must be 'root' or 'uucp')</p>
<p><i>faxrunqd</i> is a replacement for <i>faxrunq</i> to be used in environments that send a high number of faxes per day, or need more flexibility.</p>
<p><i>sendfax</i> is the backend used by faxrunq for actually sending the fax. It is not meant to be ever called directly, but can be used in own applications.</p>
<p><i>faxq-helper</i> is a helper program that is used by <i>faxspool,</i> <i>faxq</i> and <i>faxrm</i> to access the fax spool directory (which is not world-writeable since mgetty version 1.1.29).</p>

<p><i>mgetty</i> is the part of the program suite that handles incoming calls. Data calls are handled as <i>getty</i> does it (login, shell), while fax calls are handled internally. The received faxes are stored in /var/spool/fax/incoming. See the <a href="/docs/linux/man/8-mgetty/">mgetty</a>(8) manpage for details. <i>mgetty</i> can not be called directly, it must be called by /etc/init.</p>

<p><i>pbm2g3</i> is used to convert portable bitmaps to G3 fax data (for sendfax). Do not use the pbmtog3 program from the pbmplus or netpbm toolkit, it will create broken G3 data.</p>
<p><i>g32pbm</i> is used to convert received faxes (which are stored in G3 format) to portable bitmap format. PBM can be converted to other formats with the named pbmplus toolkit.</p>
<p><i>g3cat</i> is used to concat multiple G3 files, as <i>cat</i> does with text files.</p>
 <h2>FILES</h2>
<dl> 
<dt><b>/var/spool/fax/outgoing/</b></dt> 
<dd>outgoing fax spool directory</dd> 
<dt><b>/var/spool/fax/incoming/</b></dt> 
<dd>incoming faxes</dd> 
<dt><b>/usr/lib/mgetty-fax/</b></dt> 
<dd>The cover page program, faxq-helper, and a few font files live here.</dd> 
<dt><b>/etc/mgetty/</b></dt> 
<dd>most configuration files for mgetty and sendfax live here.</dd> 
<dt><b>/usr/sbin</b></dt> 
<dd>mgetty, sendfax and faxrunqd live here</dd> 
<dt><b>/usr/bin</b></dt> 
<dd>all the other programs</dd> 
<dt><b>/etc/mgetty/faxaliases</b></dt> 
<dd>global fax alias file</dd> 
<dt><b>$HOME/.faxnrs</b></dt> 
<dd>private fax alias file</dd> 
<dt><b>/etc/mgetty/fax.allow</b></dt> 
<dd>list of allowed users</dd> 
<dt><b>/etc/mgetty/fax.deny</b></dt> 
<dd>list of denied users</dd> 
<dt><b>/etc/mgetty/faxheader</b></dt> 
<dd>fax page header</dd> 
<dt><b>/usr/lib/mgetty-fax/make.coverpg</b></dt> 
<dd>program to create fax cover page (see <a href="/docs/linux/man/1-coverpg/">coverpg</a>(1)).</dd> 
<dt><b>/etc/mgetty/login.config</b></dt> 
<dd>login configuration file for mgetty.</dd> 
<dt><b>/etc/mgetty/dialin.config</b></dt> 
<dd>caller ID setup file for mgetty (optional).</dd> 
<dt><b>/etc/mgetty/mgetty.config</b></dt> 
<dd>runtime configuration file for mgetty (not implemented yet).</dd> 
<dt><b>/etc/mgetty/sendfax.config</b></dt> 
<dd>runtime configuration file for sendfax (optional).</dd>
</dl> <h2>BUGS</h2>
<p>Look into the responding man pages.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-faxspool/">faxspool</a>(1), <a href="/docs/linux/man/1-faxq/">faxq</a>(1), <a href="/docs/linux/man/1-faxrunq/">faxrunq</a>(1), <a href="/docs/linux/man/8-faxrunqd/">faxrunqd</a>(8), <a href="/docs/linux/man/8-sendfax/">sendfax</a>(8), <a href="/docs/linux/man/1-faxrm/">faxrm</a>(1), <a href="/docs/linux/man/8-mgetty/">mgetty</a>(8), <a href="/docs/linux/man/1-pbm2g3/">pbm2g3</a>(1), <a href="/docs/linux/man/1-g32pbm/">g32pbm</a>(1), <a href="/docs/linux/man/1-g3cat/">g3cat</a>(1), <a href="/docs/linux/man/5-faxqueue/">faxqueue</a>(5), <a href="/docs/linux/man/4-mgettydefs/">mgettydefs</a>(4), <a href="/docs/linux/man/1-coverpg/">coverpg</a>(1)</p>
<p>mgetty.info</p> <h2>AUTHOR</h2>
<p>The <i>mgetty+sendfax</i> program suite is Copyright (C) 1993-2010 by Gert Doering, &lt;gert@greenie.muc.de&gt;. Parts of the programs kindly donated by Chris Lewis, Paul Sutcliffe, Klaus Weidner, and numerous others.</p>
