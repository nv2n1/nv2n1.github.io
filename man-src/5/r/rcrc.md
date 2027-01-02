---
title: "rcrc(5)"
name: "rcrc"
section: "5"
letter: "r"
url: "/docs/linux/man/5-rcrc/"
description: "rcrc – configuration for rcm"
---

<p><code>rcrc</code> – configuration for rcm</p> <h2>SYNOPSIS</h2>
<pre><code>X="a b c"</code></pre><h2>DESCRIPTION</h2>
<p>The rcm dotfile manager can be configured using a .rcrc file in your home directory. This location can be changed by setting the RCRC environment variable. The format is POSIX shell. It is sourced in by the lsrc(1), mkrc(1), rcdn(1), and rcup(1) programs.</p>
<p>It supports these variables:</p>
<dl> 
<dt><var>COPY_ALWAYS</var></dt> 
<dd>always copy files that match the listed globs, never symlink them.</dd> 
<dt><var>DOTFILES_DIRS</var></dt> 
<dd>the source directories for dotfiles. The first in the list is the source to which dotfiles created using mkrc(1) are installed. The default value is ~/.dotfiles</dd> 
<dt><var>EXCLUDES</var></dt> 
<dd>a space-separated list of exclude patterns. Exclude patterns are explained in detail in lsrc(1) under the section EXCLUDE PATTERN.</dd> 
<dt><var>HOSTNAME</var></dt> 
<dd>the hostname for this computer. This is normally computed using the <a href="/docs/linux/man/1-hostname/">hostname</a>(1) command, but this command is non-standard and can prove unreliable. The <var>HOSTNAME</var> variable forces a known hostname.</dd> 
<dt><var>TAGS</var></dt> 
<dd>the default tags.</dd> 
<dt><var>SYMLINK_DIRS</var></dt> 
<dd>a space-separated list of patterns. Directories matching a pattern are symlinked instead of descended. Patterns are explained in detail in lsrc(1) under the section EXCLUDE PATTERN.</dd> 
<dt><var>UNDOTTED</var></dt> 
<dd>a space separated list of patterns. Files matching this pattern will be symlinked without a leading dot. If a file is also in <var>SYMLINK_DIRS</var>, then the directory will be symlinked without a leading dot. Patterns are explained in detail in lsrc(1) under the section EXCLUDE PATTERN.</dd>
</dl> <h2>FILES</h2>
<p>~/.rcrc</p> <h2>EXAMPLES</h2>
<p><code>COPY_ALWAYS=&quot;ssh/id_* weechat/* netrc&quot;</code></p>
<p><code>COPY_ALWAYS=&quot;*&quot;</code></p>
<p><code>DOTFILES_DIRS=&quot;/home/mike/.dotfiles /usr/share/dotfiles&quot;</code></p>
<p><code>EXCLUDES=&quot;irbrc *:*emacs* dotfiles:python*&quot;</code></p>
<p><code>HOSTNAME=&quot;eggplant&quot;</code></p>
<p><code>TAGS=&quot;freebsd development email git laptop gmail notmuch&quot;</code></p>
<p><code>SYMLINK_DIRS=&quot;zprezto texmf&quot;</code></p>
<p><code>UNDOTTED=&quot;texmf&quot;</code></p> <h2>SEE ALSO</h2>
<p>lsrc(1), mkrc(1), rcdn(1), rcup(1), rcm(7)</p> <h2>AUTHORS</h2>
<p><code>rcrc</code> is maintained by Mike Burns &lt;<a href="mailto:mburns@thoughtbot.com">mburns@thoughtbot.com</a>&gt; and <a href="http://thoughtbot.com">thoughtbot</a></p> <h2>BUGS</h2>
<p>We only expand tilde inside <var>DOTFILES_DIRS</var> and not inside any patterns. For more notes on the caution you should exercise around patterns, see the BUGS section of lsrc(1).</p>
