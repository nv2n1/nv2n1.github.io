---
title: "inndf(8)"
name: "inndf"
section: "8"
letter: "i"
url: "/docs/linux/man/8-inndf/"
description: "inndf – Report free disk, inodes, and overview information"
---

<p>inndf – Report free disk, inodes, and overview information</p> <h2>SYNOPSIS</h2>
<p>inndf [-Fhi] [-f filename] directory [directory ...]</p><p>inndf -n</p><p>inndf -o</p><h2>DESCRIPTION</h2>
<p><b>inndf</b> was originally a replacement for &quot;df | awk&quot; in <a href="/docs/linux/man/5-innwatch-ctl/">innwatch.ctl</a>(5) and <a href="/docs/linux/man/8-innstat/">innstat</a>(8), and now also reports various other usage information about INN's storage that <a href="/docs/linux/man/1-df/">df</a>(1) doesn't understand. <b>inndf</b> doesn't sync, forks less, and is generally less complicated than <a href="/docs/linux/man/1-df/">df</a>(1).</p>
<p>Its default behavior is to report free kilobytes (not disk blocks), or free inodes if <b>-i</b> is used, in the file systems holding the directories given on the command line. (A kilobyte in this case is 1024 bytes.) If only one directory is given, the output will be a simple number; if more than one directory is given, the output will be formatted for human readability.</p>
<p>If <i>enableoverview</i> is set to true in <i>inn.conf</i>, <b>inndf</b> can also be used to get information about the overview database. With the <b>-n</b> option, it reports a count of the total number of overview records stored. With <b>-o</b>, it reports the percentage of space used in the overview database (for those overview methods where this is meaningful data).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b> <i>filename</i></dt> 
<dd><i>filename</i> should contain a list of directories to use in addition to those given by the arguments, one per line. Blank lines and anything after &quot;#&quot; on any line are ignored.</dd> 
<dt><b>-F</b></dt> 
<dd>Like <b>-f</b> except that the filename is <i>pathetc</i>/filesystems and it is not an error if this file doesn't exist. (This option is used primarily by such things as <a href="/docs/linux/man/8-innstat/">innstat</a>(8), so that the news administrator can add additional file systems to check to <i>pathetc</i>/filesystems without having to modify the script.)</dd> 
<dt><b>-h</b></dt> 
<dd>Print a usage message and exit.</dd> 
<dt><b>-i</b></dt> 
<dd>Report the number of free inodes rather than the amount of free disk space.</dd> 
<dt><b>-n</b></dt> 
<dd>Report the total number of records in the overview database. Note that crossposted articles will have one overview record for each newsgroup they're posted to.</dd> 
<dt><b>-o</b></dt> 
<dd>Report the percentage usage of the overview database space. This is only meaningful for overview methods that pre-allocate a certain amount of space rather than grow to accommodate more records. Currently, this flag is only useful for the buffindexed overview method.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Print the free kilobytes in <i>pathspool</i> as a simple number:</p>

<pre>    inndf &lt;pathspool in inn.conf&gt;
</pre>
<p>Report the free inodes in <i>pathnews</i> and <i>pathspool</i> in a format designed for human readability:</p>

<pre>    inndf -i &lt;pathnews&gt; &lt;pathspool&gt;
</pre>
<p>The same, but also add in all file systems in <i>pathetc</i>/filesystems:</p>

<pre>    inndf -i -F &lt;pathnews&gt; &lt;pathspool&gt;
</pre>
<p>Print out the number of overview records and the percentage space used by a buffindexed overview database:</p>

<pre>    inndf -no
</pre> <h2>HISTORY</h2>
<p><b>inndf</b> was written by Ian Dickinson &lt;idickins@fore.com&gt;. This manual page was written by Swa Frantzen &lt;Swa.Frantzen@belgium.eu.net&gt;. Thanks also to the following folks for ports, patches, and comments:</p>

<pre>    Mahesh Ramachandran &lt;rr@eel.ufl.edu&gt;
    Chuck Swiger &lt;chuck@its.com&gt;
    Sang-yong Suh &lt;sysuh@kigam.re.kr&gt;
    Brad Dickey &lt;bdickey@haverford.edu&gt;
    Taso N. Devetzis &lt;devetzis@snet.net&gt;
    Wei-Yeh Lee &lt;weiyeh@columbia.edu&gt;
    Jeff Garzik &lt;jeff.garzik@spinne.com&gt;
</pre>
<p>and to all the other folks I met and worked with during my 10 years as a newsadmin.</p>
<p>Katsuhiro Kondou added the <b>-n</b> and <b>-o</b> options. Russ Allbery added reporting of percentage free disk space. Support for <b>-f</b> and <b>-F</b> was added by Fabien Tassin &lt;fta@sofaraway.org&gt;.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-df/">df</a>(1), <a href="/docs/linux/man/5-innwatch-ctl/">innwatch.ctl</a>(5), <a href="/docs/linux/man/8-innstat/">innstat</a>(8).</p>
