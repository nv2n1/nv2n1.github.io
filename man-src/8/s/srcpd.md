---
title: "srcpd(8)"
name: "srcpd"
section: "8"
letter: "s"
url: "/docs/linux/man/8-srcpd/"
description: "srcpd – SRCP speaking daemon"
---

<p>srcpd – SRCP speaking daemon</p>
 <h2>SYNOPSIS</h2>
<pre><code>srcpd [ options ]</code></pre><h2>DESCRIPTION</h2>
<p>This is not a complete manual. You have to consult the project home page at http://srcpd.sourceforge.net/ for full documentation!</p>
<p><b>srcpd</b> is a UNIX daemon speaking the Simple Railroad Command Protocol (SRCP).</p>
<p>Upon start up it reads in the system wide configuration file named <b>srcpd.conf</b>. Contents and structure of this XML-file is explained in detail in the <b>srcpd.conf (5)</b> man page. The SRCP specification is published on http://srcpd.sourceforge.net/srcp.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Prints some useful help about command line options and exit</dd> 
<dt><b>-n</b></dt> 
<dd>Do not daemonize upon start-up. The srcpd does not switch into background mode. This option can be used with the Ubuntu upstart system.</dd> 
<dt><b>-v</b></dt> 
<dd>Print program version, SRCP level and exit</dd> 
<dt><b>-f &lt;filename&gt;</b></dt> 
<dd>Use the specified filename as the configuration file. The default value will be defined at compile time and can be displayed using the <b>-h</b> parameter.  </dd>
</dl> <h2>NOTES</h2> <h3>Getting started</h3>
<p>The <b>srcpd</b> system service (daemon) is compliant to the Filesystem Hierarchy Standard (FHS, http://www.pathname.com/fhs/). For more information and special options about daemon usage please refer to to your system documentation. The following instructions are on a general level of information.</p>
 <h2>NOTES</h2>
<p>Please first start assembling a configuration file (<i>srcpd.conf</i>) fitting exactly your needs to connect to your model railway controller interface. Save this file to the directory for host specific system configuration (<i>/etc</i>). The default configuration file delivered with this software must be replaced by the new one.</p>
<p>As soon as the adapted configuration file is at the right place, the daemon can be started using this command:</p>
 <pre>/etc/init.d/srcpd start</pre> <p>If the <b>srcpd</b> is already running, the daemon first must be stopped to get it aware of the new setup. Stopping the daemon is executed in analogy to the start command:</p>
 <pre>/etc/init.d/srcpd stop</pre> <p>Under certain conditions it is also possible to get the daemon re-read its configuration file without stopping it. With respect to hardware access rules under UNIXlike systems, the group and/or user rights must be properly set in <i>srcpd.conf</i> to let the daemon access the appropriate hardware resources at any time.</p>
<p>Common model railway interfaces will require access rights for serial lines (RS232, USB), which can be achieved using the proper group rights (e.g. <b>dialout</b>). The <b>ddl-s88</b> module uses a special system function (ioperm) which always needs root rights to perform successfully. The ioperm() function is typically only available on x86 and x86-64 hardware. So if you are using other hardware and get an error about missing <i>sys/io.h</i> while compiling srcpd source code, just disable the ddl-s88 module. Refer to ./configure --help for more details about how to disable special srcpd modules.</p>
<p>To let srcpd re-read its configuration file, assumed the setup mentioned before is correct, the following command can be used:</p>
 <pre>/etc/init.d/srcpd reload</pre> <p>The log file <i>/var/log/messages</i> or <i>/var/log/syslog</i> of the syslog daemon can be used to monitor occurring errors on daemon start or during current operation. With root rights the upcoming messages can be continuously watched in a separate terminal:</p>
 <pre>tail -f /var/log/messages</pre> <p>or</p>
 <pre>tail -f /var/log/syslog</pre> <p>The verbosity of these messages can be adjusted using the configuration file <i>srcpd.conf</i>. For more information refer to the adequate man page.</p>
 <h2>SEE ALSO</h2>
<p>srcpd.conf (5)</p>
 <h2>BUGS</h2>
<p>Possibly there are some bugs. Please report them to the project developer mailing list.</p>
 <h2>AUTHORS</h2>
<p>This man page was written by Matthias Trute (mtrute@users.sourceforge.net), Frank Schmischke (schmischi@users.sourceforge.net) and Guido Scholz (gscholz@users.sourceforge.net).</p>
 <h2>LICENSE</h2>
<p>GNU General Public License, Version 2</p>
