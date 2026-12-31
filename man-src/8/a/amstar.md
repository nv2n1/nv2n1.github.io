---
title: "amstar(8)"
name: "amstar"
section: "8"
letter: "a"
url: "/docs/linux/man/8-amstar/"
description: "amstar – Amanda Application to interface with star"
---

<p>amstar – Amanda Application to interface with star</p> <h2>DESCRIPTION</h2>
<p>Amstar is an Amanda Application API script. It should not be run by users directly. It uses star to backup and restore data.</p>
<p>The <b>diskdevice</b> in the disklist (DLE) must be the directory to backup.</p> <h2>INCLUDE - EXCLUDE</h2>
<p>amstar doesn't support include. Both 'exclude list' and 'exclude file' are supported. There is a maximum of 100 patterns (limit of star).</p>
<p>Moving directories into and out of directories on the exclude list causes incremental backups to not contain the files in the moved directories until the next full backup unless the moved files are modified after the move.</p> <h2>PROPERTIES</h2>
<p>This section lists the properties that control amstar's functionality. See <b><a href="/docs/linux/man/7-amanda-applications/">amanda-applications</a></b>(7) for information on application properties and how they are configured.</p>
<p>ACL</p> <p>If &quot;YES&quot; (the default), amstar will store files acl by passing the <i>-acl</i> argument to star. If &quot;NO&quot;, then the <i>-acl</i> option is not given to star, and it will not try to backup the acl.</p> <p>COMMAND-OPTIONS</p>
<p>If set, theses options are passed asis to star. Each option must be a different value of the property. Some option can break how amanda do backup, use it with care.</p><p>Use:</p>
<pre>  property &quot;COMMAND-OPTIONS&quot; &quot;--foo&quot; &quot;bar&quot;</pre>
<p>Do not use:</p>
<pre>  property &quot;COMMAND-OPTIONS&quot; &quot;--foo bar&quot;</pre> <p>DIRECTORY</p> <p>If set, gnutar will backup from that directory instead of the <i>diskdevice</i> set by the DLE. On restore, the data is restore in that directpory instead of the current working directory.</p> <p>ONE-FILE-SYSTEM</p> <p>The default is &quot;YES&quot;. This property is deprecated and the default value can't be changed. star requires it when it works in dump mode. This corresponds to the <i>-xdev</i> option of star.</p> <p>SPARSE</p> <p>If &quot;YES&quot; (the default), star will store sparse files efficiently. If &quot;NO&quot;, then the <i>-sparse</i> option is not given to star, and it will not try to detect sparse files.</p> <p>STAR-DLE-TARDUMP</p> <p>If &quot;YES&quot;, amstar will use a different tardump file for each DLE. The default is &quot;NO&quot;. This property is needed with older versions of star doing many dumps in parallel, because of a race condition in updating the tardump file.</p> <p>STAR-PATH</p> <p>The path to the star binary. The default is set when Amanda is built by the --with-star configure option.</p> <p>STAR-TARDUMP</p> <p>The directory where star stores the database it uses to generate incremental dumps. The default is /etc/tardumps.</p> <p>NORMAL</p> <p>List all regex (POSIX Extended Regular Expression syntax) that are normal output from star. These output are in the &quot;FAILED DUMP DETAILS&quot; section of the email report if the dump result is STRANGE or FAILED. Default values:</p>
<pre>  &quot;^could not open conf file&quot;
  &quot;^Type of this level &quot;
  &quot;^Date of this level &quot;
  &quot;^Date of last level &quot;
  &quot;^Dump record  level &quot;
  &quot;^Throughput&quot;
  &quot;^.*is sparse$&quot;
  &quot;^star: dumped [0-9][0-9]* (tar )?files&quot;
  &quot;^.*The following problems occurred during .* processing.*$&quot;
  &quot;^.*Processed all possible files, despite earlier errors.*$&quot;
  &quot;^.*not written due to problems during backup.*$&quot;</pre><p>To treat one of these default patterns differently, specify it explicitly in a different property.</p>
<p>IGNORE</p> <p>List all regex (POSIX Extended Regular Expression syntax) that amanda ignore. These output are never in the email report.</p> <p>STRANGE</p> <p>List all regex (POSIX Extended Regular Expression syntax) that are strange output from star. All star output that doesn't match a normal or ignore regex are strange by default. The result of the dump is STRANGE if star produce a strange output. These output are in the &quot;FAILED DUMP DETAILS&quot; section of the email report.</p>
<pre>  &quot;^Perform a level 0 dump first.*$&quot;</pre><p>To treat one of these default patterns differently, specify it explicitly in a different property.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/5-amanda-conf/">amanda.conf</a></b>(5), <b><a href="/docs/linux/man/7-amanda-applications/">amanda-applications</a></b>(7)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHORS</h2>
<p><b>Jean-Louis Martineau</b> &lt;martineau@zmanda.com&gt;</p>
<p>Zmanda, Inc. (http://www.zmanda.com)</p>
<p><b>Dustin J. Mitchell</b> &lt;dustin@zmanda.com&gt;</p>
<p>Zmanda, Inc. (http://www.zmanda.com)</p>
