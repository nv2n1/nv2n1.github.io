---
title: "lsrc(1)"
name: "lsrc"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lsrc/"
description: "lsrc – show dotfiles files managed by rcm"
---

<p><code>lsrc</code> – show dotfiles files managed by rcm</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lsrc</code></td> <td>[<code>-FhqVv</code>] [<code>-B</code> <var>hostname</var>] [<code>-d</code> <var>dir</var>] [<code>-I</code> <var>excl_pat</var>] [<code>-S</code> <var>excl_pat</var>] [<code>-s</code> <var>excl_pat</var>] [<code>-t</code> <var>tag</var>] [<code>-U</code> <var>excl_pat</var>] [<code>-u</code> <var>excl_pat</var>] [<code>-x</code> <var>excl_pat</var>] [files ...]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This program lists all configuration files, both the sources in the dotfiles directories and the destinations in your home directory. See rcup(1), the DIRECTORY LAYOUT section, for details on the directory layout. It supports these options:</p>
<dl> 
<dt><code>-B</code> <var>HOSTNAME</var></dt> 
<dd>treat host-HOSTNAME as the host-specific directory instead of computing it based on the computer's hostname</dd> 
<dt><code>-d</code> <var>DIR</var></dt> 
<dd>list dotfiles from the DIR. This can be specified multiple times.</dd> 
<dt><code>-F</code></dt> 
<dd>show symbols next to each file indicating status information. Supported symbols are <code>@</code> which indicates that the file is a symlink, <code>$</code> which indicates it's a symlinked directory, and <code>X</code> to indicate that the file is a copy. More details on copied files and symlinked directories can be found in rcrc(5) under the documentation on <var>COPY_ALWAYS</var> and <var>SYMLINK_DIRS</var>, respectively.</dd> 
<dt><code>-h</code></dt> 
<dd>show usage instructions.</dd> 
<dt><code>-I</code> <var>excl_pat</var></dt> 
<dd>include the files that match the given pattern. This is applied after any <code>-x</code> options. It uses the same pattern language as <code>-x</code>; more details are in the EXCLUDE PATTERN section. Note that you may have to quote the exclude pattern so the shell does not evaluate the glob.</dd> 
<dt><code>-S</code> <var>excl_pat</var></dt> 
<dd>symlink the directories that match the given pattern. See EXCLUDE PATTERN for more details. This option can be repeated. You may need to quote the pattern to prevent the shell from swallowing the glob.</dd> 
<dt><code>-s</code> <var>excl_pat</var></dt> 
<dd>if a directory matches the given pattern, recur inside of it instead of symlinking. See EXCLUDE PATTERN for more details. This is the opposite of the <code>-S</code> option, and can be used to undo it or the <var>SYMLINK_DIRS</var> setting in your rcrc(5) configuration. It can be repeated, and the pattern may need to be quoted to protect it from your shell.</dd> 
<dt><code>-t</code> <var>TAG</var></dt> 
<dd>list dotfiles according to TAG</dd> 
<dt><code>-U</code> <var>excl_pat</var></dt> 
<dd>the rc files or directories matching this pattern will not be symlinked or created with a leading dot. See EXCLUDE PATTERN for more details. This option can be repeated. You may need to quote the pattern to prevent the shell from swallowing the glob.</dd> 
<dt><code>-u</code> <var>excl_pat</var></dt> 
<dd>if an rc file or directory matches the given pattern, it must be dotted. See EXCLUDE PATTERN for more details. This is the opposite of the <code>-U</code> option, and can be used to undo it or the <var>UNDOTTED</var> setting in your rcrc(5) configuration. This option can be repeated. You may need to quote the pattern to prevent the shell from swallowing the glob.</dd> 
<dt><code>-V</code></dt> 
<dd>show the version number.</dd> 
<dt><code>-v</code></dt> 
<dd>increase verbosity. This can be repeated for extra verbosity.</dd> 
<dt><code>-q</code></dt> 
<dd>decrease verbosity</dd> 
<dt><code>-x</code> <var>excl_pat</var></dt> 
<dd>exclude the files that match the given pattern. See EXCLUDE PATTERN for more details. This option can be repeated. Quote the pattern if it contains a valid shell glob.</dd> 
<dt><var>files ...</var></dt> 
<dd>only list the specified file(s)</dd>
</dl> <h2>EXCLUDE PATTERN</h2>
<p>The exclude pattern specifies a colon-separated pair of dotfiles directory and file glob. The dotfiles directory is optional and, if omitted, defaults to <code>*</code>, which is a special token that matches any dotfiles directory. The file glob is relative to the dotfiles directory, ignoring meta directories. A colon combines them.</p>
<p>For example, to ignore all emacs-related items from the thoughtbot-dotfiles directory, use the exclude pattern:</p>

<p><code>thoughtbot-dotfiles:*emacs*</code></p>
<p>To ignore any bash_profile file, use the pattern:</p>

<p><code>*:bash_profile</code></p>
<p>Or more simply:</p>

<p><code>bash_profile</code></p>
<p>Since exclude patterns are often valid shell globs, be sure to quote them. See the caveats noted in BUGS when using an exclude pattern.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>RCRC</code></dt> 
<dd>User configuration file. Defaults to ~/.rcrc.</dd>
</dl> <h2>FILES</h2>
<p>~/.dotfiles ~/.rcrc</p> <h2>SEE ALSO</h2>
<p>mkrc(1), rcdn(1), rcup(1), rcrc(5), rcm(7)</p> <h2>AUTHORS</h2>
<p><code>lsrc</code> is maintained by Mike Burns &lt;<a href="mailto:mburns@thoughtbot.com">mburns@thoughtbot.com</a>&gt; and <a href="http://thoughtbot.com">thoughtbot</a></p>
