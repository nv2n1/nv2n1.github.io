---
title: "stow(8)"
name: "stow"
section: "8"
letter: "s"
url: "/docs/linux/man/8-stow/"
description: "stow – manage farms of symbolic links"
---

<p>stow – manage farms of symbolic links</p> <h2>SYNOPSIS</h2>
<pre><code>stow [ options ] package ...</code></pre><h2>DESCRIPTION</h2>
<p>This manual page describes GNU Stow 2.4.1. This is not the definitive documentation for Stow; for that, see the accompanying info manual, e.g. by typing &quot;info stow&quot;.</p>
<p>Stow is a symlink farm manager which takes distinct sets of software and/or data located in separate directories on the filesystem, and makes them all appear to be installed in a single directory tree.</p>
<p>Originally Stow was born to address the need to administer, upgrade, install, and remove files in independent software packages without confusing them with other files sharing the same file system space. For instance, many years ago it used to be common to compile programs such as Perl and Emacs from source. By using Stow, <i>/usr/local/bin</i> could contain symlinks to files within <i>/usr/local/stow/emacs/bin</i>, <i>/usr/local/stow/perl/bin</i> etc., and likewise recursively for any other subdirectories such as <i>.../share</i>, <i>.../man</i>, and so on.</p>
<p>While this is useful for keeping track of system-wide and per-user installations of software built from source, in more recent times software packages are often managed by more sophisticated package management software such as rpm, dpkg, and Nix / GNU Guix, or language-native package managers such as Ruby's gem, Python's pip, Javascript's npm, and so on.</p>
<p>However Stow is still used not only for software package management, but also for other purposes, such as facilitating a more controlled approach to management of configuration files in the user's home directory, especially when coupled with version control systems.</p>
<p>Stow was inspired by Carnegie Mellon's Depot program, but is substantially simpler and safer. Whereas Depot required database files to keep things in sync, Stow stores no extra state between runs, so there's no danger (as there was in Depot) of mangling directories when file hierarchies don't match the database. Also unlike Depot, Stow will never delete any files, directories, or links that appear in a Stow directory (e.g., <i>/usr/local/stow/emacs</i>), so it's always possible to rebuild the target tree (e.g., <i>/usr/local</i>).</p>
<p>Stow is implemented as a combination of a Perl script providing a CLI interface, and a backend Perl module which does most of the work.</p> <h2>TERMINOLOGY</h2>
<p>A &quot;package&quot; is a related collection of files and directories that you wish to administer as a unit -- e.g., Perl or Emacs -- and that needs to be installed in a particular directory structure -- e.g., with <i>bin</i>, <i>lib</i>, and <i>man</i> subdirectories.</p>
<p>A &quot;target directory&quot; is the root of a tree in which one or more packages wish to <b>appear</b> to be installed. A common, but by no means the only such location is <i>/usr/local</i>. The examples in this manual page will use <i>/usr/local</i> as the target directory.</p>
<p>A &quot;stow directory&quot; is the root of a tree containing separate packages in private subtrees. When Stow runs, it uses the current directory as the default stow directory. The examples in this manual page will use <i>/usr/local/stow</i> as the stow directory, so that individual packages will be, for example, <i>/usr/local/stow/perl</i> and <i>/usr/local/stow/emacs</i>.</p>
<p>An &quot;installation image&quot; is the layout of files and directories required by a package, relative to the target directory. Thus, the installation image for Perl includes: a <i>bin</i> directory containing <i>perl</i> and <i>a2p</i> (among others); an <i>info</i> directory containing Texinfo documentation; a <i>lib/perl</i> directory containing Perl libraries; and a <i>man/man1</i> directory containing man pages.</p>
<p>A &quot;package directory&quot; is the root of a tree containing the installation image for a particular package. Each package directory must reside in a stow directory -- e.g., the package directory <i>/usr/local/stow/perl</i> must reside in the stow directory <i>/usr/local/stow</i>. The &quot;name&quot; of a package is the name of its directory within the stow directory -- e.g., <i>perl</i>.</p>
<p>Thus, the Perl executable might reside in <i>/usr/local/stow/perl/bin/perl</i>, where <i>/usr/local</i> is the target directory, <i>/usr/local/stow</i> is the stow directory, <i>/usr/local/stow/perl</i> is the package directory, and <i>bin/perl</i> within is part of the installation image.</p>
<p>A &quot;symlink&quot; is a symbolic link. A symlink can be &quot;relative&quot; or &quot;absolute&quot;. An absolute symlink names a full path; that is, one starting from <i>/</i>. A relative symlink names a relative path; that is, one not starting from <i>/</i>. The target of a relative symlink is computed starting from the symlink's own directory. Stow only creates relative symlinks.</p> <h2>OPTIONS</h2>
<p>The stow directory is assumed to be the value of the &quot;STOW_DIR&quot; environment variable or if unset the current directory, and the target directory is assumed to be the parent of the current directory (so it is typical to execute <i>stow</i> from the directory <i>/usr/local/stow</i>). Each <i>package</i> given on the command line is the name of a package in the stow directory (e.g., <i>perl</i>). By default, they are installed into the target directory (but they can be deleted instead using &quot;-D&quot;).</p>
<dl> 
<dt>-n</dt> 
 
