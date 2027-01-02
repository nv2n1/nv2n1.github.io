---
title: "xstow(1)"
name: "xstow"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xstow/"
description: "XStow, replacement for GNU Stow"
---

<p>XStow, replacement for GNU Stow</p> <h2>SYNOPSIS</h2>
<pre><code>xstow [OPTION ...] PACKAGE</code></pre><h2>DESCRIPTION</h2>
<p>XStow is a replacement of GNU Stow (<b>stow</b>) written in C++. It supports all features of Stow with some extensions.</p>
<p>XStow as GNU Stow, are programs for managing the installation of software packages, keeping them separate (/usr/local/stow/emacs vs. /usr/local/stow/perl, for example) while making them appear to be installed in the same place (/usr/local).</p> <h2>USAGE</h2>
<p>xstow [OPTION ...] PACKAGE</p>
<p>Install a package</p>

<pre>        xstow foobar
</pre>
<p>Uninstall package</p>

<pre>        xstow -D foobar
</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>-dl -debug-level</b> INT</dt> 
<dd>Set's the debug level. An unsigned integer is accepted. The default value is 0.</dd> 
<dt><b>-dm -debug-module</b> [ALL|ARG|MAIN|TREE|CPPDIR]</dt> 
<dd>Filter messages from a specific module.</dd> 
<dt><b>-h -help</b></dt> 
<dd>Shows a help screen.</dd> 
<dt><b>-V -Version</b></dt> 
<dd>Displays XStows version number and supported features.</dd> 
<dt><b>-n -no</b></dt> 
<dd>Do not actually make changes</dd> 
<dt><b>-c -conflicts</b></dt> 
<dd>Scan for conflicts, implies <b>-n</b>.</dd> 
<dt><b>-s -simulate</b></dt> 
<dd>Simulate installation. If this option is set permission problems will be ignored and <b>-verbose</b> will be set to 1.</dd> 
<dt><b>-d -dir</b> DIR</dt> 
<dd>Set stow dir to DIR. The default is the current directory.</dd> 
<dt><b>-t -target</b> DIR</dt> 
<dd>Set target to DIR. The default is the parent of the stow directory.</dd> 
<dt><b>-v -verbose</b> [0|1|2|3]</dt> 
<dd>Increase verboseness. Possible levels are 0,1,2 or 3. Simple setting <b>-v</b> or <b>-verbose</b> adds 1.</dd> 
<dt><b>-D -delete</b></dt> 
<dd>Unstow instead of stow. Deinstall the package.</dd> 
<dt><b>-R -restow</b></dt> 
<dd>The same like <b>-delete</b> followed by an reinstall.</dd> 
<dt><b>-ap -absolute-path</b></dt> 
<dd>Create symlinks with absolute path names. XStow can always handle packages which were installed with this option. Installing one package with absolute path names and one without is no problem. Only the creation of the symlinks will be affected by this option. This will cause that if one package is installed with this option and one without, some of the symlinks of the first package, when they have to be recreated will be recreated as relative ones. It is not good idea doing this, even XStow does not have any problems with it. <i>Warning:</i> Breaks compatibility with Stow!</dd> 
<dt><b>-tr -traversable</b> LINKS</dt> 
<dd>A list of links pointing to directories, that can be ignored. eg.: /usr/local/man is a link to /usr/local/share/man <i>Warning:</i> Breaks compatibility with Stow!</dd> 
<dt><b>-tkt -tr-keep-targets</b></dt> 
<dd>Add the list of traversable links also to the keep targets list. This prevents the targets of the links from being removed by XStow, which would cause that the traversable link becomes a dead link.</dd> 
<dt><b>-tre -tr-auto</b> PATTERN</dt> 
<dd>Automatically add links which target matches this pattern.</dd> 
<dt><b>-tre -tr-auto-regex</b> REGEX</dt> 
<dd>Automatically add links which target matches this pattern.</dd> 
<dt><b>-kd -keep-dirs</b> DIR</dt> 
<dd>A list of directories, that should not be removed when a package will be removed. <i>Warning:</i> Breaks compatibility with Stow!</dd> 
<dt><b>-i -ignore</b> PATTERN</dt> 
<dd>Ignore files that matches this pattern.</dd> 
<dt><b>-ire -ignore-regex</b> REGEX</dt> 
<dd>Ignore files that matches this expression.</dd> 
<dt><b>-ni -nignore</b> PATTERN</dt> 
<dd>Ignore everything except file and directories matching this expression. eg: &quot;systree/bintree systree/headertree&quot;. For using nignore support fnmatch and configration file support has to be enabled. For more details see <b>xstow.ini</b>(5).</dd> 
<dt><b>-cp -copy</b> PATTERN</dt> 
<dd>Copy files or directories that matching this pattern.</dd> 
<dt><b>-cre -copy-regex</b> REGEX</dt> 
<dd>Copy files or directories that matching this expression.</dd> 
<dt><b>-ifd -i-file-in-dir</b> DIR/FILE</dt> 
<dd>Ignore this file in this directory. (Relative to the package dir.)</dd> 
<dt><b>-cfd -c-file-in-dir</b> DIR/FILE</dt> 
<dd>Copy this file in this directory. (Relative to the package dir.)</dd> 
<dt><b>-sd -stow-dirs</b> DIR</dt> 
<dd>A list of other stow dirs, that xstow is allowed change</dd> 
<dt><b>-sda -sd-auto</b> PATTERN</dt> 
<dd>Automatically add directories to the list when matching this expression.</dd> 
<dt><b>-sde -sd-auto-regex</b> REGEX</dt> 
<dd>Automatically add directories to the list when matching this expression.</dd> 
<dt><b>-pd -protect-dirs</b> DIR</dt> 
<dd>A list of other dirs, that xstow is not allowed change</dd> 
<dt><b>-pda -pd-auto</b> PATTERN</dt> 
<dd>Automatically add directories to the list when matching this expression.</dd> 
<dt><b>-pde -pd-auto-regex</b> REGEX</dt> 
<dd>Automatically add directories to the list when matching this expression.</dd> 
<dt><b>-pdt -pd-targets</b> DIRS</dt> 
<dd>A list of dirs, xstow is allowed to change.</dd> 
<dt><b>-pta -pdt-add-traversable</b> DIRS</dt> 
<dd>Automatically add the targets of traversable links to the targets list.</dd> 
<dt><b>-f -force</b></dt> 
<dd>Skip conflicts if possible.</dd> 
<dt><b>-F file</b></dt> 
<dd>Read this configuration file too.</dd>
</dl> <h2>RETURN VALUES</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>On success.</dd> 
<dt><b>1</b></dt> 
<dd>On a missspelled call of xstow.</dd> 
<dt><b>2</b></dt> 
<dd>If an internal error occoured.</dd> 
<dt><b>3</b></dt> 
<dd>Installing the package failed of some reason. All the prechecking was ok, but the execution of the exec list failed.</dd> 
<dt><b>4</b></dt> 
<dd>Installing a package failed.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>Since the debugging of the command line parsing can be hard if the debugging level is set by the command line there are two evironment variables:</p>
<dl> 
<dt><b>XSTOW_DEBUG_LEVEL</b></dt> 
<dd>Same as the <b>-debug-level</b> option.</dd> 
<dt><b>XSTOW_DEBUG_MODULE</b></dt> 
<dd>Same as the <b>-debug-module</b> option. <p>Both values will be overwritten by the settings of the command line, after the command line was parsed.</p> </dd> 
<dt><b>XSTOW_USE_CURSES</b></dt> 
<dd>Same as the <b>-no-curses</b> option. <p>In later versions xstow tried detecting the terminal width and height, by default at the startup routine. Even if this value is only used by the help screen. The result was:</p>  <pre>    $ TERM=&quot;&quot; xstow 
    Error opening terminal: unknown.
    </pre> <p>The error message is reported by the ncurses lib. This can cause problems if you wan't start xstow as a cron job. Now xstow tries detecting the terminal width not in it's startup, but when the help screen is printed out. As an extra option you can set the environment variable <b>XSTOW_USE_CURSES</b>=&quot;0&quot; this will tell xstow not using curses anyway.</p> </dd>
