---
title: "rcup(1)"
name: "rcup"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rcup/"
description: "rcup – update and install dotfiles managed by rcm"
---

<p><code>rcup</code> – update and install dotfiles managed by rcm</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>rcup</code></td> <td>[<code>-CfhiKkqVv</code>] [<code>-B</code> <var>hostname</var>] [<code>-d</code> <var>dir</var>] [<code>-g</code>] [<code>-I</code> <var>excl_pat</var>] [<code>-S</code> <var>excl_pat</var>] [<code>-s</code> <var>excl_pat</var>] [<code>-t</code> <var>tag</var>] [<code>-U</code> <var>excl_pat</var>] [<code>-u</code> <var>excl_pat</var>] [<code>-x</code> <var>excl_pat</var>] [<var>files ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This is a program to update and install personal dotfiles. These dotfiles are managed in a separate directory. Use <code>rcup</code> to install files from your dotfiles directories or from host- or tag-specific directories within.</p>
<p>See DIRECTORY LAYOUT for details on the directory layout.</p>
<p>It supports these options:</p>
<dl> 
<dt><code>-B</code> <var>HOSTNAME</var></dt> 
<dd>treat host-HOSTNAME as the host-specific directory instead of computing it.</dd> 
<dt><code>-C</code></dt> 
<dd>copy the files instead of symlinking them.</dd> 
<dt><code>-d</code> <var>DIR</var></dt> 
<dd>install dotfiles from the <var>DIR</var>. This can be specified multiple times.</dd> 
<dt><code>-f</code></dt> 
<dd>if the rc file already exists in your home directory but does not match the file in your dotfiles directory, remove the rc file then create the symlink.</dd> 
<dt><code>-g</code></dt> 
<dd>print to <code>stdout</code> a standalone shell script that will run the <code>rcup</code> command as specified. Nothing on your filesystem will be modified by <code>rcup</code> when this flag is passed.</dd> 
<dt><code>-h</code></dt> 
<dd>show usage instructions.</dd> 
<dt><code>-I</code> <var>EXCL_PAT</var></dt> 
<dd>install rc files that match <var>EXCL_PAT</var> despite being excluded by the <code>-x</code> flag or a setting in rcrc(5). This can be repeated with additional patterns. See lsrc(1), EXCLUDE PATTERN, for more details.</dd> 
<dt><code>-i</code></dt> 
<dd>if the rc file already exists in your home directory but does not match the file in your dotfiles directory, prompt for how to handle it. This is the default.</dd> 
<dt><code>-K</code></dt> 
<dd>skip pre- and post-hooks.</dd> 
<dt><code>-k</code></dt> 
<dd>run pre- and post-hooks (see DIRECTORY LAYOUT for more details on hooks). This is the default.</dd> 
<dt><code>-S</code> <var>EXCL_PAT</var></dt> 
<dd>any rc file that matches <var>EXCL_PAT</var> is installed using a symlink even if it is a directory. This option can be repeated.</dd> 
<dt><code>-s</code> <var>EXCL_PAT</var></dt> 
<dd>any file that matches <var>EXCL_PAT</var> is installed as normal, in accordance with the ALGORITHM section below. This is the opposite of <code>-S</code>. This option can be repeated.</dd> 
<dt><code>-t</code> <var>TAG</var></dt> 
<dd>install dotfiles according to <var>TAG</var>.</dd> 
<dt><code>-U</code> <var>EXCL_PAT</var></dt> 
<dd>any rc file that matches <var>EXCL_PAT</var> is installed without a leading dot. This option can be repeated. See the documentation of the <code>-U</code> option in lsrc(1) for more information.</dd> 
<dt><code>-u</code> <var>EXCL_PAT</var></dt> 
<dd>any rc file that matches <var>EXCL_PAT</var> is installed with a leading dot. This is the opposite of <code>-U</code>. This option can be repeated. This is the default. See the documentation of the <code>-u</code> option in lsrc(1) for more information.</dd> 
<dt><code>-q</code></dt> 
<dd>decrease verbosity.</dd> 
<dt><code>-V</code></dt> 
<dd>show the version number.</dd> 
<dt><code>-v</code></dt> 
<dd>increase verbosity. This can be repeated for extra verbosity. Verbose messages are printed to <code>stderr</code>.</dd> 
<dt><code>-x</code> <var>EXCL_PAT</var></dt> 
<dd>do not install rc files that match <var>EXCL_PAT</var>. This can be repeated with additional patterns. See lsrc(1), EXCLUDE PATTERN, for more details.</dd> 
<dt><var>files</var></dt> 
<dd>only install the specified file(s)</dd>
</dl> <h2>DIRECTORY LAYOUT</h2>
<p>Any non-dot non-meta file or directory under your dotfiles directory will be installed as a dotfile. For example, .dotfiles/zshrc will be installed into ~/.zshrc .</p>
<p>Files are installed as symlinks. Directories are installed by making directories. The <code>-C</code> flag causes files to be installed as copies instead of symlinks. The <var>COPY_ALWAYS</var> option in rcrc(5) can be used to list files that must only be copied. Copied files are not updated in your dotfiles directory.</p>
<p>Three meta files are supported: host-specific files, tagged files, hooks.</p>
<p>Host-specific files go in a directory named for the host, prefixed with host-. For example, .dotfiles/host-scarlett contains files specific to the computer with hostname scarlett, and these files will only be installed on the computer with hostname scarlett.</p>
<p>Tagged files go in a directory named for the tag, prefixed with <code>tag-</code>. Therefore, files under .dotfiles/tag-git are only installed when installing using the <code>git</code> tag.</p>
<p>Hooks go in a directory named hooks. Two hooks are supported by <code>rcup</code>: pre-up and post-up. These go in files or directories with predictable filenames: .dotfiles/hooks/pre-up and .dotfiles/hooks/post-up, or .dotfiles/hooks/pre-up/* and .dotfiles/hooks/post-up/*. These files must be executable. They are run every time <code>rcup</code> is run, and therefore must be idempotent.</p>
<p>Hooks will be executed one at a time, sorted alphabetically. For instance, hooks/pre-up/animals will run before hooks/pre-up/aquariums, and hooks/pre-up/4-eyes will run before hooks/post-up/2-u-nothing-compares.</p> <h2>ALGORITHM</h2>
<p>It is instructive to understand the process <code>rcup</code> uses when synchronizing your rc files:</p>
<ol> <li>The pre-up hook is run.</li> <li>All non-host, non-tag files without a dot prefix are symlinked to the dotted filename in your home directory. So, .dotfiles/tigrc is symlinked to ~/.tigrc.</li> <li>All non-host, non-tag directories have their structure copied to your home directory, then a non-dotted symlink is created within. So for example, .dotfiles/vim/autoload/haskell.vim causes the ~/.vim/autoload directory to be created, then haskell.vim is symlinked within.</li> <li>Steps (2) and (3) are applied to host-specific files. These are files under a directory named host-<var>$HOSTNAME</var>.</li> <li>Steps (2) and (3) are applied to tag-specific files. These are files under directories named tag-<var>$TAG_NAME</var>, where <var>$TAG_NAME</var> is the name of each specified tag in turn, taken from the command line or from rcrc(5).</li> <li>The post-up hook is run.</li>
</ol> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>RCRC</code></dt> 
<dd>User configuration file. Defaults to ~/.rcrc.</dd>
</dl> <h2>FILES</h2>
<p>~/.dotfiles ~/.rcrc</p> <h2>SEE ALSO</h2>
<p>lsrc(1), mkrc(1), rcdn(1), rcrc(5), rcm(7)</p> <h2>AUTHORS</h2>
<p><code>rcup</code> is maintained by Mike Burns &lt;<a href="mailto:mburns@thoughtbot.com">mburns@thoughtbot.com</a>&gt; and <a href="http://thoughtbot.com">thoughtbot</a></p>
