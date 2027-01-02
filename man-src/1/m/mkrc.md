---
title: "mkrc(1)"
name: "mkrc"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkrc/"
description: "mkrc – bless files into a dotfiles managed by rcm"
---

<p><code>mkrc</code> – bless files into a dotfiles managed by rcm</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mkrc</code></td> <td>[<code>-ChoqSsVvUukK</code>] [<code>-t</code> <var>tag</var>] [<code>-d</code> <var>dir</var>] [<code>-B</code> <var>hostname</var>] <var>files ...</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This program adds files to your dotfiles directory then update them back into your home directory. It can install files under a tag or install them in a different source directory. Remember to first create standard rc files, then use <code>mkrc</code> on them.</p>
<p>It supports these options:</p>
<dl> 
<dt><code>-B</code> <var>HOSTNAME</var></dt> 
<dd>use the supplied hostname instead of computing one. Implies <code>-o</code>.</dd> 
<dt><code>-C</code></dt> 
<dd>copy instead of symlinking when installing the rc file back into your home directory. This will prevent future updates in the dotfiles directory for added element, and its contents if it is a directory.</dd> 
<dt><code>-d</code> <var>DIR</var></dt> 
<dd>install dotfiles under the specified directory. Use only once to override DOTFILES_DIRS value from RCRC and the absolute default value.</dd> 
<dt><code>-h</code></dt> 
<dd>show usage instructions.</dd> 
<dt><code>-o</code></dt> 
<dd>install dotfiles into the host-specific directory.</dd> 
<dt><code>-q</code></dt> 
<dd>decrease verbosity.</dd> 
<dt><code>-S</code></dt> 
<dd>treat the specified rc files as files to be symlinked, even if they are directories.</dd> 
<dt><code>-s</code></dt> 
<dd>if the rc file is a file, symlink it; otherwise, make a directory structure as described in rcup(1) in the section ALGORITHM. This is the default.</dd> 
<dt><code>-t</code> <var>TAG</var></dt> 
<dd>install dotfiles according to tag</dd> 
<dt><code>-U</code></dt> 
<dd>the specified files or directories are to be installed without a leading dot.</dd> 
<dt><code>-u</code></dt> 
<dd>the specified files or directories are to be installed with a leading dot. This is the default.</dd> 
<dt><code>-v</code></dt> 
<dd>increase verbosity. This can be repeated for extra verbosity.</dd> 
<dt><code>-V</code></dt> 
<dd>show the version number.</dd> 
<dt><code>-k</code></dt> 
<dd>pass -k to rcup when installing the made rc file. This option enables pre- and post-hooks, which is the default, making this effectively a no-op. See the ALGORITHM section in rcup(1).</dd> 
<dt><code>-K</code></dt> 
<dd>pass -K to rcup when installing the made rc file. This option prevents pre- and post-up hooks from running as part of creating the rc file. See the ALGORITHM section in rcup(1).</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>RCRC</code></dt> 
<dd>User configuration file. Defaults to ~/.rcrc.</dd>
</dl> <h2>FILES</h2>
<p>~/.dotfiles ~/.rcrc</p> <h2>EXAMPLES</h2>
<p><code>mkrc ~/.vimrc</code></p>
<p><code>mkrc -t zsh -d company-dotfiles ~/.zshrc ~/.zlogin</code></p>
<p><code>mkrc -o ~/.rcrc</code></p>
<p><code>mkrc -C .ssh</code></p>
<p><code>mkrc -S .zpretzo</code></p>
<p><code>mkrc -U bin</code></p> <h2>SEE ALSO</h2>
<p>lsrc(1), rcdn(1), rcup(1), rcrc(5), rcm(7)</p> <h2>AUTHORS</h2>
<p><code>mkrc</code> is maintained by Mike Burns &lt;<a href="mailto:mburns@thoughtbot.com">mburns@thoughtbot.com</a>&gt; and <a href="http://thoughtbot.com">thoughtbot</a></p>