<dt>--no</dt> 
 
<dt>--simulate</dt> 
<dd>Do not perform any operations that modify the filesystem; merely show what would happen.</dd> 
<dt>-d DIR</dt> 
 
<dt>--dir=DIR</dt> 
<dd>Set the stow directory to &quot;DIR&quot; instead of the current directory. This also has the effect of making the default target directory be the parent of &quot;DIR&quot;.</dd> 
<dt>-t DIR</dt> 
 
<dt>--target=DIR</dt> 
<dd>Set the target directory to &quot;DIR&quot; instead of the parent of the stow directory.</dd> 
<dt>-v</dt> 
 
<dt>--verbose[=N]</dt> 
<dd>Send verbose output to standard error describing what Stow is doing. Verbosity levels are from 0 to 5; 0 is the default. Using &quot;-v&quot; or &quot;--verbose&quot; increases the verbosity by one; using `--verbose=N' sets it to N.</dd> 
<dt>-S</dt> 
 
<dt>--stow</dt> 
<dd>Stow the packages that follow this option into the target directory. This is the default action and so can be omitted if you are only stowing packages rather than performing a mixture of stow/delete/restow actions.</dd> 
<dt>-D</dt> 
 
<dt>--delete</dt> 
<dd>Unstow the packages that follow this option from the target directory rather than installing them.</dd> 
<dt>-R</dt> 
 
<dt>--restow</dt> 
<dd>Restow packages (first unstow, then stow again). This is useful for pruning obsolete symlinks from the target tree after updating the software in a package.</dd> 
<dt>--adopt</dt> 
<dd><b>Warning!</b> This behaviour is specifically intended to alter the contents of your stow directory. If you do not want that, this option is not for you. <p>When stowing, if a target is encountered which already exists but is a plain file (and hence not owned by any existing stow package), then normally Stow will register this as a conflict and refuse to proceed. This option changes that behaviour so that the file is moved to the same relative place within the package's installation image within the stow directory, and then stowing proceeds as before. So effectively, the file becomes adopted by the stow package, without its contents changing.</p> </dd> 
<dt>--no-folding</dt> 
<dd>Disable folding of newly stowed directories when stowing, and refolding of newly foldable directories when unstowing.</dd> 
<dt>--ignore=REGEX</dt> 
<dd>Ignore files ending in this Perl regex.</dd> 
<dt>--defer=REGEX</dt> 
<dd>Don't stow files beginning with this Perl regex if the file is already stowed to another package.</dd> 
<dt>--override=REGEX</dt> 
<dd>Force stowing files beginning with this Perl regex if the file is already stowed to another package.</dd> 
<dt>--dotfiles</dt> 
<dd>Enable special handling for &quot;dotfiles&quot; (files or folders whose name begins with a period) in the package directory. If this option is enabled, Stow will add a preprocessing step for each file or folder whose name begins with &quot;dot-&quot;, and replace the &quot;dot-&quot; prefix in the name by a period (.). This is useful when Stow is used to manage collections of dotfiles, to avoid having a package directory full of hidden files. <p>For example, suppose we have a package containing two files, <i>stow/dot-bashrc</i> and <i>stow/dot-emacs.d/init.el</i>. With this option, Stow will create symlinks from <i>.bashrc</i> to <i>stow/dot-bashrc</i> and from <i>.emacs.d/init.el</i> to <i>stow/dot-emacs.d/init.el</i>. Any other files, whose name does not begin with &quot;dot-&quot;, will be processed as usual.</p> </dd> 
<dt>-V</dt> 
 
<dt>--version</dt> 
<dd>Show Stow version number, and exit.</dd> 
<dt>-h</dt> 
 
<dt>--help</dt> 
<dd>Show Stow command syntax, and exit.</dd>
</dl> <h2>INSTALLING PACKAGES</h2>
<p>The default action of Stow is to install a package. This means creating symlinks in the target tree that point into the package tree. Stow attempts to do this with as few symlinks as possible; in other words, if Stow can create a single symlink that points to an entire subtree within the package tree, it will choose to do that rather than create a directory in the target tree and populate it with symlinks.</p>
<p>For example, suppose that no packages have yet been installed in <i>/usr/local</i>; it's completely empty (except for the <i>stow</i> subdirectory, of course). Now suppose the Perl package is installed. Recall that it includes the following directories in its installation image: <i>bin</i>; <i>info</i>; <i>lib/perl</i>; <i>man/man1</i>. Rather than creating the directory <i>/usr/local/bin</i> and populating it with symlinks to <i>../stow/perl/bin/perl</i> and <i>../stow/perl/bin/a2p</i> (and so on), Stow will create a single symlink, <i>/usr/local/bin</i>, which points to <i>stow/perl/bin</i>. In this way, it still works to refer to <i>/usr/local/bin/perl</i> and <i>/usr/local/bin/a2p</i>, and fewer symlinks have been created. This is called &quot;tree folding&quot;, since an entire subtree is &quot;folded&quot; into a single symlink.</p>
<p>To complete this example, Stow will also create the symlink <i>/usr/local/info</i> pointing to <i>stow/perl/info</i>; the symlink <i>/usr/local/lib</i> pointing to <i>stow/perl/lib</i>; and the symlink <i>/usr/local/man</i> pointing to <i>stow/perl/man</i>.</p>
<p>Now suppose that instead of installing the Perl package into an empty target tree, the target tree is not empty to begin with. Instead, it contains several files and directories installed under a different system-administration philosophy. In particular, <i>/usr/local/bin</i> already exists and is a directory, as are <i>/usr/local/lib</i> and <i>/usr/local/man/man1</i>. In this case, Stow will descend into <i>/usr/local/bin</i> and create symlinks to <i>../stow/perl/bin/perl</i> and <i>../stow/perl/bin/a2p</i> (etc.), and it will descend into <i>/usr/local/lib</i> and create the tree-folding symlink <i>perl</i> pointing to <i>../stow/perl/lib/perl</i>, and so on. As a rule, Stow only descends as far as necessary into the target tree when it can create a tree-folding symlink.</p>
<p>The time often comes when a tree-folding symlink has to be undone because another package uses one or more of the folded subdirectories in its installation image. This operation is called &quot;splitting open&quot; a folded tree. It involves removing the original symlink from the target tree, creating a true directory in its place, and then populating the new directory with symlinks to the newly-installed package <b>and</b> to the old package that used the old symlink. For example, suppose that after installing Perl into an empty <i>/usr/local</i>, we wish to install Emacs. Emacs's installation image includes a <i>bin</i> directory containing the <i>emacs</i> and <i>etags</i> executables, among others. Stow must make these files appear to be installed in <i>/usr/local/bin</i>, but presently <i>/usr/local/bin</i> is a symlink to <i>stow/perl/bin</i>. Stow therefore takes the following steps: the symlink <i>/usr/local/bin</i> is deleted; the directory <i>/usr/local/bin</i> is created; links are made from <i>/usr/local/bin</i> to <i>../stow/emacs/bin/emacs</i> and <i>../stow/emacs/bin/etags</i>; and links are made from <i>/usr/local/bin</i> to <i>../stow/perl/bin/perl</i> and <i>../stow/perl/bin/a2p</i>.</p>
<p>When splitting open a folded tree, Stow makes sure that the symlink it is about to remove points inside a valid package in the current stow directory.</p> <h3>Stow will never delete anything that it doesn't own.</h3>
<p>Stow &quot;owns&quot; everything living in the target tree that points into a package in the stow directory. Anything Stow owns, it can recompute if lost. Note that by this definition, Stow doesn't &quot;own&quot; anything <b>in</b> the stow directory or in any of the packages.</p>
<p>If Stow needs to create a directory or a symlink in the target tree and it cannot because that name is already in use and is not owned by Stow, then a conflict has arisen. See the &quot;Conflicts&quot; section in the info manual.</p> <h2>DELETING PACKAGES</h2>
<p>When the &quot;-D&quot; option is given, the action of Stow is to delete a package from the target tree. Note that Stow will not delete anything it doesn't &quot;own&quot;. Deleting a package does <b>not</b> mean removing it from the stow directory or discarding the package tree.</p>
<p>To delete a package, Stow recursively scans the target tree, skipping over the stow directory (since that is usually a subdirectory of the target tree) and any other stow directories it encounters (see &quot;Multiple stow directories&quot; in the info manual). Any symlink it finds that points into the package being deleted is removed. Any directory that contained only symlinks to the package being deleted is removed. Any directory that, after removing symlinks and empty subdirectories, contains only symlinks to a single other package, is considered to be a previously &quot;folded&quot; tree that was &quot;split open.&quot; Stow will re-fold the tree by removing the symlinks to the surviving package, removing the directory, then linking the directory back to the surviving package.</p> <h2>RESOURCE FILES</h2>
<p><i>Stow</i> searches for default command line options at <i>.stowrc</i> (current directory) and <i>~/.stowrc</i> (home directory) in that order. If both locations are present, the files are effectively appended together.</p>
<p>The effect of options in the resource file is similar to simply prepending the options to the command line. For options that provide a single value, such as <i>--target</i> or <i>--dir</i>, the command line option will overwrite any options in the resource file. For options that can be given more than once, <i>--ignore</i> for example, command line options and resource options are appended together.</p>
<p>Environment variables and the tilde character (<i>~</i>) will be expanded for options that take a file path.</p>
<p>The options <i>-D</i>, <i>-R</i>, <i>-S</i>, and any packages listed in the resource file are ignored.</p>
<p>See the info manual for more information on how stow handles resource file.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <i>stow</i> is maintained as a Texinfo manual. If the <i>info</i> and <i>stow</i> programs are properly installed at your site, the command</p>

<pre>    info stow
</pre>
<p>should give you access to the complete manual.</p> <h2>BUGS</h2>
<p>Please report bugs in Stow using the Debian bug tracking system.</p>
<p>Currently known bugs include:</p>
<ul> <li>The empty-directory problem. <p>If package <i>foo</i> includes an empty directory -- say, <i>foo/bar</i> -- then if no other package has a <i>bar</i> subdirectory, everything's fine. If another stowed package <i>quux</i>, has a <i>bar</i> subdirectory, then when stowing, <i>targetdir/bar</i> will be &quot;split open&quot; and the contents of <i>quux/bar</i> will be individually stowed. So far, so good. But when unstowing <i>quux</i>, <i>targetdir/bar</i> will be removed, even though <i>foo/bar</i> needs it to remain. A workaround for this problem is to create a file in <i>foo/bar</i> as a placeholder. If you name that file <i>.placeholder</i>, it will be easy to find and remove such files when this bug is fixed.</p> </li> <li>When using multiple stow directories (see &quot;Multiple stow directories&quot; in the info manual), Stow fails to &quot;split open&quot; tree-folding symlinks (see &quot;Installing packages&quot; in the info manual) that point into a stow directory which is not the one in use by the current Stow command. Before failing, it should search the target of the link to see whether any element of the path contains a <i>.stow</i> file. If it finds one, it can &quot;learn&quot; about the cooperating stow directory to short-circuit the <i>.stow</i> search the next time it encounters a tree-folding symlink.</li>
</ul> <h2>AUTHOR</h2>
<p>This man page was originally constructed by Charles Briscoe-Smith from parts of Stow's info manual, and then converted to POD format by Adam Spiers. The info manual contains the following notice, which, as it says, applies to this manual page, too. The text of the section entitled &quot;GNU General Public License&quot; can be found in the file <i>/usr/share/common-licenses/GPL-3</i> on any Debian GNU/Linux system. If you don't have access to a Debian system, or the GPL is not there, write to the Free Software Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA, 02111-1307, USA.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1993, 1994, 1995, 1996 by Bob Glickstein &lt;bobg+stow@zanshin.com&gt;; 2000, 2001 by Guillaume Morin; 2007 by Kahlil Hodgson; 2011 by Adam Spiers; and others.</p>
<p>Permission is granted to make and distribute verbatim copies of this manual provided the copyright notice and this permission notice are preserved on all copies.</p>
<p>Permission is granted to copy and distribute modified versions of this manual under the conditions for verbatim copying, provided also that the section entitled &quot;GNU General Public License&quot; is included with the modified manual, and provided that the entire resulting derived work is distributed under the terms of a permission notice identical to this one.</p>
<p>Permission is granted to copy and distribute translations of this manual into another language, under the above conditions for modified versions, except that this permission notice may be stated in a translation approved by the Free Software Foundation.</p>
