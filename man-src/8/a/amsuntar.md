---
title: "amsuntar(8)"
name: "amsuntar"
section: "8"
letter: "a"
url: "/docs/linux/man/8-amsuntar/"
description: "amsuntar – Amanda Application to interface with native tar utility available on solaris platforms"
---

<p>amsuntar – Amanda Application to interface with native tar utility available on solaris platforms</p> <h2>DESCRIPTION</h2>
<p>Amsuntar is an Amanda Application API script. It should not be run by users directly. It uses Solaris bundled tar utility to backup and restore data. Currenty ACLs from ZFS file system can only be backed up using the solaris supplied tar utility.</p>
<p>The <b>diskdevice</b> in the disklist (DLE) must be the directory to backup.</p>
<p>Solaris 10 supports Role Based Access Control(RBAC) which is enabled by default. To run backup operations using sun tar utility by under privileged user like backup, backup user need to have proper roles and profiles, specially &quot;Media Backup&quot; profile/role. This can be done using 'usermod -P &quot;Media Backup&quot; backup' command.</p> <h2>PROPERTIES</h2>
<p>This section lists the properties that control amsuntar's functionality. See <b><a href="/docs/linux/man/7-amanda-applications/">amanda-applications</a></b>(7) for information on application properties and how they are configured.</p>
<p>BLOCK-SIZE</p> <p>Optional tar read or write block size. The default is 256.</p> <p>DIRECTORY</p> <p>If set, suntar will backup from that directory instead of the <i>diskdevice</i> set by the DLE. On restore, the data is restore in that directory instead of the current working directory.</p> <p>EXTENDED-ATTRIBUTES</p> <p>Include extended attributes in archive. The default is YES.</p> <p>EXTENDED-HEADERS</p> <p>Write tar file with extended headers. With this optiion the modification time is maintained with a granularity of microseconds,Long file names and file sizes greater than 8GB can be archived. The default is YES.</p> <p>SUNTAR-PATH</p> <p>The path to the suntar binary. The default is set when Amanda is built.</p> <p>LANG</p> <p>Default LANG is &quot;C&quot;. suntar require an UTF-8 LANG if you have UTF-8 filename and it is configured for extended headers. A good value can be &quot;en_US.UTF-8&quot; if that locale is installed on your machine.</p> <p>NORMAL</p>
<p>List all regex (Perl Regular Expression syntax) that are normal output from sun tar. These output are in the &quot;FAILED DUMP DETAILS&quot; section of the email report if the dump result is STRANGE or FAILED. Default values:</p>
<pre>is not a file. Not dumped\$
same as archive file\$</pre>
<p>To treat one of these default patterns differently, specify it explicitly in a different property.</p> <p>IGNORE</p>
<p>List all regex (Perl Regular Expression syntax) that amanda ignore. These output are never in the email report.</p>
<p>STRANGE</p>
<p>List all regex (Perl Regular Expression syntax) that are strange output from sun tar. The result of the dump is STRANGE if sun tar produce a strange output. These output are in the &quot;FAILED DUMP DETAILS&quot; section of the email report. Default values:</p>
<pre>: invalid character in UTF-8 conversion of 
: UTF-8 conversion failed.\$</pre>
<p>To treat one of these default patterns differently, specify it explicitly in a different property.</p> <p>ERROR</p>
<p>List all regex (perl Regular Expression syntax) that are error output from sun tar. All sun tar output that doesn't match a normal, ignore or strange regex are error by default. The result of the dump is FAILED if sun tar produce an error output. These output are in the &quot;FAILED DUMP DETAILS&quot; section of the email report. Default values:</p>
<pre>: Permission denied\$</pre>
<p>To treat one of these default patterns differently, specify it explicitly in a different property.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/5-amanda-conf/">amanda.conf</a></b>(5), <b><a href="/docs/linux/man/7-amanda-applications/">amanda-applications</a></b>(7)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHORS</h2>
<p><b>Satya Ganga</b> &lt;gast@zmanda.com&gt;</p>
<p>Zmanda, Inc. (http://www.zmanda.com)</p>
<p><b>Jean-Louis Martineau</b> &lt;martineau@zmanda.com&gt;</p>
<p>Zmanda, Inc. (http://www.zmanda.com)</p>
<p><b>Dustin J. Mitchell</b> &lt;dustin@zmanda.com&gt;</p>
<p>Zmanda, Inc. (http://www.zmanda.com)</p>
