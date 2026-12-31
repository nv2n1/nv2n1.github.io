---
title: "scanspool(8)"
name: "scanspool"
section: "8"
letter: "s"
url: "/docs/linux/man/8-scanspool/"
description: "scanspool – Perform a sanity scan over all articles in news spool"
---

<p>scanspool – Perform a sanity scan over all articles in news spool</p> <h2>SYNOPSIS</h2>
<pre><code>scanspool [-cnrv] [-a active-file] [-s spool-dir]</code></pre><h2>DESCRIPTION</h2>
<p><b>scanspool</b> is a Perl script for use with a <i>tradspool</i> article spool. It will scan the <i>active</i> file as well as all articles in the spool and report on the errors it encounters. As this may take a while, using the <b>-v</b> switch is recommended to see how far the program has progressed.</p>
<p><b>scanspool</b> will skip any file named other than just all-digits when treating the contents of the news spool.</p>
<p>First, <b>scanspool</b> scans the <i>active</i> file, noting problems such as:</p>
<ul> <li>malformed lines;</li> <li>duplicate entries;</li> <li>newsgroups aliased to a non-existent newsgroup;</li> <li>newsgroups aliased to a newsgroup that is also aliased.</li>
</ul>
<p>Then it will examine all articles under your news spool directory, complaining about articles that:</p>
<ul> <li>have a basename that starts with a leading 0;</li> <li>have a basename that is out of range according to the low and high water marks of the <i>active</i> file;</li> <li>do not contain a Newsgroups header field;</li> <li>are in a directory for which there is no newsgroup in the <i>active</i> file;</li> <li>are in a newsgroup to which they do not belong.</li>
</ul>
<p><b>scanspool</b> will also complain about directories with an all-digit component, in case the parent directory is a newsgroup with a high water mark below that all-digit component, as the name of such directories will conflict with a future article file with the same name.</p>
<p><b>scanspool</b> understands aliased newsgroups. Thus, if an article is posted to foo.old.name that is aliased to foo.bar, it will be expected to be found under foo.bar and not foo.old.name.</p>
<p><b>scanspool</b> assumes that the path of a valid newsgroup's directory from the root of the spool tree will not contain any &quot;.&quot; character. Thus, directories such as <i>out.going</i>, <i>tmp.dir</i>, <i>in.coming</i> and <i>news.archive</i> will not be searched. This program also assumes that article basenames contain only decimal digits. Last, files under the top level directory <i>lost+found</i> are not scanned.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b> <i>active-file</i></dt> 
<dd>The <i>active</i> file to use; <i>pathdb</i>/active is the default.</dd> 
<dt><b>-c</b></dt> 
<dd>Only check article filenames. <b>scanspool</b> will therefore not actually scan the Newsgroups header field of the articles.</dd> 
<dt><b>-n</b></dt> 
<dd>Don't throttle <b>innd</b> while scanning.</dd> 
<dt><b>-r</b></dt> 
<dd>Remove articles reported to have a problem. To see the list of articles in question, run <b>scanspool</b> without this flag first. <p>Be warned that using this flag may result in inaccessible articles if articles are removed whereas they are perfectly valid articles. Have a look at them to ensure they can be safely removed, and then use this flag.</p> </dd> 
<dt><b>-s</b> <i>spool-dir</i></dt> 
<dd>The root of the spool tree; <i>patharticles</i> is the default.</dd> 
<dt><b>-v</b></dt> 
<dd>Setting this flag enables a verbose mode. <b>scanspool</b> will then print which newsgroup is currently worked upon. It will list all the articles found in non-<i>active</i> directories (that is to say articles sorted into groups no longer present in the <i>active</i> file), rather than just printing the group once.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>The output of <b>scanspool</b> will start with one of the following forms:</p>
<dl> 
<dt>&quot;FATAL:&quot; (to stderr)</dt> 
<dd>Fatal or internal error.</dd> 
<dt>&quot;WARNING:&quot; (to stderr)</dt> 
<dd><i>active</i> or article format problem, newsgroup alias problem, <a href="/docs/linux/man/1-find/">find</a>(1) error, article open error.</dd> 
<dt>&quot;path/123:&quot; (to stdout)</dt> 
<dd>Issues such as:</dd>
</dl> <ul> <li>basename starts with 0;</li> <li>article number out of range;</li> <li>article in the wrong directory;</li> <li>article in a directory not related to an <i>active</i> non-aliased newsgroup.</li>
</ul> 
<dl> 
<dt>&quot;\t ...&quot; (to stdout)</dt> 
<dd>Verbose messages start with a tab.</dd>
</dl> <h2>HISTORY</h2>
<p><b>scanspool</b> was written by Landon Curt Noll (chongo was here /\../\).</p>
<p>This manual page was written by Florian Schlichting, largely based on comments in the script.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-active/">active</a>(5).</p>