</dl> <h2>COFIGURATION FILES</h2>
<p>The configuration file xstow.ini can be located in /etc and/or in the current stow directory. For possible settings and syntax of this file see <b>xstow.ini</b>(5)</p>
<p>In this manpage there are some detailed informations of some special settings of XStow too. Please read it!</p> <h2>EXAMPLES</h2> <h3>Common Usage</h3>
<p>As an example we install the ixlib library into the /usr/local/ tree.</p>

<pre>        tar xvfz ixlib-0.96.2.tar.gz
        cd ixlib-0.96.2
        ./configure
        make
</pre>
<p>So far, this was business as usual.</p>
<p><i>Note:</i> by default the configure script prepares the application for being installed into /usr/local/. Have a look at configure --help for more info.</p>
<p>Now installation is done by not installing ixlib directly into /usr/local/, we install it into /usr/local/stow/ixlib-0.96.2/.</p>

<pre>        make install prefix=/usr/local/stow/ixlib-0.96.2/
</pre>
<p>The last point is creating all necessare symlinks so that ixlib's include files can be found by the compiler in /usr/local/include. Therefore we are using xstow.</p>

<pre>        cd /usr/local/stow
        xstow ixlib-0.96.2
</pre>
<p>And all symlinks will be created.</p> <h3>Installing XStow by using XStow</h3>
<p>After calling the configure script and make, XStow is installed into the stow directory as I showed it in the upper example.</p>

<pre>        make install prefix=/usr/local/stow/xstow-0.1.0
</pre>
<p>Then you switch to the stow directory and call XStow</p>

<pre>        cd /usr/local/stow
        xstow-0.1.0/bin/xstow xstow-0.1.0
</pre>
<p>That is it.</p> <h2>COMPATIBLE</h2> <h3>Link Creation</h3>
<p>By default XStow is fully Stow compatible. The usage of some of the advanced features can cause that Stow cannot handle the tree any more.</p> <h3>Command Line Options</h3>
<p>XStow supports all command line options of Stow. Even it's format.</p>
<p>Eg.: 	xstow --verbose=2 foobar</p> <h2>BUGS</h2>
<p>There are some nitty gritty cases, but no known bugs.</p> <h2>WHY</h2>
<p>Stow requires Perl. But what's on systems where no Perl is available, or not yet installed? I tried compiling Stow with <b>perlcc</b>, but it failed.</p> <h2>AUTHORS</h2>
<p>XStow was written by Martin Oberzalek &lt;kingleo@gmx.at&gt;.</p> <h2>COPYING</h2>
<p>XStow a replacement of GNU Stow written in C++.</p>
<p>Copyright (C) 2002-2021 by Martin Oberzalek &lt;kingleo@gmx.at&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p> <h2>SEE ALSO</h2>
<p><b>xstow.ini</b>(5) <b>merge-info</b>(1) <b>stow</b>(1)</p>
<p>GNU Stow has an excelent documentation. Have a look at the manual. http://www.gnu.org/software/stow/</p>
