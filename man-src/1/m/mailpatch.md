---
title: "mailpatch(1)"
name: "mailpatch"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mailpatch/"
description: "maildist, mailhelp, maillist, mailpatch – mailagent's commands"
---

<p>maildist, mailhelp, maillist, mailpatch – mailagent's commands</p> <h2>SYNOPSIS</h2>
<pre><code>maildist address system [ version ]
mailhelp [ address ]
maillist [ address ]
mailpatch address system version patchlist</code></pre><h2>DESCRIPTION</h2>
<p>These commands are not intended to be run directly by a user. They may appear in any mail whose subject is set to <i>Command</i>. Such a mail will be processed by the <i>mailagent</i>(1), which will extract all lines beginning with <i>@SH</i>, followed by one of the above commands. The mailagent first sets environment variables that will be used by every commands.</p>
<p><i>Maildist</i> is used to mail a whole distribution to the given address. The version number may be omitted if the system has no version specified !! <i>Maildist</i> looks for the <i>Spool/distribs</i> file to find where the distribution is located. If it has been archived, the file name extension is used to guess how the archive will be restored:</p>

<dl> 
<dt><b>.cpio</b></dt> 
<dd>archive is a <i>cpio</i> archive</dd> 
<dt><b>.tar</b></dt> 
<dd>archive is in <i>tar</i> format</dd> 
<dt><b>.cpio.Z</b></dt> 
<dd>compressed <i>cpio</i> archive</dd> 
<dt><b>.tar.Z</b></dt> 
<dd>compressed <i>tar</i> archive</dd>
</dl>
<p>Note that on file systems with short file names, the final <b>.Z</b> extension could be dropped. Therefore, compressed archives must be explicitly stated in the <i>Spool/distribs</i> file.</p>
<p>Once the directory is found (or extracted), <i>maildist</i> looks for a <i>.package</i> file. If one is found, then it is assumed this distribution is under control of the dist 3.0 package, and the <i>makedist</i> command is called to actually mirror the source tree (makedist being part of dist 3.0).</p>
<p>Otherwise, it looks for a <i>MANIFEST</i> file. If it finds one, only the files listed therein will be sent. Otherwise, all the files will be sent, excepted the binary executables and object files, the RCS sub-directories or RCS files, the private <i>U</i> subdirectory and the <i>.package</i> file, any <i>core</i> file or files in a <i>bugs</i> subdirectory.</p>
<p>Then, the following algorithm is used: if no RCS file is found, the file is sent as-is. Otherwise, we look for a defined 'lastpat' symbol. If it is found, the corresponding revision is checked-out and sent. Otherwise, the last-revision on the default branch is exctracted, provided that the corresponding working file is not found.</p>
<p>The <i>maildist</i> command will not work if the system is tagged as an old one (with an <i>o</i> in the patches column of the <i>distribs</i> file). A message will be sent back to the user, explaining that only patches are available.</p>
<p><i>Mailhelp</i> sends help to the address (if omitted, the return path of the mail is used). The help text is found in <i>Spool/agenthelp</i>. It should have been correctly set in the installation procedure, as explained in the <i>mailagent</i>(1) manual page.</p>
<p><i>Maillist</i> sends the list of available distributions, with current patchlevels if necessary. The <i>Spool/distribs</i> and <i>Spool/proglist</i> files are both used to build the list.</p>
<p><i>Mailpatch</i> sends one or more patches for a maintained distribution. The directory or the archive is found by scanning <i>Spool/distribs</i>. The <i>bugs</i> sub-directory must then hold the available patches. The patches may be stored in compressed form (with the ending <i>.Z</i>), as <i>mailpatch</i> knows about them and will uncompress the patch before sending.</p>
<p>Patches for old systems are kept in a separate directory, either in normal or in compressed form. If the version number of the old system is <i>x.y</i>, then the directory must be named <i>bugs-x.y</i> and placed in the root directory of the system, just like <i>bugs</i> is.</p>
<p>Whenever the user asks for an old system, <i>mailpatch</i> inserts a little note giving the latest version number for that system.</p> <h2>NOTE</h2>
<p>For a more accurate description of these commands (user's point of vue), you may want to have a look at the help file or send help to yourself using the <i>mailhelp</i> command.</p> <h2>FORWARDING</h2>
<p>When the author of a package wishes to relinquish all maintenance duty, he is most often stuck by the weight of the past: Configure scripts have his e-mail address hardwired (see unit MailAuthor.U) and Command messages for package registration and/or patch requests will continue to reach him.</p>
<p>The answer to that is to leave a <i>.forward</i> file at the top of the package tree and commands will automatically forge new requests and forward them to the address listed in the .forward file. Now the recipient surely needs a mailagent at the other end to deal with forwarded requests!</p>
<p>Only plain e-mail address(es) are allowed in the .forward. The &quot;|command&quot; processing hook is not supported, since it's not <i>sendmail</i> which interprets that file but the command itself.</p>
<p>Forwarding applies to <i>maildist</i>, <i>mailpatch</i> and <i>package</i> commands only.</p> <h2>FILES</h2>
<dl> 
<dt>~/.mailagent</dt> 
<dd>configuration file for mailagent.</dd> 
<dt>/usr/share/mailagent</dt> 
<dd>directory holding templates and samples.</dd> 
<dt>Spool/agenthelp</dt> 
<dd>help file</dd> 
<dt>Spool/distribs</dt> 
<dd>distribution list</dd> 
<dt>Spool/proglist</dt> 
<dd>comments for available distributions</dd> 
<dt>Spool/plsave</dt> 
<dd>records patchlevel of archived distributions</dd> 
<dt>Log/agentlog</dt> 
<dd>mailagent's log file</dd>
</dl> <h2>BUGS</h2>
<p>The <i>proglist</i> file ought to make a distinction between different versions of a same system.</p> <h2>AUTHOR</h2>
<p>Raphael Manfredi &lt;Raphael_Manfredi@pobox.com&gt;</p> <h2>SEE ALSO</h2>
<p>mailagent(1), package(1).</p>
