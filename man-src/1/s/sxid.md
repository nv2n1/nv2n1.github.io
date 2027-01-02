---
title: "sxid(1)"
name: "sxid"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sxid/"
description: "sxid – check for changes in s[ug]id files and directories"
---

<p><code>sxid</code> – check for changes in s[ug]id files and directories</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sxid</code></td> <td>[<code>-c,</code> <code>--config</code> <var>file</var>] [<code>-n,</code> <code>--nomail</code>] [<code>-k,</code> <code>--spotcheck</code>] [<code>-l,</code> <code>--listall</code>] [<code>-h,</code> <code>--help</code>] [<code>-V,</code> <code>--version</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>sXid</code> checks for changes in suid and sgid files and directories based on its last check. Logs are stored by default in /var/log/sxid.log. The changes are then emailed to the address specified in the configuration file. The default location for the config file is /etc/sxid.conf but this can be overridden with the <code>--config</code> option and specifying an alternate <var>file</var>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-c,</code> <code>--config</code> <var>file</var></dt> 
<dd>Specifies an alternate configuration <var>file</var>.</dd> 
<dt><code>-n,</code> <code>--nomail</code></dt> 
<dd>Sends output to stdout instead of emailing, useful for spot checks.</dd> 
<dt><code>-k,</code> <code>--spotcheck</code></dt> 
<dd>Checks for changes by recursing the current working directory. Log files will not be rotated and no email sent. All output will go to stdout.</dd> 
<dt><code>-l,</code> <code>--listall</code></dt> 
<dd>Useful when doing <code>--spotcheck</code> or <code>--nomail</code> to list all files that are logged, regardless of changes.</dd> 
<dt><code>-h,</code> <code>--help</code></dt> 
<dd>Display a brief help message.</dd> 
<dt><code>-V,</code> <code>--version</code></dt> 
<dd>Print version and exit.</dd>
</dl> <h2>OUTPUT</h2>
<p>The program outputs several different checks concerning the current status of the suid and sgid files and directories on the system on which it was run. This is a basic overview of the format.</p>
<p>In the add remove section, new files are preceded by a “+”, old ones are preceded by a “-”. Note that removed does not mean gone from the filesystem, just that it is no longer sgid or suid.</p>
<p>Most of it is pretty easy to understand. On the sections that show changes in the file's info (uid, gid, modes...) the format is old-&gt;new. So if the old owner was “mail” and it is now “root” then it shows it as mail-&gt;root.</p>
<p>The list of files in the checks is in the following format:</p> <pre>/full/path   *user.group   MODE</pre> <p>MODE is the 4 digit mode, as in 4755.</p>
<p>In the changes section, if the line is preceded by an “i” then that item has changed inodes since the last check (regardless of any s[ug]id change), if there is an “m” then the SHA-256 checksum has changed.</p>
<p>If a user or group entry is preceded by a “*” then it's execution bit is set (ie. *root.wheel is suid, root.*wheel is sgid, *root.*wheel is +s).</p>
<p>On the forbidden directories, if <var>ENFORCE</var> is enabled an “r” will precede forbidden items that were successfully -s'd, and an “!” will show that it was unsuccessfully -s'd (for what ever reason).</p> <h2>AUTHOR</h2>
<p>Ben Collins ⟨bcollins@debian.org⟩</p> <h2>REPORTING BUGS</h2>
<p>Timur Birsh ⟨taem@linukz.org⟩</p> <h2>SEE ALSO</h2>
<p>sxid.conf(5)</p>
