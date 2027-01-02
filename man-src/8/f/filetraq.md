---
title: "filetraq(8)"
name: "filetraq"
section: "8"
letter: "f"
url: "/docs/linux/man/8-filetraq/"
description: "filetraq – keep track of changes in config files."
---

<p>filetraq – keep track of changes in config files.</p> <h2>SYNOPSIS</h2>
<pre><code>filetraq --help
filetraq [filelist] [backupdir]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>filetraq</b> command. This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page.</p>
<p><b>FileTraq</b> is a shell script that reads a list of files to watch, runs diff against each file and its backup, and reports any discrepancies, along with keeping a dated backup of the original.</p>
<p>It's designed to be run as a cron job.</p> <h2>OPTIONS</h2>
<p>This command has two possible invocations, one with one option:</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>Show summary of options and the default values of the config file and the backup directory.</dd>
</dl>
<p>and other with no options, a config file or a config file and the backupdir.</p>
<p>The script reads the <i>/etc/default/filetraq</i> configuration file, that lets the administrator change the default values of the config file ( <b>file</b> ), the backup directory ( <b>backupdir</b> ), the diff options used to print the filetraq output ( <b>diffopts</b> , e.g. <i>-p -C 1</i> or <i>-u</i> ) and the diff order ( <b>difforder</b> , either <i>newold</i> (FileTraq default before version 0.3) or <i>oldnew</i> (traditional Unix default)).</p> <h2>SECURITY</h2>
<p>FileTraq is not well tested or hardened. It runs as root, but all of its config files should only be accessible by root. No security holes are known at this time, but please be careful.</p> <h2>BUGS</h2>
<p>Right now, it doesn't take care of its backups very well. The dated backups will accumulate in the backups directory, bounded only by diskspace.</p>
<p>It only handles text files, it isn't a Tripwire replacement for use with system binaries.</p> <h2>FILES</h2>
<p><i>/etc/filetraq.conf</i> <br/> <i>/etc/default/filetraq</i> <br/> <i>/var/lib/filetraq</i></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-diff/">diff</a>(1), <a href="/docs/linux/man/8-cron/">cron</a>(8).</p> <h2>AUTHOR</h2>
<p>Jeremy Weatherford &lt;xidus@xidus.net&gt; <br/> Homepage: http://filetraq.xidus.net/</p>
<p>This manual page was written by Sergio Talens-Oliag &lt;sto@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
