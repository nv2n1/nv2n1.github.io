---
title: "dh-exec(1)"
name: "dh-exec"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh-exec/"
description: "dh-exec – Debhelper executable file helpers"
---

<p>dh-exec – Debhelper executable file helpers</p> <h2>SYNOPSIS</h2>
<pre><code>#! /usr/bin/dh-exec
src/libfoo-*.so.* debian/foo-plugins/usr/lib/foo/${DEB_HOST_MULTIARCH}/
etc/example.conf =&gt; debian/foo/etc/foo/foo.conf
[linux-any kfreebsd-any] some-arch-specific-file /usr/lib/foo/</code></pre><h2>DESCRIPTION</h2>
<p>dh-exec is a simple program, meant to be used as the interpreter for executable debhelper config files.</p>
<p>It is a wrapper around the various other sub-commands (see below), and will pipe the input file through all of them in turn, using an ordering that makes most sense in the vast majority of cases.</p>
<p>The order as of now is <i>dh-exec-subst</i> gets run first, followed by <i>dh-exec-install</i>, so that variable expansion happens before files need to be copied.</p>
 <h2>FILTERING</h2>
<p>In all dh-exec handled files, lines can be pre- or post-fixed with a list of architectures for which the rest of the line should apply to. All architectures and wildcards known by <i><a href="/docs/linux/man/1-dpkg-architecture/">dpkg-architecture</a></i>(1) are recognised, even negated ones.</p>
 <h2>ARCHITECTURE</h2>
<p>dh-exec is built up from three layers: there is the <b>dh-exec</b> utility, its single entry point, the only thing one will need to call.</p>
<p>Below that, there are the various <i>sub-commands</i>, such as <i>dh-exec-subst</i>, <i>dh-exec-filter</i>, <i>dh-exec-install</i> and <i>dh-exec-illiterate</i>, which are thin wrappers around the various dh-exec scripts, that make sure they only run those that need to be run.</p>
<p>And the lowest layer are the various scripts that do the actual work.</p>
<p>One can control which sub-commands to run, or if even more granularity is desired, one can limit which scripts shall be run, too. See below for the options!</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--with</b>=<i>command</i>[<b>,</b><i>command</i> ...]</dt> 
<dd>Replace the list of sub-commands to run the input through with a custom list (where entries are separated by whitespace or commas) that includes <i>dh-exec-filter</i> and <i>dh-exec-strip</i> at the start and end of the queue respectively. This option will always replace the existing list with whatever is specified. <p>This can be used to explicitly set which sub-commands to use.</p> <p>The list <b>must not</b> include the <i>dh-exec-</i> prefix.</p> <p>Defaults to <i>subst,install</i>.</p>  </dd> 
<dt><b>--without</b>=<i>command</i>[<b>,</b><i>command</i> ...]</dt> 
<dd>Inversely to the option above, this lists all the sub-commands which should not be used. The <i>dh-exec-filter</i> and <i>dh-exec-strip</i> subcommands cannot be removed using this option. Use the <b>--no-defaults</b> instead. <p>The list <b>must not</b> include the <i>dh-exec-</i> prefix.</p>  </dd> 
<dt><b>--with-scripts=</b><i>script</i>[<b>,</b><i>script</i> ...]</dt> 
<dd>Replace the list of scripts to run the input through with a custom list (where entries are separated by whitespace or commas). This option will always replace the existing list with whatever is specified. <p>This can be used to explicitly specify which scripts to use, limiting even beyond what the <b>--with</b> option is capable of.</p> <p>The list <b>must not</b> include the <i>dh-exec-</i> prefix.</p> <p>By default it is empty, meaning there is no filtering done, and whatever scripts the sub-commands find, will be run.</p>  </dd> 
<dt><b>--no-defaults</b></dt> 
<dd>Most packages require the sub-command list to start with <i>dh-exec-filter</i> and end with <i>dh-exec-strip</i> subcommands. If you really want to, use this option to remove both these sub-commands. <p>The <i>--without</i> option does not remove these two sub-commands.</p>  </dd> 
<dt><b>--no-act</b></dt> 
<dd>Do not really do anything, but print the pipeline that would have been run instead.  </dd> 
<dt><b>--list</b></dt> 
<dd>List the available sub-commands and scripts, grouped by sub-command.  </dd> 
<dt><b>--help</b>, <b>--version</b></dt> 
<dd>Display a short help or the package version, respectively.  </dd>
</dl> <h2>SUB-COMMANDS</h2>
<dl> 
<dt><b>dh-exec-subst</b></dt> 
<dd>Substitutes various variables (either from the environment, or from <i><a href="/docs/linux/man/1-dpkg-architecture/">dpkg-architecture</a></i>(1)).  </dd> 
<dt><b>dh-exec-filter</b></dt> 
<dd>Filters the input in various ways (architecture restrictions, build profiles, and so on).  </dd> 
<dt><b>dh-exec-install</b></dt> 
<dd>An extension to <i><a href="/docs/linux/man/1-dh_install/">dh_install</a></i>(1), that supports renaming files during the copy process, using a special syntax.  </dd> 
<dt><b>dh-exec-strip</b></dt> 
<dd>Removes unrequired lines such as comments or blank lines.  </dd>
</dl> <h2>ENVIRONMENT</h2>
<p><i>DH_EXEC_LIBDIR</i></p>
<p>The directory in which the wrapped sub-commands reside. Defaults to <i>/usr/lib/dh-exec/</i>.</p>

<p><i>DH_EXEC_SCRIPTDIR</i></p>
<p>The directory in which the scripts that do the heavy work live. Defaults to <i>/usr/share/dh-exec/</i>.</p>
 <h2>FILES</h2>
<p><i>$DH_EXEC_LIBDIR/dh-exec-*</i></p>
<p>The various sub-commands.</p>

<p><i>$DH_EXEC_SCRIPTDIR/dh-exec-*</i></p>
<p>The various scripts ran by the sub-commands.</p>
 <h2>SEE ALSO</h2>
<p><b>dh-exec-subst</b>(1), <b>dh-exec-filter</b>(1), <b>dh-exec-install</b>(1), <b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
