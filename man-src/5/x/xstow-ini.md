---
title: "xstow.ini(5)"
name: "xstow-ini"
section: "5"
letter: "x"
url: "/docs/linux/man/5-xstow-ini/"
description: "xstow.ini, config file for XStow"
---

<p>xstow.ini, config file for XStow</p> <h2>CONTENT</h2>
<p>The xstow.ini file contains some static informations about your system. It's possible setting most necessary values by setting the required command line option, but in some cases this won't make sense if you are using xstow quite often.</p> <h2>SYNTAX</h2>
<p>The syntax of the configuration file is simple. It's the same as it is used by KDE and GNOME.</p>
<p>The data is splitted into keys values and sections. The '#' sign marks a comment. Here is an example:</p>

<pre>        [traverse-links]
        keep-targets = true
        link = /usr/tmp  # comment
</pre>
<dl> 
<dt><b>[traverse-links]</b></dt> 
<dd>is a section with the name &quot;traverse-links&quot;</dd> 
<dt><b>keep-targets = true</b></dt> 
<dd>is a key - value pair, where 'keep-targets' is the key and 'true' is the value.</dd>
</dl> <h2>PROCESSING</h2>
<p>XStow processes the config files one after another. Static configuration options like the <b>[debug]</b>=&gt;<b>module</b> option can be overwritten by the next config file. List keys like <b>[traverse-links]</b>=&gt;<b>link</b> will be appended to the list.</p>
<p>If you wan't more informations about the current stow setup call XStow like this:</p>

<pre>        xstow -s -dl 1 dummy-package | less
</pre>
<p>For getting information about which config files were processed you will have to set some environment values (see <b>xstow</b>(1) for details). Eg.:</p>

