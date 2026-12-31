---
title: "innreport(8)"
name: "innreport"
section: "8"
letter: "i"
url: "/docs/linux/man/8-innreport/"
description: "innreport – Summarize INN log files"
---

<p>innreport – Summarize INN log files</p> <h2>SYNOPSIS</h2>
<pre><code>innreport -f config-file [-config] [-help] [-v] [-[no]archive] [-[no]casesensitive] [-[no]graph] [-[no]html] [-[no]html-unknown] [-[no]notdaily] [-[no]unknown] [-cycle num-cycle] [-dir http-dir] [-index index-file] [-maxunrec num-lines] [-path pictures-dir] [-separator char] [-webpath pictures-path] log-file [log-file ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>innreport</b> is a Perl script that summarizes INN log files, with optional HTML output and graphs. It is normally invoked by <a href="/docs/linux/man/8-scanlogs/">scanlogs</a>(8) which includes the output of <b>innreport</b> in daily Usenet reports.</p>
<p>Supported programs are <b>batcher</b>, <b>cnfsstat</b>, <b>controlchan</b>, <b>innd</b>, <b>innfeed</b>, <b>innxbatch</b>, <b>innxmit</b>, <b>nnrpd</b>, <b>nntplink</b> (an external program), <b>overchan</b>, <b>perl-nocem</b> and <b>rnews</b>.</p>
<p><b>innreport</b> also updates the count of newsgroups not locally carried by the news server, and for which articles have been received, in the <i>unwanted.log</i> log file. If that update should not be done, as it should occur only once a day while parsing daily logs, the <b>-notdaily</b> flag should be given to <b>innreport</b>.</p>
<p>If you want <b>innreport</b> to generate graphs in its HTML reports, you need the Perl graphic library <i>GD.pm</i>.</p>
<p>At least one non-empty log file to parse should be given at the end of the command line invoking <b>innreport</b>.</p> <h2>OPTIONS</h2>
<p>Only one option is mandatory:</p>
<dl> 
<dt><b>-f</b> <i>config-file</i></dt> 
<dd>Full path to the configuration file. It is usually <i>innreport.conf</i> in <i>pathetc</i>, but there is no default value. This file lists the options to use for the report. The options given in command line when calling <b>innreport</b> take precedence over the ones in the configuration file.</dd>
</dl>
<p>The other options are optional. Prepending &quot;no&quot; in front of boolean options permits unsetting them. For example, use <b>-nograph</b> to remove the feature <b>-graph</b> enables.</p>
<dl> 
<dt><b>-archive</b> or <b>-a</b></dt> 
<dd>Sets whether HTML pages and graphs should be archived if HTML reports are enabled. When this option is set, which is the default, a date will be added in the file name of each report and each graph. Otherwise, only the latest HTML report is kept.</dd> 
<dt><b>-casesensitive</b></dt> 
<dd>Whether to do case sensitive searches in news log files for predetermined patterns. This option is enabled by default.</dd> 
<dt><b>-config</b></dt> 
<dd>Prints to standard output configuration information for <b>innreport</b>, and exits.</dd> 
<dt><b>-cycle</b> or <b>-c</b> <i>num-cycle</i></dt> 
<dd>Sets how many report files should be kept if HTML reports are enabled and archived. The default is &quot;0&quot;, meaning all archives are kept.</dd> 
<dt><b>-dir</b> or <b>-d</b> <i>http-dir</i></dt> 
<dd>Sets the directory for web pages if HTML reports are enabled. The default is the value of <i>pathhttp</i> as set in <i>inn.conf</i>.</dd> 
<dt><b>-graph</b> or <b>-g</b></dt> 
<dd>If the Perl graphic library <i>GD.pm</i> is installed and HTML reports are enabled, graphs are also generated in PNG if supported by &quot;GD&quot;, which is the case in modern versions (GIF will otherwise be generated). The default is to enable graph generation.</dd> 
<dt><b>-help</b> or <b>-h</b></dt> 
<dd>Prints to standard output a help message with all the options recognized by <b>innreport</b>, and exits.</dd> 
<dt><b>-html</b></dt> 
<dd>Besides the plain text report printed to standard output, <b>innreport</b> generates HTML reports if this option is enabled. This option is disabled by default (that is to say <b>-nohtml</b> is the default).</dd> 
<dt><b>-html-unknown</b></dt> 
<dd>Whether to report unknown entries from news log files in HTML reports, when enabled. This option takes by default the same value as the one for text plain reports (as set with the <i>unknown</i> option).</dd> 
<dt><b>-index</b> or <b>-i</b></dt> 
<dd>Sets the name of the index web page if HTML reports are enabled. The default is &quot;index.html&quot;.</dd> 
<dt><b>-maxunrec</b> <i>num-lines</i></dt> 
<dd>How many unrecognized entries from news log files to report, when the <b>-unknown</b> or <b>-html-unknown</b> options are set. The default is &quot;50&quot;. Using &quot;-1&quot; means there is no limit.</dd> 
<dt><b>-notdaily</b></dt> 
<dd>Whether to defer daily actions for this run of <b>innreport</b>. Some actions should be performed only once a day for a log file (notably <i>unwanted.log</i>). This option is disabled by default, meaning that all actions are always done, as we assume a default setup of running <b>scanlogs</b> daily.</dd> 
<dt><b>-path</b> or <b>-p</b> <i>pictures-dir</i></dt> 
<dd>Sets the directory for pictures if HTML reports are enabled, and graphs are wanted. The default is <i>pathhttp</i>/<i>pics</i>. <p>If both <b>-dir</b> and <b>-webpath</b> are used, and <b>-path</b> isn't, the directory used for pictures defaults to <i>http-dir as set with </i><b><i>-dir</i></b>/<i>pictures-path as set with </i><b><i>-webpath</i></b><i></i>.</p> </dd> 
<dt><b>-separator</b> or <b>-s</b> <i>char</i></dt> 
<dd>Sets the separator between hours, minutes and seconds in file names if HTML reports are enabled and archived. The default is &quot;.&quot; as &quot;:&quot; may not be properly read by all web browsers. Be careful <i>not</i> to use &quot;/&quot; as a separator, and to use only a valid file name character.</dd> 
<dt><b>-unknown</b></dt> 
<dd>Whether to report unknown entries from news log files in plain text reports. This option is enabled by default.</dd> 
<dt><b>-v</b></dt> 
<dd>Prints to standard output the version number of <b>innreport</b>, and exits.</dd> 
<dt><b>-webpath</b> or <b>-w</b> <i>pictures-path</i></dt> 
<dd>Sets the web path for pictures in HTML pages if HTML reports are enabled, and graphs are wanted. The default is &quot;pics&quot;. It can be a relative path or an absolute path. If an absolute path is used, you have to set <b>-path</b> appropriately; otherwise it will not be computed right.</dd>
</dl> <h2>HISTORY</h2>
<p>Written by Fabien Tassin &lt;fta@sofaraway.org&gt; for InterNetNews. Rewritten into POD by Julien Elie.</p> <h2>SEE ALSO</h2>
<p>innreport.conf(5), <a href="/docs/linux/man/8-news-daily/">news.daily</a>(8), <a href="/docs/linux/man/5-newslog/">newslog</a>(5), <a href="/docs/linux/man/8-scanlogs/">scanlogs</a>(8).</p>
