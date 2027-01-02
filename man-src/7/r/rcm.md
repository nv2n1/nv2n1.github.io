---
title: "rcm(7)"
name: "rcm"
section: "7"
letter: "r"
url: "/docs/linux/man/7-rcm/"
description: "rcm – dotfile management"
---

<p><code>rcm</code> – dotfile management</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lsrc</code></td> <td></td> </tr>
</table><table> <tr> <td><code>mkrc</code></td> <td></td> </tr>
</table><table> <tr> <td><code>rcdn</code></td> <td></td> </tr>
</table><table> <tr> <td><code>rcup</code></td> <td></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The rcm suite of tools is for managing dotfiles directories. This is a directory containing all the <code>.*rc</code> files in your home directory (.zshrc, .vimrc, and so on). These files have gone by many names in history, such as “rc files” because they typically end in <code>rc</code> or “dotfiles” because they begin with a period.</p>
<p>This suite is useful for committing your rc files to a central repository to share, but it also scales to a more complex situation such as multiple source directories shared between computers with some host-specific or task-specific files.</p>
<p>This guide serves as a tutorial motivating the suite. For a list of quick reference documentation see the SEE ALSO section below.</p> <h2>QUICK START FOR EXISTING DOTFILES DIRECTORIES</h2>
<p>This section is for those who already have an existing dotfiles directory; this directory is ~/.dotfiles; the directory only contains rc files; and these rc filenames do not begin with a period. See the caveats below if this is not you.</p>
<ol> <li>Dry run with lsrc(1). Look for anything unexpected in here, such as ~/.install or ~/.Makefile, or an empty list of dotfiles.  <p><code>lsrc</code></p> </li> <li>Update any symlinks with rcup(1). This is likely to do nothing, since your dotfiles already exist.  <p><code>rcup -v</code></p> </li> <li>When necessary, add new rc files to the dotfiles directory with mkrc(1).  <p><code>mkrc ~/.tigrc</code></p> <p>In the other direction, you can use rcup(1) to create the symlinks from ~/.dotfiles to your home directory.</p>  <p><code>rcup tigrc</code></p> </li>
</ol> <h3>COMMON PROBLEM: EXISTING INSTALL SCRIPTS</h3>
<p>Many existing dotfile directories have scripts named install or Makefile in the directory. This will cause a ~/.install or ~/.Makefile symlink to be created in your home directory. Use an exclusion pattern to ignore these.</p>

<p><code>rcup -x install -x Rakefile -x Makefile -x install.sh</code></p> <h3>COMMON PROBLEM: DOTTED FILENAMES IN DOTFILES DIRECTORY</h3>
<p>A less common situation is for all the filenames in your dotfiles directory to be prefixed with a period. These files are skipped by the rcm suite, and thus would result in nothing happening. The only option in this case is to rename all the files, for example by using a shell command like the following.</p>

<p><code>find ~/.dotfiles -name '.*' -exec echo mv {} `echo {} | sed 's/.//'` ;</code></p>
<p>Note that this will break any existing symlinks. Those can be safely removed using the rcdn(1) command.</p>

<p><code>rcdn -v</code></p> <h3>COMMON PROBLEM: DOTFILES DIRECTORY NOT IN ~/.dotfiles</h3>
<p>This all assumes that your dotfiles directory is ~/.dotfiles. If it is elsewhere and you do not want to move it you can use the <code>-d</code> <var>DIR</var> option to rcup(1) or modify <code>DOTFILES_DIRS</code> in rcrc(5).</p>

<p><code>rcup -d configs -v</code></p> <h3>COMMON PROBLEM: CONFIGURATION FILES/DIRECTORIES WITHOUT DOTS</h3>
<p>By default, the rcm suite will prefix every file and directory it manages with a dot. If that is not desired, for example in the case of ~/bin or ~/texmf, you can add that file or directory to <code>UNDOTTED</code> in rcrc(5) or use the <code>-U</code> option. For example:</p>

