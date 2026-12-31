---

title: "faxspool(1)"
name: "faxspool"
section: "1"
letter: "f"
url: "/docs/linux/man/1-faxspool/"
description: "faxspool – queue and convert files for faxing with sendfax(8)"
---

<p>faxspool – queue and convert files for faxing with <a href="/docs/linux/man/8-sendfax/">sendfax</a>(8)</p> <h2>SYNOPSIS</h2>
<pre><code>faxspool [options] phone-number files...</code></pre><h2>DESCRIPTION</h2>
<p>Queue the named files for later transmission with <i><a href="/docs/linux/man/8-sendfax/">sendfax</a>(8).</i> The input files are converted to G3 fax files, spooled to /var/spool/fax/outgoing/&lt;dir&gt;/f*.g3, and queued for transmsssion to the fax address &quot;phone-number&quot;.</p>
<p>On top of each page, <i>faxspool</i> puts a header line, telling the other side the number of pages, your fax id, ..., whatever you like. The format of this line is configurable via the file <b>/etc/mgetty/faxheader</b> and per-user via the file <b>$HOME/.faxheader.</b> (you can select another one with the &quot;-h&quot; option, for example, one for your business faxes and one for the private stuff).</p>
<p>This file should contain a few lines of text, normally only one line, but more than one line is permitted. The text may use the tokens @T@ for the remote telephone number, @U@ for the sending user name, @N@ for his full name (fifth field of /etc/passwd, if not given with &quot;-F&quot;), @P@ for the page number and @M@ for the total number of pages. @D@ will be replaced by the string specified with the &quot;-D&quot; option (see below), @DATE@ will be substituted by the output of the `date` command, and @ID@ stands for the sender's fax number (FAX_STATION_ID). Finally, @S@ will be substituted by the JOB ID (Fxxxxxx).</p>
<p>If &quot;phone-number&quot; contains non-numeric characters, <i>faxspool</i> interprets it as an alias and tries to look it up in the files <b>/etc/mgetty/faxaliases</b> and <b>$HOME/.faxnrs.</b> These files have a very simple format: one line per alias, alias name first, whitespace (tab or blank), phone number. Optionally, you can place a short description of the receiver after the phone number, this will be used as if it had been specified with &quot;-D&quot; (an explicit &quot;-D&quot; flag overrides this).</p>
<p>Example: gert 0893244814 Gert Doering</p>

<p>Access control is handled similar to the way &quot;crontab&quot; does it: if a file /etc/mgetty/fax.allow exists, only those users listed in that file (one name per line) may use the fax service. If it does not exist, but a file /etc/mgetty/fax.deny exists, all users but those listed in that file may use <a href="/docs/linux/man/1-faxspool/">faxspool</a>(1), and if neither file exists, only root may send faxes. (Note: if the user name in the fax.allow file is followed by a blank, the rest of that line is ignored. Some other fax spooling software uses this to store additional information about the user sending the request).</p>

