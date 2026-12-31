---
title: "nntpsend(8)"
name: "nntpsend"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nntpsend/"
description: "nntpsend – Send Usenet articles to remote sites"
---

<p>nntpsend – Send Usenet articles to remote sites</p> <h2>SYNOPSIS</h2>
<pre><code>nntpsend [-acDdlNnpr] [-P portnum] [-s size] [-T timelimit] [-t timeout] [-w delay] [sitename fqdn] ...</code></pre><h2>DESCRIPTION</h2>
<p><b>nntpsend</b> is a front-end that invokes <b>innxmit</b> to send Usenet articles to a remote NNTP site. The sites to be fed may be specified by giving <i>sitename</i> <i>fqdn</i> pairs on the command line. If no such pairs are given, <b>nntpsend</b> defaults to the information given in the <i>nntpsend.ctl</i> config file. The <i>sitename</i> should be the name of the site as specified in the <i>newsfeeds</i> file. The <i>fqdn</i> should be the hostname or IP address of the remote site. An <b>innxmit</b> is launched for sites with queued news. All <b>innxmit</b> processes are spawned in the background and the script waits for them all to finish before returning. Output is sent to the file <i>nntpsend.log</i> in <i>pathlog</i>. In order to keep from overwhelming the local system, <b>nntpsend</b> waits five seconds before spawning each child.</p>
<p><b>nntpsend</b> expects that the batch file for a site is named <i>sitename</i> in <i>pathoutgoing</i>. To prevent batch files corruption, <b>shlock</b> is used to &quot;lock&quot; these files. When <i>sitename</i> <i>fqdn</i> pairs are given on the command line, any flags given on the command completely describe how <b>innxmit</b> and <b>shrinkfile</b> operate. When no such pairs are given on the command line, then the information found in <i>nntpsend.ctl</i> becomes the default flags for that site. Any flags given on the command line override the default flags for the site.</p>
<p>An alternative to <b>nntpsend</b> can be <b>innduct</b>, mentioned in the <a href="/docs/linux/man/8-innfeed/">innfeed</a>(8) man page.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-D</b>, <b>-d</b></dt> 
<dd>The <b>-D</b> flag causes <b>nntpsend</b> to send output to stdout rather than the log file <i>nntpsend.log</i> in <i>pathlog</i>. The <b>-d</b> flag does the same and it passes <b>-d</b> to all <b>innxmit</b> invocations, which in turn causes <b>innxmit</b> to go into debug mode.</dd> 
<dt><b>-n</b></dt> 
<dd>If the <b>-n</b> flag is used, then <b>nntpsend</b> does not use <b>shlock</b> to lock the use of <b>nntpsend</b>. Batch files will still be locked.</dd> 
<dt><b>-s</b> <i>size</i></dt> 
<dd>If the <b>-s</b> flag is used, then <b>shrinkfile</b> will be invoked to perform a head truncation of <i>size</i> bytes on the batch file and the flag will be passed to it.</dd> 
<dt><b>-w</b> <i>delay</i></dt> 
<dd>If the <b>-w</b> flag is used, then <b>nntpsend</b> waits for <i>delay</i> seconds after flushing the site before launching <b>innxmit</b>.</dd> 
<dt><b>-a</b>, <b>-c</b>, <b>-l</b>, <b>-N</b>, <b>-P</b> <i>portnum</i>, <b>-p</b>, <b>-r</b>, <b>-T</b> <i>timelimit</i>, <b>-t</b> <i>timeout</i></dt> 
<dd>The <b>-a</b>, <b>-c</b>, <b>-l</b>, <b>-P</b> <i>portnum</i>, <b>-p</b>, <b>-r</b>, <b>-T</b> <i>timelimit</i> and <b>-t</b> <i>timeout</i> flags are passed on to the child <b>innxmit</b> program. The <b>-N</b> flag is passed as <b>-s</b> flag to the child <b>innxmit</b> program. See <a href="/docs/linux/man/8-innxmit/">innxmit</a>(8) for more details. <p>Note that if the <b>-p</b> flag is used, then no connection is made and no articles are fed to the remote site. It is useful to have <a href="/docs/linux/man/8-cron/">cron</a>(8) invoke <b>nntpsend</b> with this flag in case a site cannot be reached for an extended period of time.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<p>With the following <i>nntpsend.ctl</i> config file:</p>

<pre>    nsavax:erehwon.nsavax.gov::-t60
    group70:group70.org::
    walldrug:walldrug.com:4m-1m:-T1800 -t300
    kremvax:kremvax.cis:2m:
</pre>
<p>the command &quot;nntpsend&quot; will result in the following:</p>

<pre>    Sitename        Truncation      innxmit flags
    nsavax          (none)          -a -t60
    group70         (none)          -a -t180
    walldrug        1m if &gt;4m       -T1800 -t300
    kremvax         2m              -t180
</pre>
<p>The command &quot;nntpsend -d -T1200&quot; will result in the following:</p>

<pre>    Sitename        Truncation      innxmit flags
    nsavax          (none)          -a -d -T1200 -t60
    group70         (none)          -a -d -T1200 -t180
    walldrug        1m if &gt;4m       -d -T1200 -t300
    kremvax         2m              -d -T1200 -t180
</pre>
<p>The command &quot;nntpsend -s 5m -T1200 nsavax erehwon.nsavax.gov group70 group70.org&quot; will result in the following:</p>

<pre>    Sitename        Truncation      innxmit flags
    nsavax          5m              -T1200 -t180
    group70         5m              -T1200 -t180
</pre>
<p>Remember that <b>-a</b> is always given when there is no size limit, and <b>-t</b> defaults to &quot;180&quot;.</p> <h2>HISTORY</h2>
<p>Written by Landon Curt Noll &lt;chongo@toad.com&gt; and Rich $alz &lt;rsalz@uunet.uu.net&gt; for InterNetNews. Converted to POD by Julien Elie.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-inn-conf/">inn.conf</a>(5), <a href="/docs/linux/man/8-innxmit/">innxmit</a>(8), <a href="/docs/linux/man/5-newsfeeds/">newsfeeds</a>(5), <a href="/docs/linux/man/5-nntpsend-ctl/">nntpsend.ctl</a>(5), shlock(8), <a href="/docs/linux/man/1-shrinkfile/">shrinkfile</a>(1).</p>