<p><code>mkrc -U bin</code></p> <h2>QUICK START FOR EMPTY DOTFILES DIRECTORIES</h2>
<p>This section is for those who do not have an existing dotfiles directory and whose dotfiles are standard.</p>
<ol> <li>Add your rc files to a dotfiles directory with mkrc(1).  <p><code>mkrc .zshrc .gitconfig .tigrc</code></p> </li> <li>Synchronize your home directory with rcup(1)  <p><code>rcup -v</code></p> </li>
</ol>
<p>This will give you a directory named ~/.dotfiles with your dotfiles in it. Your original dotfiles will be symlinks into this directory. For example, ~/.zshrc will be a symlink to ~/.dotfiles/zshrc.</p> <h2>TAGGED DOTFILES</h2>
<p>This suite becomes more powerful if you share your dotfiles directory between computers, either because multiple people share the same directory or because you have multiple computers.</p>
<p>If you share the dotfiles directory between people, you may end up with some irrelevant or even incorrect rc files. For example, you may have a .zshrc while your other contributor has a .bashrc. This situation can be handled with tags.</p>
<ol> <li>A tag is a directory under the dotfiles directory that starts with the letters <code>tag-</code>. We can handle the competing shell example by making a tag-zsh directory and moving the .zshrc file into it using mkrc(1) and passing the <code>-t</code> option.  <p><code>mkrc -t zsh .zshrc</code></p> </li> <li>When updating with rcup(1) you can pass the <code>-t</code> option to include the tags you want. This can also be set in the rcrc(5) configuration file with the <code>TAGS</code> variable.  <p><code>rcup -t zsh</code></p> </li>
</ol> <h2>MULTIPLE DOTFILE DIRECTORIES</h2>
<p>Another common situation is combining multiple dotfiles directories that people have shared with you. For this we have the <code>-d</code> flag or the <code>DOTFILES_DIRS</code> option in .rcrc.</p>
<p>The following rcup invocation will go in sequence through the three dotfiles directories, updating any symlinks as needed. Any overlapping rc files will use the first result, not the last; that is, .dotfiles/vimrc will take precedence over marriage-dotfiles/vimrc.</p>

<p><code>rcup -d .dotfiles -d marriage-dotfiles -d thoughtbot-dotfiles</code></p>
<p>An exclusion pattern can be tied to a specific dotfiles directory.</p>

<p><code>rcup -d .dotfiles -d work-dotfiles -x 'work-dotfiles:powrc'</code></p> <h2>HOST-SPECIFIC DOTFILES</h2>
<p>You can also mark host-specific files. This will go by the hostname. The rcrc(5) configuration file is a popular candidate for a host-specific file, since the tags and dotfile directories listed in there are often specific to a single machine.</p>

<p><code>mkrc -o .rcrc</code></p>
<p>If your hostname is difficult to compute, or you otherwise want to use a different hostname, you can use the <code>-B</code> flag.</p>

<p><code>mkrc -B eggplant .rcrc</code></p> <h2>STANDALONE INSTALLATION SCRIPT</h2>
<p>The rcup(1) tool can be used to generate a portable shell script. Instead of running a command such as <a href="/docs/linux/man/1-ln/">ln</a>(1) or <a href="/docs/linux/man/1-rm/">rm</a>(1), it will print the command to <code>stdout</code>. This is controlled with the <code>-g</code> flag. Note that this will generate a script to create an exact replica of the synchronization, including tags, host-specific files, and dotfiles directories.</p>

<p><code>env RCRC=/dev/null rcup -B 0 -g &gt; install.sh</code></p>
<p>Using the above command, you can now run <code>install.sh</code> to install (or re-install) your rc files. The <code>install.sh</code> script can be stored in your dotfiles directory, copied between computers, and so on.</p> <h2>RATIONALE</h2>
<p>The rcm suite was built as an abstraction over the shell, Ruby, Python, and make scripts people were writing and sharing. It is intended to run on any unix system and support the range from simple to complex dotfile directories.</p>
<p>As such, this suite is useful as a common base. Through this we can share tools and develop this further as a first-class entity. It is also our hope that a common set of tools will encourage others to share their dotfiles, too.</p> <h2>FILES</h2>
<p>~/.dotfiles ~/.rcrc</p> <h2>SEE ALSO</h2>
<p>lsrc(1), mkrc(1), rcdn(1), rcup(1), rcrc(5)</p> <h2>AUTHORS</h2>
<p><code>rcm</code> is maintained by Mike Burns &lt;<a href="mailto:mburns@thoughtbot.com">mburns@thoughtbot.com</a>&gt; and <a href="http://thoughtbot.com">thoughtbot</a></p>
