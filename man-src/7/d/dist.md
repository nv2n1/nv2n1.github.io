---
title: "dist(7)"
name: "dist"
section: "7"
letter: "d"
url: "/docs/linux/man/7-dist/"
description: "dist – introduction to dist"
---

<p>dist – introduction to dist</p> <h2>DESCRIPTION</h2>
<p>The <i>dist</i> package is a set of tools meant to ease the construction and maintenance of portable software. There are four distinct parts in <i>dist</i>, and it is also meant to be used with two external products, which are publicly available: <i>mailagent</i> and <i>patch</i>.</p>
<p>The first component is the <i>Configure</i> script generator, which is a portability tool. It is automatically build up by <i>metaconfig</i> from your sources and a set of units. Ideally, the end-user receiving your source code will simply have to read your README file, run the <i>Configure</i> script (which is self-documented), and then run <i>make</i>. Your package should then build cleanly on every UNIX platform.</p>
<p>The second component is the <i>Makefile.SH</i> generator, which is a generic configured Makefile, reusing some of the information figured out by <i>Configure.</i> Although you may write your own Makefile and then use <i>makeSH</i> to transform it into a <i>Makefile.SH</i>, it is better to write a generic <i>Jmakefile</i> description, which does not rely on a particular position within the source tree, and then use <i>jmake</i> to recursively build your Makefiles.</p>
<p>The third component is the package generator, which is used when it's time to build up the shell archives used to distribute your program. Although you may use your own archiving mechanism, the one included here knows about RCS files and will properly check out the lattest revisions, leaving your working files alone. The <i>makedist</i> program will also perform Copyright expansion, an useful feature when you share source files among more than one program, placed under distinct Copyright information.</p>
<p>The fourth and latest component is the patch generator, used to make updates of your sources, which can later be applied on the original distribution by using the <i>patch</i> program.</p>
<p>Before using any of the <i>dist</i> programs, you should probably identify your package by running the <i>packinit</i> program, which will create a <i>.package</i> file in the top-level directory of your package.</p> <h2>COMMANDS</h2>
<p>The <i>dist</i> package implements the following commands (those tagged as <i>library</i> commands are to be found in the dist library and should not be made publicly available in everyone's path):</p>
<dl> 
<dt>bindex</dt> 
<dd>builds the <i>Index</i> file (library).</dd> 
<dt>jmake</dt> 
<dd>a Makefile.SH generator.</dd> 
<dt>jmkmf</dt> 
<dd>bootstraps top-level Makefile.SH file.</dd> 
<dt>kitpost</dt> 
<dd>posts distribution kits made by <i>makedist</i>.</dd> 
<dt>kitsend</dt> 
<dd>sends distribution kits made by <i>makedist</i>.</dd> 
<dt>makeSH</dt> 
<dd>wraps existing scripts into a .SH file.</dd> 
<dt>makedist</dt> 
<dd>builds up distribution kits.</dd> 
<dt>makegloss</dt> 
<dd>builds the <i>Glossary</i> file (library).</dd> 
<dt>manicheck</dt> 
<dd>checks MANIFEST.new accuracy</dd> 
<dt>manifake</dt> 
<dd>makes MANIFEST.new out of an existing MANIFEST.</dd> 
<dt>manilist</dt> 
<dd>builds MANIFEST.new reports.</dd> 
<dt>metaconfig</dt> 
<dd>a Configure script generator.</dd> 
<dt>metalint</dt> 
<dd>a metaconfig unit consistency checker.</dd> 
<dt>metaxref</dt> 
<dd>a metaconfig cross-reference builder.</dd> 
<dt>packinit</dt> 
<dd>initializes a package (creates a .package file).</dd> 
<dt>pat</dt> 
<dd>main patch generator.</dd> 
<dt>patbase</dt> 
<dd>resets patch base to current version.</dd> 
<dt>patcil</dt> 
<dd>checks new version in.</dd> 
<dt>patclean</dt> 
<dd>remove working version of up-to-date files.</dd> 
<dt>patcol</dt> 
<dd>checks file out.</dd> 
<dt>patdiff</dt> 
<dd>builds (contextual) diffs for the patch.</dd> 
<dt>patftp</dt> 
<dd>copies patches to public ftp directory.</dd> 
<dt>patindex</dt> 
<dd>builds a patch index.</dd> 
<dt>patlog</dt> 
<dd>handles ChangeLog file updates.</dd> 
<dt>patmake</dt> 
<dd>puts diffs together into a patch.</dd> 
<dt>patnotify</dt> 
<dd>notifies users that new patches have been released.</dd> 
<dt>patpost</dt> 
<dd>posts patch to some newsgroup.</dd> 
<dt>patsend</dt> 
<dd>mails patch to some people.</dd> 
<dt>patsnap</dt> 
<dd>builds a release snapshot with files and RCS revisions.</dd>
</dl> <h2>PROFILE</h2>
<p>Commands having a set of meaningful options (other than <b>-h</b> or <b>-V</b>) can also take arguments from the <i>~/.dist_profile</i> file, or whatever file the <i>DIST</i> environment variable points to. Each line of the file is in the format:</p>

<pre>profile-component: <i>value</i>

</pre><p>with shell-style comments (#) allowed provided they start the line.</p><p>Each command looks for a profile component entry matching its name and loads the <i>value</i> as if it were arguments specified on the command line. Those arguments precede any other argument specified manually, in case order is meaningful.</p>
<p>Some commands may also be configured from within the profile, by setting a specific <i>variable</i> attached to the command by a profile entry looking like this:</p>

<pre>cmdname-<i>variable</i>: <i>value</i>

</pre><p>For instance, assuming the variable <i>c-files</i> is recognized by the <i>metaconfig</i> program, its default value could be overwritten by this profile entry:</p>
<pre>metaconfig-c-files: <i>suitable value</i>

</pre><p>Only the first '-' after the command name is part of the syntax, the other one used in the variable name is pure convention. Please refer to the manual page of each command for a list of valid profile variables which may be set.</p><h2>FILES</h2>
<dl> 
<dt>.MT</dt> 
<dd>Temporary directory created by <i>metaconfig</i> and friends.</dd> 
<dt>.newer</dt> 
<dd>A list of files newer than <i>patchlevel.h</i>, used by the patching tools.</dd> 
<dt>.package</dt> 
<dd>Main configuration file used by most of the dist tools to make them smart.</dd> 
<dt>ChangeLog</dt> 
<dd>The file where changes are recorded. Its name may be configured by running <i>packinit</i>, but this is the default &quot;generic&quot; name under which it is referred to within the documentation.</dd> 
<dt>Configure</dt> 
<dd>The generated configuration script.</dd> 
<dt>Glossary</dt> 
<dd>A list of all the known portability symbols known by <i>metaconfig</i>. This file is located in the dist library directory.</dd> 
<dt>I.fui</dt> 
<dd>Cross-reference file generated by <i>metaxref</i>, sorted by file, unit, item.</dd> 
<dt>I.uif</dt> 
<dd>Cross-reference file generated by <i>metaxref</i>, sorted by unit, item, file.</dd> 
<dt>Index</dt> 
<dd>A list of all the rules known by <i>jmake</i>. This file is located in the dist library directory.</dd> 
<dt>Jmakefile</dt> 
<dd>Generic makefile description used by <i>jmake</i>.</dd> 
<dt>MANIFEST</dt> 
<dd>List of all the files to be included in the distribution. Usually a copy (not a link) of MANIFEST.new.</dd> 
<dt>MANIFEST.new</dt> 
<dd>List of all the files to be taken into account by the dist tools.</dd> 
<dt>Makefile.SH</dt> 
<dd>The generated configured makefile (via Jmakefile) or hand-generated Makefile making use of known metaconfig symbols.</dd> 
<dt>Obsolete</dt> 
<dd>A list of obsolete symbol used and their new equivalents.</dd> 
<dt>RCS</dt> 
<dd>Directory where RCS files are stored.</dd> 
<dt>README</dt> 
<dd>Main file explaining how to build your package.</dd> 
<dt>U</dt> 
<dd>Private unit directory.</dd> 
<dt>Wanted</dt> 
<dd>File used by <i>metaconfig</i>, listing all the symbols used by the sources.</dd> 
<dt>bugs</dt> 
<dd>Directory where patches are stored.</dd> 
<dt>check.extra</dt> 
<dd>Extra files present in MANIFEST.new, generated by <i>manicheck</i>.</dd> 
<dt>check.want</dt> 
<dd>Missing files from MANIFEST.new, generated by <i>manicheck</i>.</dd> 
<dt>config_h.SH</dt> 
<dd>Generated config.h template.</dd> 
<dt>confmagic.h</dt> 
<dd>Magic symbol remapping, activated via metaconfig's <b>-M</b> option.</dd> 
<dt>hints</dt> 
<dd>This directory lists all the configuration hints for your package.</dd> 
<dt>patchlevel.h</dt> 
<dd>File recording your package patch level, should not be part of MANIFEST.new, but may be listed in MANIFEST, at your discretion.</dd> 
<dt>users</dt> 
<dd>File recording the users of your package, generated by mailagent's <i>package</i> command (see the MailAuthor.U unit and mailagent 3.0).</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>The following environment variable is paid attention to:</p>
<dl> 
<dt>DIST</dt> 
<dd>Location of the dist profile, defaults to ~/.dist_profile. This variable is subject to ~name substitution, even if your shell does not support it.</dd>
</dl> <h2>AUTHORS</h2>
<p>By chronological order:</p>
<p>Larry Wall &lt;lwall@netlabs.com&gt; (dist 2.0 in 1988) <br/> Harlan Stenn &lt;harlan@mumps.pfcs.com&gt; (worked on dist 3.0 1990-1992) <br/> Raphael Manfredi &lt;Raphael.Manfredi@pobox.com&gt; (dist 3.0 and integration 1991-1995)</p>
<p>Please look at the <i>Credits</i> file in the distribution source tree for a list of all the known contributors.</p> <h2>SEE ALSO</h2>
<p>jmake(1), metaconfig(1), pat(1).</p>
