---
title: "rlpr(1)"
name: "rlpr"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rlpr/"
description: "rlpr – remote off-line print"
---

<p>rlpr – remote off-line print</p> <h2>SYNOPSIS</h2>
<pre><code>rlpr [-Hprinthost] [-Pprinter] [-Xproxyhost] [-#copies] [-Cclass] [-Jjob] [-Ttitle] [-Uuser] [-i[indent]] [-wwidth] [-1234cdfghlmnopqrstvNV] [--debug] [--port=port] [--hostname=hostname] [--send-data-first] [--timeout=seconds] [--tmpdir=dir] [--verbose] [--windows] [file ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>rlpr</b> uses TCP/IP to send print jobs to lpd servers anywhere on a network. Unlike <b>lpr</b>, it does not require that the remote printers be explicitly known to the local system (traditionally through <i>/etc/printcap</i>), and thus is considerably more flexible and requires less administration.</p>
<p><b>rlpr</b> can be used anywhere a traditional <b>lpr</b> might be used, and is backwards compatible with traditional BSD <b>lpr</b>. If <b>rlpr</b> is invoked as <b>lpr</b>, it preserves all known lpr semantics.</p>
<p><b>rlpr</b> can be installed and used in two different ways: (the same guidelines apply for <b>rlpq</b>(1) and <b>rlprm</b>(1))</p>
<p>1. Ideally, if the <b>rlpr</b> client can be installed setuid root, then <b>rlpr</b> can interact directly with other <b>lpd</b>'s on the network. See <b>EXAMPLES</b> below.</p>
<p>2. If <b>rlpr</b> cannot be installed setuid root (in cases where one is not the administrator on the machine one needs to print from) then <b>rlpr</b> can be used in conjunction with an <b>rlprd</b> proxy agent. See <b>CONFIGURING A PROXY</b> and <b> EXAMPLES</b> below for details.</p> <h2>MOTIVATION</h2>
<p>Traditional Berkeley <b>lpr</b> has one major drawback: the mortal user cannot <b>lpr</b> to a printer which is not listed explicitly in the <i>/etc/printcap</i> file.</p>
<p>This is especially annoying in scenarios where there is a central UNIX server which many users (using their own desktop computers) connect to in order to do their daily work; If those users wish to print files from the central server to their personal machines (assuming they had a local <b>lpd</b>), they <i>cannot do this</i> without the central server's <i>/etc/printcap</i> being edited to contain the host and printer of each user on the network - this scales horribly.</p> <h2>OPTIONS</h2> <h3>Environment/Setup</h3>
<dl> 
<dt><i>--debug</i></dt> 
<dd>Print gobs of debugging information.</dd> 
<dt><i>-N, --no-bind</i></dt> 
<dd>Don't try to bind to privileged port before connecting to lpd. Please see <b>CONFIGURING A PROXY</b> below for information on use of this option.</dd> 
<dt><i>--port=number</i></dt> 
<dd>Select an alternate port (instead of 7290) to connect to, if using rlprd. Usually not needed.</dd> 
<dt><i>-H, --printhost=host</i></dt> 
<dd>Select the host to print to (used with <i>-P</i>). <p>Instead of using <i>-H</i>, one can specify the hostname directly including it with the printer name with the <i>printer@hostname</i> syntax.</p> </dd> 
<dt><i>-P, --printer=printername, --queue=printername</i></dt> 
<dd>Select the printer to print to (used with <i>-H</i>).</dd> 
<dt><i>-X, --proxyhost=proxyhost</i></dt> 
<dd>Select the proxy host to use, if necessary.</dd> 
<dt><i>--timeout=seconds</i></dt> 
<dd>Set the inactivity timer. If the connection hangs for more than <b>seconds</b> seconds, then <b>rlpr</b> will give up. Use the special value `-1' to wait forever. Default timeout is 3 seconds.</dd> 
<dt><i>--tmpdir=tmpdir</i></dt> 
<dd>Use tmpdir for temporary files (by default, <b>/tmp</b> is used)</dd> 
<dt><i>-V, --version</i></dt> 
<dd>Print version and exit.</dd>
</dl>
<p> <br/> <b>NOTE:</b> instead of specifying the printer, printhost, or proxy variables on the commandline, one can set up defaults through either environment variables or <b>rlprrc</b> configuration files. For information on personal or system-wide <b>rlprrc</b> files, see <b>rlprrc</b>(5).</p> <h3>Behavior</h3>
<dl> 
<dt><i>-#, --copies=copies</i></dt> 
<dd>Print <i>copies</i> copies of each document - use sparingly, <b>printers aren't copiers</b>.</dd> 
<dt><i>-m, --mail</i></dt> 
<dd>Send mail upon completion.</dd> 
<dt><i>-q, --quiet, --silent</i></dt> 
<dd>Quiet mode - stay quiet (except for fatal errors).</dd> 
<dt><i>-r, --remove</i></dt> 
<dd>Remove file after printing.</dd> 
<dt><i>-s</i></dt> 
<dd>Ignored (provided for compatibility).</dd> 
<dt><i>--send-data-first</i></dt> 
<dd>Send the &quot;data&quot; transaction before the &quot;control&quot; transaction. Should never be required when <b>rlpr</b> is used in conjunction with a RFC 1179 conformant <b>lpd</b>. However, buggy implementations exist which require these semantics. Use only when necessary.</dd> 
<dt><i>--verbose</i></dt> 
<dd>Verbose mode - on by default unless <b>rlpr</b> is invoked as <b>lpr</b>.</dd> 
<dt><i>--windows</i></dt> 
<dd>&quot;Windows&quot; mode - for printing multiple files to a windows-based <b>lpd</b>.</dd>
</dl> <h3>Document Content</h3>
<pre><i>-1</i>	 Print data using <b>troff</b>(1) R (times roman) font.
<i>-2</i>	 Print data using <b>troff</b>(1) I (times italic) font.
<i>-3</i>	 Print data using <b>troff</b>(1) B (times bold) font.
<i>-4</i>	 Print data using <b>troff</b>(1) S (special) font.
<i>-c</i>	 Assume data has been produced by <b>cifplot</b>(1).
<i>-d</i>	 Assume data has been produced by <b>tex</b>(1).
<i>-f</i>	 Filter data assuming the start of each line has
	a <i>fortran</i> carriage control character.
<i>-g</i>	 Assume data has been produced by the BSD plot library.
<i>-l</i>	 Treat control characters as regular characters.
<i>-n</i>	 Assume data has been produced by <b>ditroff</b>.
<i>-o</i>	 Assume data is <i>postscript</i>.
<i>-p</i>	 Print data using <b>pr</b>(1).
<i>-t</i>	 Assume data has been produced by <b>troff</b>(1).
<i>-v</i>	 Assume the data contains a raster image.</pre> <h3>Document Format</h3>
<dl> 
<dt><i>-i, --indent=[cols]</i></dt> 
<dd>Indent output by <i>cols</i> columns (8 by default).</dd> 
<dt><i>-h, --no-burst</i></dt> 
<dd>Do not print burst (banner) page.</dd> 
<dt><i>-w, --width=width</i></dt> 
<dd>Use <i>width</i> for page width when using <b><a href="/docs/linux/man/1-pr/">pr</a></b>(1).</dd> 
<dt><i>-C, --class=class</i></dt> 
<dd>Use <i>class</i> for the class name on burst page instead of the local system name.</dd> 
<dt><i>-J, --job=jobname</i></dt> 
<dd>Use <i>jobname</i> for the job name on burst page instead of the first filename in the job.</dd> 
<dt><i>-T, --title=title</i></dt> 
<dd>Use <i>title</i> for the title when using <b><a href="/docs/linux/man/1-pr/">pr</a></b>(1) instead of the current filename.</dd> 
<dt><i>-U, --user=username</i></dt> 
<dd>Use <i>username</i> for the user name on burst page instead of the actual username.</dd> 
<dt><i>--hostname=hostname</i></dt> 
<dd>Use <i>hostname</i> for the hostname on the burst page instead of the local system name.</dd>
</dl> <h3>OS-Specific Extensions</h3>
<p>See <b>OS-SPECIFIC EXTENSIONS</b> below for details on these options.</p>
<dl> 
<dt><i>--ext=os --extension=os</i></dt> 
<dd>Interpret the arguments passed to <i>--extargs</i> as if on operating system <i>os</i>. Currently, <i>os</i> must be either <i>hpux</i> or <i>none</i>.</dd> 
<dt><i>--extargs=&quot;args&quot;</i></dt> 
<dd>Change behavior according to OS-specific arguments listed in <i>args</i>.</dd>
</dl> <h2>CONFIGURING A PROXY</h2>
<p>In situations where the <b>rlpr</b> client cannot be installed setuid root, <b>rlpr</b> often cannot directly talk to an <b>lpd</b> because most <b>lpd</b>'s require that requests come from privileged ports. Unfortunately, <b>rlpr</b> cannot &quot;come from a privileged port&quot; without having superuser status. <br/> <b>The privileged port requirement is part of RFC 1179.</b></p>
<p>That said, some <b>lpd</b>'s, most notably some of the ones which have shipped with <b>Windows NT</b>, <b>Solaris</b>, and <b>NCRunix</b>, do not require requests to come from a privileged port. Before going through the work of configuring a proxy, you should make sure one is required for your situation. You can check by trying to run <b>rlpr</b>: if it is successful in spooling the job, you do not need to install <b>rlpr</b> setuid root. You should then pass the <i>-N</i> (or the more verbose <i>--no-bind</i>) to <b>rlpr</b> in the future to suppress <b>rlpr</b>'s warning messages.</p>
<p><b>If your situation does not require a privileged port, do not use</b> <b>one.</b> You can explicitly request a regular port, even when <b>rlpr</b> has been installed setuid root, by using the <i>--no-bind</i> option. This is a good idea because there are only 11 privileged ports that the RFC allows. This ends up having the practical implication of limiting your print requests to about 11 per every 3 minutes, which is often unacceptable.</p>
<p>The rest of this section assumes that <b>rlpr</b> cannot be installed setuid root in your situation, and that a remote <b>lpd</b> requires <b>rlpr</b> connect to it from a privileged port. It requires that you or someone you know has root access to another machine the network, so that you can use a <b>proxy</b>, known as <b>rlprd</b>, to get around the problem.</p>
<p><b>rlprd</b> works by taking <b>lpd</b> requests on a non-privileged port, mapping them to a privileged port, and sending them out to the real <b>lpd</b>. The proxy and the lpd <b>need not be on the same</b> <b>machine</b>.</p>
<p>In the scenario provided in the motivation, if each user had root access on his own machine, it would be optimal for the user to start <b>rlprd</b> up on his own machine, in which case the proxy and the printhost are the same machine. The user would additionally have to make sure his own machine was listed in his local <i>/etc/hosts.lpd</i> so that his <b>lpd</b> would accept connections from his <b>rlprd</b>.</p>
<p>However, if the machine the user wants to print to is not running unix (but is running an <b>lpd</b>) (i.e. Windows, WinNT, etc) -- Then that user can configure his <b>lpd</b> to accept connections from an <b>rlprd</b> running somewhere on the network, and use that <b>rlprd</b> as a proxy for <b>rlpr</b>.</p>
<p>For more on this mess, see <b>rlprd</b>(8).</p> <h2>EXAMPLES</h2>
<dl> 
<dt>WITHOUT A PROXY (rlpr is setuid root)</dt> 

</dl>
<p>sun% <b>rlpr --printer=hp4l@foo.bar.org foo.c</b></p>
<p>prints <b>foo.c</b> to the printer <b>hp4l</b> on the host <b>foo.bar.org</b> (assuming foo.bar.org has been configured to accept print requests from host <b>sun</b> in its <i>/etc/hosts.lpd</i>).</p>
<p>sun% <b>who | rlpr --printer=hp4l@foo.bar.org</b></p>
<p>prints the output of <b><a href="/docs/linux/man/1-who/">who</a></b>(1) to the printer <b>hp4l</b> on the host <b>foo.bar.org</b>.</p>
<dl> 
<dt>WITH A PROXY (rlpr is a normal program)</dt> 

</dl>
<p>sun% <b>rlpr -Xfoo.bar.org --printer=hp4l@foo.bar.org foo.c</b></p>
<p>prints <b>foo.c</b> to the printer <b>hp4l</b> on the host <b>foo.bar.org</b> using <b>foo.bar.org</b> as a proxyhost. Under this configuration, foo.bar.org needs to be configured to accept print requests from the proxy (itself) and <b>not from sun</b>. In situations where the proxy and the printhost are not the same machine, this can lead to some security holes due to the original lameness of berkeley <b>lpd</b>'s host-based security.</p>
<p><b>NOTE:</b> if a proxyhost isn't specified anywhere, <b>rlpr</b> assumes one isn't necessary.</p> <h2>OS-SPECIFIC EXTENSIONS</h2>
<p>Some vendors have added features to their BSD-based <b>lpr</b> products, which are upwardly compatible with <b>lpr</b> but incompatible with one another. To support these extensions, <b>rlpr</b> allows the user to indicate what operating system to emulate and provide a string of OS-specific options, either through commandline arguments or environment variables.</p>
<p>Note that for correct operation, these extensions should be only used when interoperating with an <b>lpd</b> provided by the vendor for the indicated operating system.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables are used by <b>rlpr</b>:</p>
<dl> 
<dt><b>RLPR_EXTENSION</b></dt> 
<dd>Specifies the operating system to interpret OS-specific arguments relative to.</dd> 
<dt><b>RLPR_EXTARGS</b></dt> 
<dd>Specifies the OS-specific arguments.</dd> 
<dt><b>RLPR_PRINTHOST</b></dt> 
<dd>Specifies the default host to print to.</dd> 
<dt><b>PRINTER</b> or <b>LPDEST</b></dt> 
<dd>Specifies a default printer (printqueue) to use. <br/> First <b>PRINTER</b> is consulted, then <b>LPDEST</b>. <p>Note that one can also specify the host to print to by setting printer to be <i>printer@hostname</i>. This may be more convenient than setting <b>RLPR_PRINTHOST</b>, but will confuse the traditional BSD print commands.</p> </dd> 
<dt><b>RLPR_PROXYHOST</b></dt> 
<dd>Specifies a proxy host to use, if necessary.</dd> 
<dt><b>RLPR_CONFDIR</b></dt> 
<dd>If <b>RLPR_CONFDIR</b> is set, it is the directory containing the system-wide <b>rlprrc</b> file. By default, <b>/etc</b> is used.</dd> 
<dt><b>TMPDIR</b></dt> 
<dd>If <b>TMPDIR</b> is set, it is used for temporary files. By default, <b>/tmp</b> is used.</dd>
</dl> <h2>FILES</h2>
<pre>~/.rlprrc	Personal printer/host database
$TMPDIR/cf*	Temporary control files on local machine
$TMPDIR/df*	Temporary data file for jobs from stdin
/var/spool/*/cf*	Temporary control files on printhost
/var/spool/*/df*	Temporary data files on printhost
/etc/hosts.lpd	Host-based security on printhost
/etc/passwd	Personal identification
/etc/rlprrc	System-wide printer/host database (by default)</pre> <h2>SEE ALSO</h2>
<p><b>rlpq</b>(1), <b>rlprm</b>(1), <b>rlprd</b>(8), <b>rlprrc</b>(5), <b><a href="/docs/linux/man/1-lpr/">lpr</a></b>(1)</p> <h2>AUTHOR</h2>
<p>meem &lt;meem@gnu.org&gt;</p> <h2>BUGS / LIMITATIONS</h2>
<p>Some evil applications have <b>lpr</b> hardcoded into them.</p>
