---
title: "gnunet-auto-share(1)"
name: "gnunet-auto-share"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnunet-auto-share/"
description: "gnunet-auto-share – a command line tool to automatically share an entire directory with other users"
---

<p><code>gnunet-auto-share</code> – a command line tool to automatically share an entire directory with other users</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gnunet-auto-share</code></td> <td>[<code>-a</code> <var>LEVEL</var> | <code>--anonymity=</code><var>LEVEL</var>] [<code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var>] [<code>-D</code> | <code>--disable-extractor</code>] [<code>-d</code> | <code>--disable-creation-time</code>] [<code>-h</code> | <code>--help</code>] [<code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var>] [<code>-l</code> <var>FILENAME</var> | <code>--logfile=</code><var>FILENAME</var>] [<code>-p</code> <var>PRIORITY</var> | <code>--prio=</code><var>PRIORITY</var>] [<code>-r</code> <var>LEVEL</var> | <code>--replication=</code><var>LEVEL</var>] [<code>-V</code> | <code>--verbose</code>] [<code>-v</code> | <code>--version</code>] ⟨<var>DIRNAME</var>⟩</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>In order to share files with other GNUnet users, the files must first be made available to GNUnet. This tool can be used to automatically share all files from a certain directory. The program will periodically scan the directory for changes and publish files that are new or that changed on GNUnet. Which files have already been shared is remembered in a .auto-share file in the shared directory. You can run the tool by hand or automatically by adding the respective options to your configuration. gnunet-auto-share has many options in common with gnunet-publish, but can only be used to index files.</p>
<p>You can use automatic meta-data extraction (based on libextractor). The options are as follows:</p>
<dl> 
<dt><code>-a</code> <var>LEVEL</var> | <code>--anonymity=</code><var>LEVEL</var></dt> 
<dd>This option can be used to specify additional anonymity constraints. The default is 1. If set to 0, GNUnet will publish the file non-anonymously and in fact sign the advertisement for the file using your peer's private key. This will allow other users to download the file as fast as possible, including using non-anonymous methods (discovery via DHT and CADET transfer). If you set it to 1 (default), you use the standard anonymous routing algorithm (which does not explicitly leak your identity). However, a powerful adversary may still be able to perform traffic analysis (statistics) to over time discovery your identity. You can gain better privacy by specifying a higher level of anonymity (using values above 1). This tells FS that it must hide your own requests in equivalent-looking cover traffic. This should confound an adversaries traffic analysis, increasing the time and effort it would take to discover your identity. However, it also can significantly reduce performance, as your requests will be delayed until sufficient cover traffic is available. The specific numeric value (for anonymity levels above 1) is simple: Given an anonymity level L (above 1), each request FS makes on your behalf must be hidden in L-1 equivalent requests of cover traffic (traffic your peer routes for others) in the same time-period. The time-period is twice the average delay by which GNUnet artificially delays traffic. Note that regardless of the anonymity level you choose, peers that cache content in the network always use anonymity level 1.</dd> 
<dt><code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var></dt> 
<dd>Use alternate config file (if this option is not specified, the default is ~/.config/gnunet.conf).</dd> 
<dt><code>-D</code> | <code>--disable-extractor</code></dt> 
<dd>Disable use of GNU libextractor for finding additional keywords and metadata.</dd> 
<dt><code>-d</code> | <code>--disable-creation-time</code></dt> 
<dd>Disable adding the creation time to the metadata of the uploaded file.</dd> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>Print a brief help page with all the options.</dd> 
<dt><code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var></dt> 
<dd>Change the loglevel. Possible values for LOGLEVEL are ERROR, WARNING, INFO and DEBUG.</dd> 
<dt><code>-l</code> <var>FILENAME</var> | <code>--logfile=</code><var>FILENAME</var></dt> 
<dd>Configure logging to write logs to FILENAME.</dd> 
<dt><code>-p</code> <var>PRIORITY</var> | <code>--prio=</code><var>PRIORITY</var></dt> 
<dd>Executive summary: You probably don't need it. Set the priority of the published content (default: 365). If the local database is full, GNUnet will discard the content with the lowest ranking. Note that ranks change over time depending on popularity. The default should be high enough to preserve the locally published content in favor of content that migrates from other peers.</dd> 
<dt><code>-r</code> <var>LEVEL</var> | <code>--replication=</code><var>LEVEL</var></dt> 
<dd>Set the desired replication level. If CONTENT_PUSHING is set to YES, GNUnet will push each block (for the file) LEVEL times to other peers before doing normal &quot;random&quot; replication of all content. This option can be used to push some content out into the network harder. Note that pushing content LEVEL times into the network does not guarantee that there will actually be LEVEL replicas.</dd> 
<dt><code>-V</code> | <code>--verbose</code></dt> 
<dd>Be verbose. Using this option causes gnunet-publish to print progress information and at the end the file identification that can be used to download the file from GNUnet.</dd> 
<dt><code>-v</code> | <code>--version</code></dt> 
<dd>Print the version number.</dd>
</dl> <h2>EXAMPLES</h2> <h3>Basic example</h3>
<p>$ gnunet-auto-share $HOME/gnunet-share/ &amp;</p>
<p>Share a directory $HOME/gnunet-share/</p> <h3>Basic configuration</h3>
<p>$ Share a directory $HOME/gnunet-share/</p>
 <pre>[gnunet-auto-share]
OPTIONS = $HOME/gnunet-share
IMMEDIATE_START = YES # start this service when the peer starts</pre> <h2>FILES</h2>
<p>~/.config/gnunet.conf GNUnet configuration file</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-extract/">extract</a>(1), gnunet-download(1), gnunet-fs-gtk(1), gnunet-publish(1), gnunet-search(1), gnunet.conf(5)</p>
<p>The full documentation for gnunet is maintained as a Texinfo manual. If the <a href="/docs/linux/man/1-info/">info</a>(1) and gnunet programs are properly installed at your site, the command</p>

<p><code>info gnunet</code></p>
<p>should give you access to the complete handbook,</p>

<p><code>info gnunet-c-tutorial</code></p>
<p>will give you access to a tutorial for developers.</p>
<p>Depending on your installation, this information is also available in gnunet(7) and gnunet-c-tutorial(7).</p> <h2>BUGS</h2>
<p>Report bugs by using <a href="https://bugs.gnunet.org">https://bugs.gnunet.org</a> or by sending electronic mail to &lt;<a href="mailto:gnunet-developers@gnu.org">gnunet-developers@gnu.org</a>&gt;.</p>