<pre>        XSTOW_DEBUG_LEVEL=1 xstow -s -dl 1 dummy-package | less
</pre> <h2>DESCRIPTION</h2> <h3>SECTION traverse-links</h3>
<p>In this section a number of links are listed, which xstow will identify as links that are not part of an xstow managed package. Eg.: For conforming to the FHS it is common setting a link from /usr/share/man to /usr/man. This will cause old applications installing theire manpages in /usr/share/man, rather than in /usr/man.</p>
<p>But xstow is paranoid and believes that the link contains to something else and it is not allowed writing data into the directory the link points to.</p>
<p>The simple solution is telling xstow which links should be handled as normal directories. These links can be listed in this section.</p>
<dl> 
<dt><b>link</b> = LINK</dt> 
<dd>The value of this key must contain an absolute path to the link that should be handled as a normal directory. The link itself can be an absolute, or relativ link. It is allowed that there are more than one <b>link</b> keys in this section.</dd> 
<dt><b>keep-targets</b> = BOOL</dt> 
<dd>Allowed values are 'true' and '1' (incasesensitive). Anything else will be interpreted as false. If keep-targets is set to true the target of the links in this section will automatically added to the <b>keep-dirs</b> section. This avoids that these targets will be removed and the links will become dead links.</dd> 
<dt><b>add-if-target</b> = PATTERN</dt> 
<dd>Automatic add all links which targets match the pattern to the link list. XStow will use this as the last chance for solving dependencies. Only if all other tests failed the application will try appling this test. This means that it is no problem setting <b>[links]</b>=&gt;<b>absolute-links</b> to true and using a pattern like /* here. If <b>keep-targets</b> is set to true the applied links will added to the <b>keep-dirs</b> list too.</dd> 
<dt><b>add-if-target-regex</b> = REGEX</dt> 
<dd>Does the same as <b>add-if-target</b>, but support regular expressions. XStow will always try matching the regular expressions before the normal shell patterns, cause a regex can be much more exact than a shell pattern.</dd>
</dl> <h3>SECTION keep-dirs</h3>
<p>In this section directories are listed that should not be remove. When xstow removes a package and a directory becomes emty the directory will be removed too.</p>
<dl> 
<dt><b>dir</b> = DIR</dt> 
<dd>The value of this key must contain an absolute path to the directory that should be kept. It is allowed that there are more than one <b>dir</b> keys in this section. <b>The value should not end with a '/'!!</b></dd>
</dl> <h3>SECTION matches</h3>
<p>XStow will try matching this pattern to all file names that were found in packages. Only the file names. So you do not have to care about the slashes.</p>
<dl> 
<dt><b>ignore</b> = PATTERN</dt> 
<dd>Ignore files matching this pattern. It is allowed that there are more than one <b>ignore</b> keys in this section.</dd> 
<dt><b>ignore-regex</b> = REGEX</dt> 
<dd>Does the same as <b>ignore</b>, but support regular expressions. XStow will always try matching the regular expressions before the normal shell patterns, cause a regex can be much more exact than a shell pattern.</dd> 
<dt><b>copy</b> = PATTERN</dt> 
<dd>Copy files or directories matching this pattern instead of linking it. This makes sense in case of some global files that will be used by more than one package and will be updated in the course of the installation process. Files that were installed this way won't be removed in case of unstowing a package, since XStow can not handle package dependencies and does not know if any other package requires the file. If a directory matches this expression the content of the directory will be copied recoursively. This can be useful in case of some /etc files, installed by the installation process. It is allowed that there are more than one <b>copy</b> keys in this section.</dd> 
<dt><b>copy-regex</b> = REGEX</dt> 
<dd>Does the same as <b>copy</b>, but support regular expressions. XStow will always try matching the regular expressions before the normal shell patterns, cause a regex can be much more exact than a shell pattern.</dd> 
<dt><b>nignore</b> = NIGNORE_RULE</dt> 
<dd>Ignore everything except file and directories matching this expression. eg: &quot;systree/bintree&quot;. For using nignore support fnmatch and configration file support has to be enabled. A rule (eg.: &quot;systree/headertree&quot; ) has a set of subrules (eg.: &quot;systree&quot; and &quot;headertree&quot; ). These subrules are defined in a separate section which is named as the subrule. Eg, the subrule for &quot;systree&quot;:  <pre>        [systree]
        dir       = /usr
        dir       = /usr/local
        follow    = false
    </pre> <p>There is an example config file &quot;nignore.ini&quot; in the doc directory of this package.</p> </dd>
</dl> <h3>SECTION NIGNORE-SUB-RULE</h3>
<p>Description of a nignore subrule. This section is called like the nignore subrule, eg: &quot;systree&quot;.</p>
<dl> 
<dt><b>dir</b> = DIR</dt> 
<dd>Directories where a file of the package should be installed. You can use shell pattern's too (eg.: &quot;/man/man*&quot;), but use this feature only if this subrule is the last one in an nignore rule.</dd> 
<dt><b>follow</b> = BOOL</dt> 
<dd>Follow subdirs.</dd>
</dl> <h3>SECTION stow-dirs</h3>
<dl> 
<dt><b>dir</b> = DIR</dt> 
<dd>The value of this key must contain an absolute path to the directory that can be handled as it would be part of the own stow directory. This means xstow is allowed to make changes in packages that are related to this directory. It is allowed that there are more than one <b>dir</b> keys in this section. <b>The value should not end with a '/'!!</b></dd> 
<dt><b>auto-add-dirs</b> = PATTERN</dt> 
<dd>Automatically add a directory if it matches this pattern. In Stow directories, which were detected with this pattern, never will be searched for configuration files. It is allowed that there are more than one <b>auto-add-dirs</b> keys in this section.</dd> 
<dt><b>auto-add-dirs-regex</b> = REGEX</dt> 
<dd>Does the same as <b>auto-add-dirs</b>, but support regular expressions. XStow will always try matching the regular expressions before the normal shell patterns, cause a regex can be much more exact than a shell pattern.</dd>
</dl> <h3>SECTION protect-dirs</h3>
<p>The goal of this section is limiting the access within a legal target directory. Eg.: If your stow directory is '/stow' and you installing packages this way:</p>

<pre>        make install DESTDIR=/stow/package_name
</pre>
<p>But the 'prefix' is set to '/usr/local'. In this case target directory will be '/', but the real target directory of package will be '/usr/local'. The following keys withing this section allowing to restrict the installation access within the valid target directory.</p>
<dl> 
<dt><b>dir</b> = DIR</dt> 
<dd>The value of this key must contain an absolute path to the directory that has not be changed. XStow is not allowed installing a package there and withing the subdirectories, and will report an error, if it would. It is allowed that there are more than one <b>dir</b> keys in this section. <b>The value should not end with a '/'!!</b></dd> 
<dt><b>auto-add-dirs</b> = PATTERN</dt> 
<dd>Automatically add a directory if it matches this pattern. It is allowed that there are more than one <b>auto-add-dirs</b> keys in this section.</dd> 
<dt><b>auto-add-dirs-regex</b> = REGEX</dt> 
<dd>Does the same as <b>auto-add-dirs</b>, but support regular expressions. XStow will always try matching the regular expressions before the normal shell patterns, cause a regex can be much more exact than a shell pattern.</dd> 
<dt><b>target</b> = DIR</dt> 
<dd>The value of this key must contain an absolute path to the directory that is allowed to be changed. If this value is set, XStow will report an error if it would touch any other, or upper directory within the tree. It is allowed that there are more than one <b>target</b> keys in this section. <b>The value should not end with a '/'!!</b></dd> 
<dt><b>target-add-traversable-links</b> = BOOL</dt> 
<dd>Automatically add the targets of traversable links to the targets list. This can be useful if you do not add manually all possible targets of traversable links to the target list. By default this value is set to false.</dd>
</dl>
<p>If your stow directory is '/stow' and all packages should be installed in '/usr/local/' such a config file will make sense:</p>

<pre>        [traverse-links]
        link = /usr/local/etc
        [protect-dirs]
        target = /usr/local
        target-add-traversable-links = true
</pre>
<p>XStow will report an error if it would install a package outside of '/usr/local'</p> <h3>SECTION debug</h3>
<p>These values will be ignored if one of these values is set by command line option.</p>
<dl> 
<dt><b>module</b> = MODULE</dt> 
<dd>Set the default debug module.</dd> 
<dt><b>level</b> = INTEGER</dt> 
<dd>Set the debug level.</dd>
</dl> <h3>SECTION config-files</h3>
<dl> 
<dt><b>in-home</b> = BOOL</dt> 
<dd>Search in home directory for a config file named &quot;xstow.ini&quot; or &quot;.xstow.ini&quot;. Only in the home directory will be searched for hidden files.</dd> 
<dt><b>in-stow-dir</b> = BOOL</dt> 
<dd>Search in current stow directory for a config file</dd> 
<dt><b>in-other-stow-dirs</b> = BOOL</dt> 
<dd>Search in other public stow directories for config files.</dd> 
<dt><b>file</b> = FILE</dt> 
<dd>Read this config file too. <p>It is allowed that there are more than one <b>file</b> keys in this section.</p> </dd>
</dl> <h3>SECTION links</h3>
<dl> 
<dt><b>absolute-paths</b> = BOOL</dt> 
<dd>Create links with absolute path names.</dd>
</dl> <h3>SECTION exec</h3>
<p>If a package comes with some GNU info files, <b>install-info</b> creates an index directory named 'dir' in STOWDIR/PACKAGE/share/info. If this is the first package with an info index file this won't be a problem.</p>
<p>If a second package creates another 'dir' file in the packages info directory, this file will not contain the informations from the first package too and xstow will report a problem unless you use the <b>ignore</b> or <b>copy</b> option.</p>
<p>But using the <b>copy</b> option is not a solution since the content of each of the files is incomplete. You can use the <b>ignore</b> option and run <b>mkinfodir</b> in the /usr/local/info directory after installing the package with xstow. (Such a script is available on various distributions.)</p>
<p>The other solution is running a program that merges the old and the new 'dir' file. This section provides a hook, that allows executing such tools if a file or directory matches a condition.</p>
<p>XStow shippes a programm called <b>merge-info</b>(1) that can be used this way.</p>
<p>There can be more than one <b>exec</b> Section within an ini file!</p>
<dl> 
<dt><b>match</b> = PATTERN</dt> 
 
<dt><b>exec</b> = COMMAND</dt> 
<dd>Executes the command if a file matches the <b>match</b> expression. %t is replaces by the target file and %s is replaced by the source file.</dd> 
<dt><b>exec-unstow</b> = COMMAND</dt> 
<dd>Executes the command if a file matches the <b>match</b> expression and a packages is unstowed. If <b>exec-unstow</b> is not set and a package will be unstowed, nothing will be executed. %t is replaces by the target file and %s is replaced by the source file.</dd>
</dl> <h2>EXAMPLE xstow.ini</h2> <h3>EXAMPLE 1</h3>
<p>Here is an example xstow.ini which is common for a system where xstow is managing the /usr/local tree.</p>

<pre>        [traverse-links]
        keep-targets = true 
        link = /usr/local/tmp
        link = /usr/local/var
        link = /usr/local/man
        link = /usr/local/doc
        link = /usr/local/info
        [keep-dirs]
        dir = /usr/local/bin
        dir = /usr/local/sbin
        dir = /usr/local/lib
        dir = /usr/local/include
        [matches]
        ignore = *~ 
        ignore = core
        ignore = core.*
        ignore = CVS
        [exec]
        match = dir # GNU info index file
        exec = merge-info %t %s -o %t
        exec-unstow = merge-info -u %t %s -o %t
        [stow-dirs]
        dir = /usr/local/stow
        dir = /usr/local/stow2
</pre> <h3>EXAMPLE 2</h3>
<p>This is an example xstow.ini for a system where xstow is managing the '/usr/local' tree, but the stow directory is '/stow'.</p>

<pre>        [matches]
        ignore = *~
        ignore = CVS
        ignore = core*
        [stow-dirs]
        dir = /stow
        [protect-dirs]
        target = /usr/local
</pre> <h2>SEE ALSO</h2>
<p><b>xstow</b>(1) <b>merge-info</b>(1) xstow.ini file.</p>
