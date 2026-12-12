---

title: "cd-info(1)"
name: "cd-info"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cd-info/"
description: "cd-info – shows Information about a CD or CD-image"
---

<p> cd-info &#8211; shows Information about a CD or CD-image</p>
<h2>SYNOPSIS</h2>
<p> <code>cd-info</code> [<i>OPTION</i>&#8230;]</p>
<h2>DESCRIPTION</h2>
<dl>
<dt><code>-a</code>, <code>--access-mode</code>=<i>STRING</i></dt>
<dd> Set CD access method</dd>
<dt><code>-d</code>, <code>--debug</code>=<i>INT</i></dt>
<dd> Set debugging to LEVEL</dd>
<dt><code>-T</code>, <code>--no-tracks</code></dt>
<dd> Don&#8217;t show track information</dd>
<dt><code>-A</code>, <code>--no-analyze</code></dt>
<dd> Don&#8217;t show filesystem analysis</dd>
<dt><code>--no-cddb</code></dt>
<dd> Don&#8217;t look up audio CDDB information or print it</dd>
<dt><code>-P</code>, <code>--cddb-port</code>=<i>INT</i></dt>
<dd> CDDB port number to use (default 8880)</dd>
<dt><code>-H</code>, <code>--cddb-http</code></dt>
<dd> Lookup CDDB via HTTP proxy (default no proxy)</dd>
<dt><code>--cddb-server</code>=<i>STRING</i></dt>
<dd> CDDB server to contact for information (default: freedb.freedb.org)</dd>
<dt><code>--cddb-cache</code>=<i>STRING</i></dt>
<dd> Location of CDDB cache directory (default ~/.cddbclient)</dd>
<dt><code>--cddb-email</code>=<i>STRING</i></dt>
<dd> Email address to give CDDB server (default me [at] home)</dd>
<dt><code>--no-cddb-cache</code></dt>
<dd> Disable caching of CDDB entries locally (default caches)</dd>
<dt><code>--cddb-timeout</code>=<i>INT</i></dt>
<dd> CDDB timeout value in seconds (default 10 seconds)</dd>
<dt><code>--no-device-info</code></dt>
<dd> Don&#8217;t show device info, just CD info</dd>
<dt><code>--no-disc-mode</code></dt>
<dd> Don&#8217;t show disc-mode info</dd>
<dt><code>--dvd</code></dt>
<dd> Attempt to give DVD information if a DVD is found.</dd>
<dt><code>-v</code>, <code>--no-vcd</code></dt>
<dd> Don&#8217;t look up Video CD information &#8211; for this build, this is always set</dd>
<dt><code>-I</code>, <code>--no-ioctl</code></dt>
<dd> Don&#8217;t show ioctl() information</dd>
<dt><code>-b</code>, <code>--bin-file</code>[=<i>FILE</i>]</dt>
<dd> set &quot;bin&quot; CD-ROM disk image file as source</dd>
<dt><code>-c</code>, <code>--cue-file</code>[=<i>FILE</i>]</dt>
<dd> set &quot;cue&quot; CD-ROM disk image file as source</dd>
<dt><code>-N</code>, <code>--nrg-file</code>[=<i>FILE</i>]</dt>
<dd> set Nero CD-ROM disk image file as source</dd>
<dt><code>-t</code>, <code>--toc-file</code>[=<i>FILE</i>]</dt>
<dd> set cdrdao CD-ROM disk image file as source</dd>
<dt><code>-i</code>, <code>--input</code>[=<i>FILE</i>]</dt>
<dd> set source and determine if &quot;bin&quot; image or device</dd>
<dt><code>--iso9660</code></dt>
<dd> print directory contents of any ISO-9660 filesystems</dd>
<dt><code>-C</code>, <code>--cdrom-device</code>[=<i>DEVICE</i>]</dt>
<dd> set CD-ROM device as source</dd>
<dt><code>-l</code>, <code>--list-drives</code></dt>
<dd> Give a list of CD-drives</dd>
<dt><code>--no-header</code></dt>
<dd> Don&#8217;t display header and copyright (for regression testing)</dd>
<dt><code>--no-joliet</code></dt>
<dd> Don&#8217;t use Joliet extensions</dd>
<dt><code>--no-rock-ridge</code></dt>
<dd> Don&#8217;t use Rock-Ridge-extension information</dd>
<dt><code>--no-xa</code></dt>
<dd> Don&#8217;t use XA-extension information</dd>
<dt><code>-q</code>, <code>--quiet</code></dt>
<dd> Don&#8217;t produce warning output</dd>
<dt><code>-V</code>, <code>--version</code></dt>
<dd> display version and copyright information and exit</dd></dl>
<h3>Help options:</h3>
<dl>
<dt>-?, <code>--help</code></dt>
<dd> Show this help message</dd>
<dt><code>--usage</code></dt>
<dd> Display brief usage message</dd></dl>
<h2>AUTHOR</h2>
<p> Rocky Bernstein rocky [at] gnu.org, based on the cdinfo program by Gerd Knorr &lt;kraxel [at] bytesex.org&gt; and Heiko Eissfeldt &lt;heiko [at] hexco.de&gt;</p>
<h2>COPYRIGHT</h2>
<p> Copyright &#169; 2003-2005, 2007-2008, 2011-2013 R. Bernstein<br/>
 This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. Have driver: GNU/Linux ioctl and MMC driver Have driver: cdrdao (TOC) disk image driver Have driver: bin/cuesheet disk image driver Have driver: Nero NRG disk image driver Default CD-ROM device: /dev/sr0</p>
<h2>SEE ALSO</h2>
<p> <tt><a href="/docs/linux/man/1-cd-drive/">cd-drive</a>(1)</tt> for CD-ROM characteristics; <tt><a href="/docs/linux/man/1-iso-info/">iso-info</a>(1)</tt> for information about an ISO-9660 image. </p>
