---
title: "gawkbug(1)"
name: "gawkbug"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gawkbug/"
description: "gawkbug – report a bug in gawk"
---

<p>gawkbug – report a bug in gawk</p> <h2>SYNOPSIS</h2>
<pre><code>gawkbug [--version] [--help]
    [email-address]</code></pre><h2>DESCRIPTION</h2>
<p><b>gawkbug</b> is a shell script to help the user compose and mail bug reports concerning <b>gawk</b> in a standard format. <b>gawkbug</b> invokes the editor specified by the environment variable <small><b>EDITOR</b></small> on a temporary copy of the bug report format outline. The user must fill in the appropriate fields and exit the editor. <b>gawkbug</b> then mails the completed report to <i>bug-gawk@gnu.org</i>, or <i>email-address</i>. If the report cannot be mailed, it is saved in the file <i>dead.gawkbug</i> in the invoking user's home directory.</p>
<p>The bug report format outline consists of several sections. The first section provides information about the machine, operating system, the <b>gawk</b> version, and the compilation environment. The second section should be filled in with a description of the bug. The third section should be a description of how to reproduce the bug. The optional fourth section is for a proposed fix. Fixes are encouraged.</p> <h2>ENVIRONMENT</h2>
<p><b>gawkbug</b> will utilize the following environment variables if they exist:</p>
<dl> 
<dt><b>EDITOR</b></dt> 
<dd>Specifies the preferred editor. If <small><b>EDITOR</b></small> is not set, <b>gawkbug</b> attempts to locate a number of alternative editors, including <b>vim</b>, and if it must, <b>emacs</b>. If <b>gawkbug</b> cannot locate any of the alternative editors, it attempts to execute <b>vi</b>.</dd> 
<dt><b>HOME</b></dt> 
<dd>Directory in which the failed bug report is saved if the mail fails.</dd> 
<dt><b>TMPDIR</b></dt> 
<dd>Directory in which to create temporary files and directories.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/1-gawk/">gawk</a></i>(1)</dt> 
<dd></dd>
</dl> <h2>AUTHORS</h2>
<p>Brian Fox, Free Software Foundation <br/> bfox@gnu.org</p>
<p>Chet Ramey, Case Western Reserve University <br/> chet@po.cwru.edu</p>
<p>Arnold Robbins <br/> bug-gawk@gnu.org</p>