<p>Optionally, <i>faxspool</i> can generate user-customizable fax cover pages. It is quite easy to set up: if a file /etc/mgetty/make.coverpg exists and is executable, it is run with all relevant source/destination data on the command line, and its output is sent as the first page of the resulting fax. If $HOME/.make.coverpg exists, this file is used instead. See <a href="/docs/linux/man/1-coverpg/">coverpg</a>(1) for details.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b></dt> 
<dd>Tells <i>faxspool</i> to use normal resolution (as opposed to the default, fine resolution) both when converting files to G3 format and when transmitting (no effect on pbm files)</dd> 
<dt><b>-h &lt;text file&gt;</b></dt> 
<dd>Use <b>&lt;text file&gt;</b> for the FAX header line(s). The default format file for <i>faxspool</i> is <b>/etc/mgetty/faxheader. '-' means 'no header line'.</b></dd> 
<dt><b>-q</b></dt> 
<dd>do not output progress messages (file ... is format ..., spooling to ...). Error messages will be seen anyway.</dd> 
<dt><b>-f &lt;mail address&gt;</b></dt> 
<dd>Use the address given for the status mail that <a href="/docs/linux/man/1-faxrunq/">faxrunq</a>(1) sends after completing / dequeueing the request. If no mail address is specified, the requesting user (on the local machine) gets the mail.</dd> 
<dt><b>-u &lt;user name&gt;</b></dt> 
<dd>Do not use the current user ID for authentication purposes but the user name specified. Since this can lead to easy breach of security, only &quot;trusted&quot; users may use this flag. Currently, those users are &quot;root&quot;, &quot;lp&quot; and &quot;daemon&quot; (hardwired into the code). Note: the status mail will still go to the user running <a href="/docs/linux/man/1-faxspool/">faxspool</a>(1) unless changed with &quot;-f&quot;.</dd> 
<dt><b>-D &lt;destination&gt;</b></dt> 
<dd>Verbose form of the fax's destination. Used only for informational purposes, that is, <a href="/docs/linux/man/1-faxq/">faxq</a>(1) will show it, <a href="/docs/linux/man/1-faxrunq/">faxrunq</a>(1) will put it into the return mail (&quot;Subject: your fax to ...&quot;), and a @D@ in the page header will be replaced by it.</dd> 
<dt><b>-F &lt;description&gt;</b></dt> 
<dd>Full name or similar description of the sending user (if not specified, the full name field from /etc/passwd will be used). Used only for informational purposes, that is, <a href="/docs/linux/man/1-faxspool/">faxspool</a>(1) will substitute a @N@ in the page header file with it, and it will be passed to the cover page program (if used) as &lt;sender-NAME&gt;.</dd> 
<dt><b>-P &lt;priority&gt;</b></dt> 
<dd>Sets the priority of the fax in the queue. 9 is highest (meaning: faxes get sent out first), 1 is lowest. If nothing is specified, a default value of 5 is used. Right now, only <i>faxrunqd</i> understands priority, <i>faxrunq</i> will silently ignore it.</dd> 
<dt><b>-C &lt;cover page program&gt;</b></dt> 
<dd>Specify that the named program is to be used to generate a cover page for the fax that is being queued. How the program is called is described in the <a href="/docs/linux/man/1-coverpg/">coverpg</a>(1) manpage. <p>The special program name &quot;-&quot; is used to specify &quot;no coverpage at all&quot;.</p> <p>No message is issued if the program isn't found, or cannot be executed, faxspool will simply queue the fax without cover page.</p> <p>The default cover page program used is $HOME/.make.coverpg; if this file doesn't exist /etc/mgetty/make.coverpg is used. (However, if $HOME/.make.coverpg exists, but is not executable, no coverpage is used at all.)</p> </dd> 
<dt><b>-p</b></dt> 
<dd>Spool a request that will try polling (see &quot;sendfax -p&quot;). The implementation isn't too smart yet, the polled files will simply go into the job's spool directory.</dd> 
<dt><b>-t &lt;hh:mm&gt;</b></dt> 
<dd>Don't send the fax before the time given. It may not be sent exactly at &lt;hh:mm&gt;, but the first time <i>faxrunq</i> runs after that time. If the fax cannot be sent successfully before midnight, it won't be sent on the next day until &lt;hh:mm&gt;!</dd> 
<dt><b>-t &lt;hh:mm&gt;-&lt;hh:mm&gt;</b></dt> 
<dd>Only send the fax in the time range between those two times. This is only implemented in <i>faxrunqd.</i> If the second time specified is 'earlier' than the first time, it is interpreted as a time range crossing midnight.</dd> 
<dt><b>-A &lt;data&gt;</b></dt> 
<dd>pass faxspool a chunk of data that is ignored (so you can put anything you want here), but written to all the log files (acct.log, sendfax.log). This can be used to tag faxes as private/corporate, to tag faxes with the customer ID to use for billing, or something along that lines.</dd> 
<dt><b>-m &lt;phone1&gt; &lt;phone2&gt; &lt;phone3&gt; ... --</b></dt> 
<dd>Multicasting - send the specified files to all phone numbers in the list given after &quot;-m&quot;. The list is terminated with &quot;--&quot;. &quot;-m&quot; has to be the last option on the command line (not implemented yet).</dd> 
<dt><b>-M &lt;file name&gt;</b></dt> 
<dd>Multicasting - read a list of telephone numbers to send the fax to from the given file. Do not use in conjunction with &quot;-m&quot; (not implemented yet).</dd> 
<dt><b>-c</b></dt> 
<dd>Copy source files to a sub directory &quot;.source-files/&quot; in the fax queue directory (most likely, you won't ever need this - I needed it for one project, so it's here and documented. Don't ask what it's good for).</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/var/spool/fax/outgoing/*</b></dt> 
<dd>fax spool directory</dd> 
<dt><b>/etc/mgetty/faxaliases</b></dt> 
<dd>global fax alias file</dd> 
<dt><b>$HOME/.faxnrs</b></dt> 
<dd>private fax alias file</dd> 
<dt><b>/etc/mgetty/fax.allow</b></dt> 
<dd>list of allowed users</dd> 
<dt><b>/etc/mgetty/fax.deny</b></dt> 
<dd>list of denied users</dd> 
<dt><b>/etc/mgetty/faxheader</b></dt> 
<dd>default fax page header</dd> 
<dt><b>/etc/mgetty/make.coverpg</b></dt> 
<dd>program to create fax cover page (see <a href="/docs/linux/man/1-coverpg/">coverpg</a>(1)).</dd> 
<dt><b>/etc/mgetty/faxspool.rules</b></dt> 
<dd>program to control which file extentions are recognized (.txt, .ps, ...) and how those file formats should be converted to G3.</dd> 
<dt><b>/usr/lib/mgetty-fax/faxq-helper</b></dt> 
<dd>this a small C helper program that facilitates access to the fax spool queue (which is since mgetty 1.1.29 no longer world-writeable)</dd>
</dl> <h2>BUGS</h2>
<p><i>faxspool</i> is not too smart about recognizing file types</p>
<p>Use of <i>faxspool -n</i> with bitmap files may give wrong results, depending on the aspect ratio of the input files.</p>
<p>Multicasting with the -m and -M options is not implemented yet.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-g3cat/">g3cat</a>(1), <a href="/docs/linux/man/1-pbm2g3/">pbm2g3</a>(1), <a href="/docs/linux/man/8-sendfax/">sendfax</a>(8), <a href="/docs/linux/man/1-faxrunq/">faxrunq</a>(1), <a href="/docs/linux/man/8-faxrunqd/">faxrunqd</a>(8), <a href="/docs/linux/man/1-faxq/">faxq</a>(1), <a href="/docs/linux/man/5-faxqueue/">faxqueue</a>(5), <a href="/docs/linux/man/1-coverpg/">coverpg</a>(1)</p> <h2>AUTHOR</h2>
<p><i>faxspool</i> is Copyright (C) 1993-2002 by Gert Doering, &lt;gert@greenie.muc.de&gt;. Access control and alias handling suggested by Caz Yokoyama, &lt;caz@shoki.osk.psq.mei.co.jp&gt;.</p>
