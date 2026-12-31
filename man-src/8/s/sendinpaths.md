---
title: "sendinpaths(8)"
name: "sendinpaths"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sendinpaths/"
description: "sendinpaths – Send Usenet Path header field statistics via e-mail"
---

<p>sendinpaths – Send Usenet Path header field statistics via e-mail</p> <h2>SYNOPSIS</h2>
<pre><code>sendinpaths [-cdhn] [-k keep-days] [-r report-days] [address [address ...]]</code></pre><h2>DESCRIPTION</h2>
<p><b>sendinpaths</b> checks <i>pathlog</i>/path for <b>ninpaths</b> dump files, finds dump files generated in the past <i>report-days</i> days, makes sure they are valid by running <b>ninpaths</b> on each one and making sure the exit status is zero, and passes them to <b>ninpaths</b> to generate a cumulative report. By default, that report is mailed to the e-mail addresses configured at the beginning of this script (by default, only one address is configured: &lt;top1000@anthologeek.net&gt;) in order to supply the TOP1000 project with useful statistics. See &lt;http://top1000.anthologeek.net/&gt; for more information.</p>
<p>When finished, <b>sendinpaths</b> deletes all dump files in <i>pathlog</i>/path that are older than <i>keep-days</i> days.</p>
<p>For more information on how to set up <b>ninpaths</b>, see <a href="/docs/linux/man/8-ninpaths/">ninpaths</a>(8).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>When this flag is used, the report is also e-mailed, besides the default submission addresses or those given as command-line arguments, to the newsmaster's address set at configure time.</dd> 
<dt><b>-d</b></dt> 
<dd>Enables debug messages.</dd> 
<dt><b>-h</b></dt> 
<dd>Gives usage information.</dd> 
<dt><b>-k</b> <i>keep-days</i></dt> 
<dd>After having processed dump files, <b>sendinpaths</b> removes those that are older than <i>keep-days</i> days. The default is &quot;0&quot;, that is to say to remove all dump files. <p>Setting <i>keep-days</i> to another value can be useful for debugging purpose because it permits keeping a few dump files.</p> </dd> 
<dt><b>-n</b></dt> 
<dd>Don't e-mail the report; instead, just print it to standard output. Don't delete old dump files.</dd> 
<dt><b>-r</b> <i>report-days</i></dt> 
<dd>Process dump files generated during the last <i>report-days</i> days. The default is &quot;32&quot;, that is to say to process all the dump files that have been generated during the last 32 days (if, of course, they have not been deleted yet by a previous run of <b>sendinpaths</b> according to the value set by the <b>-k</b> flag).</dd> 
<dt><i>address</i> ...</dt> 
<dd>E-mail the report to the mentioned address or addresses, instead of the default one. Several addresses can be used, separated by whitespace (sending the e-mail to your own e-mail address can be useful for debugging purpose, to check that everything works fine). For instance, for two addresses:  <pre>    sendinpaths pathsurvey@example.org top1000@anthologeek.net
    </pre> </dd>
</dl> <h2>HISTORY</h2>
<p><b>sendinpaths</b> was originally written by Olaf Titz &lt;olaf@bigred.inka.de&gt; in shell. The version shipped with INN is a rewrite in Perl based on Mohan Kokal's initial work, and improved by Julien Élie.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-ninpaths/">ninpaths</a>(8).</p>
