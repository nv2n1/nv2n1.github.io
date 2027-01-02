---
title: "rcdn(1)"
name: "rcdn"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rcdn/"
description: "rcdn – remove dotfiles as managed by rcm"
---

<p><code>rcdn</code> – remove dotfiles as managed by rcm</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>rcdn</code></td> <td>[<code>-hKkqVv</code>] [<code>-B</code> <var>hostname</var>] [<code>-d</code> <var>dir</var>] [<code>-I</code> <var>excl_pat</var>] [<code>-S</code> <var>excl_pat</var>] [<code>-s</code> <var>excl_pat</var>] [<code>-t</code> <var>tag</var>] [<code>-U</code> <var>excl_pat</var>] [<code>-u</code> <var>excl_pat</var>] [<code>-x</code> <var>excl_pat</var>] [<var>files ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This program will remove all the rc files that the rcm(7) suite knows about. This can be further controlled with the <code>-t</code> and <code>-d</code> flags.</p>
<p>The files that are removed are symlinks. However, the <var>COPY_ALWAYS</var> setting in rcrc(5) modifies this. If a rc file is not a symlink but an ancestor directory is, that directory is removed. If a rc file is not a symlink but is listed in <var>COPY_ALWAYS</var> the file is removed.</p>
<p>The <code>rcdn</code> program will run hooks before and after removing files, if these hooks exist. Hooks are executable programs inside the dotfiles directory, with the following names: hooks/pre-down and hooks/post-down. These hooks are run each time <code>rcdn</code> is run and therefore must be idempotent.</p>
<p>Hooks will be executed one at a time, sorted alphabetically. For instance, hooks/pre-down/animals will run before hooks/pre-down/aquariums, and hooks/pre-down/4-eyes will run before hooks/post-down/2-u-nothing-compares.</p>
<dl> 
<dt><code>-B</code> <var>HOSTNAME</var></dt> 
<dd>treat host-HOSTNAME as the host-specific directory instead of computing it</dd> 
<dt><code>-d</code> <var>DIR</var></dt> 
<dd>remove rc files from the <var>DIR</var>. This can be specified multiple times.</dd> 
<dt><code>-h</code></dt> 
<dd>show usage instructions.</dd> 
<dt><code>-I</code> <var>EXCL_PAT</var></dt> 
<dd>remove rc files that match <var>EXCL_PAT</var> despite being excluded by the <code>-x</code> flag or a setting in rcrc(5). This can be repeated with additional patterns. See lsrc(1), EXCLUDE PATTERN, for more details.</dd> 
<dt><code>-K</code></dt> 
<dd>skip pre- and post-hooks</dd> 
<dt><code>-k</code></dt> 
<dd>run pre- and post-hooks. This is the default.</dd> 
<dt><code>-q</code></dt> 
<dd>decrease verbosity</dd> 
<dt><code>-S</code> <var>EXCL_PAT</var></dt> 
<dd>when removing dotfiles, any file that matches <var>EXCL_PAT</var> should be treated as a file that was symlinked, even if it is a directory. This can be repeated.</dd> 
<dt><code>-s</code> <var>EXCL_PAT</var></dt> 
<dd>when removing dotfiles, any directory that matches <var>EXCL_PAT</var> should be recurred upon like normal. This is the default, and is the opposite of <code>-S</code>. This can be repeated.</dd> 
<dt><code>-t</code> <var>TAG</var></dt> 
<dd>remove dotfiles according to <var>TAG</var></dd> 
<dt><code>-U</code> <var>EXCL_PAT</var></dt> 
<dd>any rc file or directory that matches <var>EXCL_PAT</var> is considered to have been installed without a leading dot when removing them. Must be specified for rc files or directories that were indeed installed without a leading dot. This can be repeated. See the documentation of the <code>-U</code> option in lsrc(1) for more information.</dd> 
<dt><code>-u</code> <var>EXCL_PAT</var></dt> 
<dd>any rc file or directory that matches <var>EXCL_PAT</var> is considered to have been installed with a leading dot when removing them. This is the default, and is the opposite of <code>-U</code>. This can be repeated. See the documentation of the <code>-u</code> option in lsrc(1) for more information.</dd> 
<dt><code>-v</code></dt> 
<dd>increase verbosity. This can be repeated for extra verbosity.</dd> 
<dt><code>-V</code></dt> 
<dd>show the version number.</dd> 
<dt><code>-x</code> <var>EXCL_PAT</var></dt> 
<dd>do not remove rc files that match <var>EXCL_PAT</var>. This can be repeated with additional patterns. See lsrc(1), EXCLUDE PATTERN, for more details.</dd> 
<dt><var>files</var></dt> 
<dd>only remove the specified file(s)</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>RCRC</code></dt> 
<dd>User configuration file. Defaults to ~/.rcrc.</dd>
</dl> <h2>FILES</h2>
<p>~/.rcrc</p> <h2>EXAMPLES</h2>
<p><code>rcdn -v</code></p>
<p><code>rcdn zshrc</code></p>
<p><code>rcdn -t python</code></p>
<p><code>rcdn -d ~/corporate-dotfiles</code></p>
<p><code>rcdn -x '*:.zshrc'</code></p> <h2>SEE ALSO</h2>
<p>lsrc(1), mkrc(1), rcup(1), rcrc(5), rcm(7)</p> <h2>AUTHORS</h2>
<p><code>rcdn</code> is maintained by Mike Burns &lt;<a href="mailto:mburns@thoughtbot.com">mburns@thoughtbot.com</a>&gt; and <a href="http://thoughtbot.com">thoughtbot</a></p>
