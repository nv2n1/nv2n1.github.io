---
title: "sendfax(8)"
name: "sendfax"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sendfax/"
description: "sendfax – send group 3 fax files (G3 files) with a class 2 faxmodem"
---

<p>sendfax – send group 3 fax files (G3 files) with a class 2 faxmodem</p> <h2>SYNOPSIS</h2>
<pre><code>sendfax [-p] [-x&lt;debuglevel&gt;] [-v] [-l&lt;modemlines&gt;] [-m&lt;initstring&gt;] [-d&lt;polldirectory&gt;] [-C&lt;modemclass&gt;] [-S] [-n] [-r] [-D&lt;dialprefix&gt;] phone-number [g3file(s)]</code></pre><h2>DESCRIPTION</h2>
<p>Send the named g3 fax files to the fax machine at &quot;phone number&quot;. The g3 files can be created with <a href="/docs/linux/man/1-pbm2g3/">pbm2g3</a>(1) or GNU's GhostScript with the &quot;digifax&quot; driver.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-p</b></dt> 
<dd>Tells <i>sendfax</i> to try fax polling, that is, get any documents queued in the remote fax machine for you (used for weather maps and the like)</dd> 
<dt><b>-x &lt;debug level&gt;</b></dt> 
<dd>Use the given level of verbosity for logging - 0 means no logging, 5 is really noisy.</dd> 
<dt><b>-v</b></dt> 
<dd>Give some progress report on stdout.</dd> 
<dt><b>-l &lt;modem lines&gt;</b></dt> 
<dd>Use the given modem lines. Multiple lines can be separated by &quot;:&quot;. Example: sendfax -l tty1a:tty2a</dd> 
<dt><b>-m &lt;initstring&gt;</b></dt> 
<dd>Send an additional init string. This string is sent right after initializing the modem and setting it into class 2 mode. You can use this to set the speaker value, some special registers, whatsoever. The modem must return &quot;OK&quot;. If it returns &quot;ERROR&quot;, sendfax prints an error message and aborts. You do not have to prepend the &quot;AT&quot; prefix, but it won't do harm either.</dd> 
<dt><b>-d &lt;directory&gt;</b></dt> 
<dd>Specify the directory where polled fax files should go to. Defaults to &quot;.&quot; for the current directory. Unused if not polling a fax.</dd> 
<dt><b>-C &lt;class&gt;</b></dt> 
<dd>Tells <i>sendfax</i> how to treat the modem. Possible values for &lt;class&gt; are &quot;auto&quot; (default, try to find out which fax command set the modem supports), &quot;cls2&quot; (use the class 2 fax command set, even if the modem claims to support class 2.0) and &quot;c2.0&quot; (use the class 2.0 fax command set). Obviously, &quot;data&quot; (which is valid for &quot;mgetty -C ...&quot;) is not of much use here.</dd> 
<dt><b>-S</b></dt> 
<dd>Assume modem connection on stdin, do not try to lock or initialize anything. To take over existing connection (for interworking with vgetty et.al.) use with a dial string of &quot;T1&quot; (just a short beep, no phone number at all would confuse many modems, a pulse dialed number may confuse the telco switch) and &quot;-m ATX1&quot; (do not wait for dial tone).</dd> 
<dt><b>-n</b></dt> 
<dd>Tells <i>sendfax</i> to send the fax pages in ``normal'' (204x98 dpi) mode. Default is ``fine'' mode (204x196 dpi).</dd> 
<dt><b>-r</b></dt> 
<dd>If this option is given, <i>sendfax</i> will rename all the fax G3 files to ``&lt;filename&gt;.done'' after successfully sending this. This is intended to be used from ``faxrunq'', to make sure that a partially-sended fax isn't retransmitted as a whole every time. <p>If this option is set, sendfax will not (!) complain if not all files named on the command line exist.</p> </dd> 
<dt><b>-D &lt;dial prefix&gt;</b></dt> 
<dd>Override the default (set by sendfax.config or in policy.h) for the 'ATxxx' command to dial the remote number. This is rarely used from the command line, but you might want to use it in combination with faxrunqd's policy routing option (see example in faxrunqd.policy(5)).</dd> 
<dt><b>-M &lt;max speed&gt;</b></dt> 
<dd>Sets the maximum transmission (modem to modem) speed. This is only needed in very rare cases, because normally the modems negotiate the correct speed automatically. Example: &quot;-M 7200&quot;.</dd> 
<dt><b>-R &lt;max tries&gt;</b></dt> 
<dd>Sets the maximum number of attempts to transmit a given page, before <i>sendfax</i> gives up on this page. Normally it's not needed to change this - the default is &quot;(up to) 3 tries&quot; and that works quite well for most environments.  </dd>
</dl> <h2>CONFIG FILE</h2>
<p>If compiled accordingly, <i>sendfax</i> can read all its configuration from at run-time from a file, usually called /etc/mgetty/sendfax.config. See the documentation in the mgetty.info manual for details.</p>
 <h2>DIAGNOSTICS</h2>
<p><i>sendfax</i> returns an error code, according to the reason why the program terminated. If everything went OK, <i>sendfax</i> returns 0. If ``harmless'' errors (didn't cost money) occured, an error code below 10 is returned. If a dial attempt failed after the remote end picked up (it will cost money), a return code of 10 or higher is returned.</p>
<p>In Detail, the return codes are as follows:</p> <dl> 
<dt>0</dt> 
<dd>all pages have been transmitted successfully</dd> 
<dt>1</dt> 
<dd>error on the sendfax command line</dd> 
<dt>2</dt> 
<dd>cannot open fax device (e.g. due to locked modem)</dd> 
<dt>3</dt> 
<dd>cannot initialize modem (e.g. modem switched off)</dd> 
<dt>4</dt> 
<dd>dialup failed with BUSY</dd> 
<dt>5</dt> 
<dd>dialup failed with NO DIALTONE</dd> 
<dt>10</dt> 
<dd>dialup failed with ERROR or NO CARRIER (modem handshake failed)</dd> 
<dt>11</dt> 
<dd>waiting for XON failed (rarely seen)</dd> 
<dt>12</dt> 
<dd>transmitting or polling page(s) failed (connection dropped)</dd>
</dl> <p>Very detailed debug information is written to the log file. It can be found in &quot;/var/log/mgetty/fax/sendfax.log&quot;. If it doesn't contain enough details, enhance the log level with the &quot;-x&quot; option to sendfax, e.g. &quot;-x 5&quot;.</p>
<p>Many of the common problems and solutions are discussed in the mgetty manual and the FAQ. Please see the WWW page at http://alpha.greenie.net/mgetty/ for both.</p>

 <h2>REFERENCES</h2>
<p>The standard for Group 3 fax is defined in CCITT Recommendation T.4.</p> <h2>BUGS</h2>
<p><i>sendfax</i> should be able to put a header on the page.</p>
<p><i>sendfax</i> should be able to read TIFF g3 input files.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-g3cat/">g3cat</a>(1), <a href="/docs/linux/man/1-pbm2g3/">pbm2g3</a>(1), mgetty(1), <a href="/docs/linux/man/1-faxspool/">faxspool</a>(1), <a href="/docs/linux/man/1-faxrunq/">faxrunq</a>(1), <a href="/docs/linux/man/8-faxrunqd/">faxrunqd</a>(8)</p> <h2>AUTHOR</h2>
<p><i>sendfax</i> is Copyright (C) 1993 by Gert Doering, &lt;gert@greenie.muc.de&gt;.</p>
