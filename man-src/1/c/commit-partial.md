---
title: "commit-partial(1)"
name: "commit-partial"
section: "1"
letter: "c"
url: "/docs/linux/man/1-commit-partial/"
description: "commit-patch – commit patches to Darcs, Git, Mercurial, Bazaar, Monotone, Subversion, or CVS repositories"
---

<p>commit-patch – commit patches to Darcs, Git, Mercurial, Bazaar, Monotone, Subversion, or CVS repositories</p> <h2>SYNOPSIS</h2>
<p>commit-patch [--amend] [-m message] [-F message-file] [-v] [--dry-run] [patch-file]</p><p>commit-partial [--amend] [-v] [--dry-run] [--retry] [file ...]</p><h2>DESCRIPTION</h2>
<p>Normally version control systems don't allow fine grained commits. <b>commit-patch</b> allows the user to control <i>exactly</i> what gets committed (or &quot;recorded&quot;, in <i>Darcs</i> parlance) by letting the user supply a patch to be committed rather than using the files in the current working directory. If <i>patch-file</i> is not supplied on the command line then the patch will be read from standard input.</p>
<p><b>commit-partial</b> is like commit-patch except that it will create a patch from the current changes in the current working directory and launch your editor so that you can edit the patch and the commit message (using the <b>VISUAL</b> environment variable, or if that isn't set the <b>EDITOR</b> environment variable, or, if <i>that</i> isn't set, <b>vi</b>). Any files you specify will be passed to your version control's diff command.</p>
<p><b>commit-patch</b> currently supports the following version control systems: <b><i>Darcs</i></b><b></b>, <b></b><b><i>Git</i></b><b></b>, <b></b><b><i>Mercurial</i></b><b></b>, <b></b><b><i>Bazaar</i></b><b></b>, <b></b><b><i>Monotone</i></b><b></b>, <b></b><b><i>Subversion</i></b><b></b>, and <b></b><b><i>CVS</i></b><b></b>.</p> <h2>OPTIONS</h2>
<p><b>-a</b>, <b>--amend</b> - Amend a previous commit. Currently only <b><i>Darcs</i></b><b></b> and <b></b><b><i>Git</i></b><b></b> support this option. When used with <b></b><b><i>Git</i></b><b></b> it will amend the previous commit. When used with <b></b><b><i>Darcs</i></b><b></b>, <b></b><b><i>Darcs</i></b><b></b> will ask you which patch you want to amend.</p>
<p><b>-m</b>, <b>--message</b>=<i>message</i> - An optional <i>message</i> to use as the commit text. If the message is multiple lines then <i>Darcs</i>, <i>Git</i>, and <i>Mercurial</i> will use the first line as the patch name and the rest as commit details. If the &quot;-m&quot; option is not specified then the result will be the same as whatever the underlying version control system would do if you didn't specify a message name on the command line. That is, <b>commit-patch</b> does not interfere with the patch naming process of the underlying version control system; <i>Darcs</i> will still ask you interactively; <i>CVS</i> and <i>Subversion</i> will still launch your editor.</p>
<p><b>-F</b>, <b>--message-file</b>=<i>filename</i> - You can optionally get the commit message from a file. This is generally only useful for scripting <b>commit-patch</b>.</p>
<p><b>-v</b>, <b>--verbose</b> - Turn on debugging. This will print the commands that <b>commit-patch</b> is running to get the patch committed.</p>
<p><b>-n</b>, <b>--dry-run</b> - Turn on more paranoid debugging. This will print the commands that <b>commit-patch</b> will run to get the patch committed but it won't actually run those commands.</p>
<p><b>-r</b>, <b>--retry</b> - Only available in <i>commit-partial</i>. This will reload the last patch that was attempted to be committed into your editor instead of the current changes in the directory. This is for cases where the patch fails to commit for some reason and you want to try to fix it instead of starting over.</p> <h2>DIAGNOSTICS</h2>
<p><b>commit-patch</b> works by manipulating the working directory using &quot;patch&quot;, &quot;interdiff&quot;, and the underlying version control system's &quot;diff&quot;. If any part of the process fails, <b>commit-patch</b> will attempt to restore the working directory to the state it was before the command was run. Any errors from the underlying version control system or from patch will be printed.</p> <h2>CAVEATS</h2>
<p>The patch specified on the command line must originate from the same place as the current directory. That is, the following will not work:</p>

<pre>  cvs diff -u &gt; ../a.patch
  cd ..
  commit-patch a.patch
</pre>
<p>You <b>must</b> run <b>commit-patch</b> from the same directory that the original patch was based from.</p>
<p><i>Darcs</i>, <i>Git</i> and <i>Mercurial</i> put &quot;a/&quot; and &quot;b/&quot; in front of all the paths in the diff output. Don't worry about this; <b>commit-patch</b> takes it into account.</p> <h2>EXAMPLES</h2>
<p>Typical <i>CVS</i> usage:</p>

<pre>  cvs diff -u &gt; a.patch
  emacs a.patch
  commit-patch a.patch
</pre>
<p><i>Mercurial</i> usage with a message specified:</p>

<pre>  hg diff &gt; a.patch
  emacs a.patch
  commit-patch -m &quot;This is a commit message&quot; a.patch
</pre>
<p><i>Darcs</i> usage with a multi-line message specified:</p>

<pre>  darcs diff -u &gt; a.patch
  emacs a.patch
  commit-patch -m 'This is the patch name
  Here are the patch details' a.patch
</pre> <h2>AUTHORS</h2>
<ul> <li>David Caldwell &lt;david@porkrind.org&gt;</li> <li>Jim Radford &lt;radford@blackbean.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright © 2003-2021 by David Caldwell and Jim Radford.</p>
<p><b>commit-patch</b> is distributed under the GNU General Public License. See the COPYING file in the distribution for more details.</p> <h2>HISTORY</h2>
<p><b>commit-patch</b> was originally called &quot;cvs-commit-patch&quot; and was a bash script written in 2003 by Jim Radford (with David Caldwell in the room drawing the procedure on a white board). David later converted it do &quot;darcs-commit-patch&quot;, then integrated them back together into <b>commit-patch</b>. <i>Mercurial</i> support was then added. At some point David translated from bash into perl because funky bash quoting issues were causing problems with a repository that had a space in one of the directory names.</p>
