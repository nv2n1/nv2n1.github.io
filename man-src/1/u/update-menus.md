---
title: "update-menus(1)"
name: "update-menus"
section: "1"
letter: "u"
url: "/docs/linux/man/1-update-menus/"
description: "update-menus – generate Debian menu system"
---

<p>update-menus – generate Debian menu system</p> <h2>SYNOPSIS</h2>
<pre><code>update-menus [-v] [-d] [-h|--help] [--version] [--menufilesdir &lt;dir&gt;] [--menumethod &lt;method&gt;] [--nodefaultdirs] [--stdout]</code></pre><h2>DESCRIPTION</h2>
<p>Before the advent of <i>update-menus</i>, when the system administrators installed a package onto a Debian system, they would need to edit various window manager configuration files to make the new program show up on, for example, fvwm's menus. The menus could easily become out of sync with what programs were actually available, with some menu items that didn't work, and other programs that lacked a menu entry. <i>update-menus</i> and Debian's menu package aim to solve this problem.</p>
<p><i>update-menus</i> automatically generates menus of installed programs for window managers and other menu programs. It should be run whenever a <b>menufile</b>(5) or menu-method file is changed. <i>update-menus</i> will be run automatically when Debian packages that contain menu files are installed on or removed from the system.</p>
<p><i>update-menus</i> uses the package-supplied menu entry files (in /usr/share/menu) for its information about the menus (but this can be overruled by the system administrator/user; see below). If a menu entry file is executable, <i>update-menus</i> executes the menu entry file, and uses its stdout to generate the menu database.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-v</dt> 
<dd>Verbose output. Shows all arguments to the /etc/menu-methods programs.</dd> 
<dt>-d</dt> 
<dd>Debug output. Generates loads of unintelligible output.</dd> 
<dt>-h, --help</dt> 
<dd>Display usage help and exit.</dd> 
<dt>--menufilesdir &lt;dir&gt;</dt> 
<dd>Adds directory &lt;dir&gt; to the list of directories to search for menu files in.</dd> 
<dt>--menumethod &lt;method&gt;</dt> 
<dd>Process only the menu method &lt;method&gt; instead of all the menu methods found.</dd> 
<dt>--nodefaultdirs</dt> 
<dd>Disables the search of menu entries in system menu directories.</dd> 
<dt>--nodpkgcheck</dt> 
<dd>Do not discard menu entries for packages that are not installed according to <i>dpkg</i>.</dd> 
<dt>--remove</dt> 
<dd>Remove the menus by calling the menu-methods with <b>--remove</b>.</dd> 
<dt>--stdout</dt> 
<dd>Output the menu list in a format suitable as input for <i>install-menu</i> or a menu method file.</dd> 
<dt>--version</dt> 
<dd>Output version information and exit.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>There are several ways to tune the operation of update-menus:</p>
<p><i>per menu entry, in /etc/menu/$package</i></p>
<p>In these directories the system administrator or user can override the default menu files (If a file /etc/menu/$package exists, then the corresponding /usr/share/menu/$package file isn't read any more). Users who want to override the system wide defaults put their files in ~/.menu. See also <b>menufile</b>(5)</p><p><i>per window-manager in /etc/menu-methods/$wm</i></p><p>In these configuration files, one can tune generated system.${wm}rc files for each individual window manager. For example, one can specify that the wm should ignore any icons that the packages may supply, or set the default wrapper for text-only applications (usually, an xterm is started to run a text-only application like vi). Users who want to override the system wide defaults put their files in ~/.menu-methods. For more info, see /usr/share/doc/menu/html.</p><p><i>globally, in /etc/menu-methods/translate_menus</i></p><p>This file contains translations that will be performed for all menu entries and all window managers. You can specify things like: `All sections that start with &quot;Games&quot; should be mapped to &quot;Applications/Games&quot;', or `menuentry &quot;gnuplot&quot; should have a title of &quot;GnuTeken&quot;'. Look at the default /etc/menu-methods/translate_menus for an example. Users who want to override the system default translate file, put one in ~/.menu-methods/translate_menus. <b>Note</b>: This should not be used for a full translation of the menu. Use po files as explained in the source package.</p><p><i>error report configuring, in /etc/menu-methods/menu.config</i></p><p>This file contains general information for the overall behaviour of update-menus. At the moment you can only configure how verbose the output of update-menus is, and where it sends the output. The amount of information is specified by `verbosity=VAL'. Use VAL=quiet to stop update-menu from reporting anything but the most important errors, VAL=normal, VAL=verbose, VAL=debug for progressively more output.</p><p>To specify where the output should go, use `method=stdout', `method=stderr', or `method=syslog facility priority'. `Facility' is one of auth, authpriv, authcron, authdaemon, authkern, authlocal0, authlocal1, authlocal2, authlocal3, authlocal4, authlocal5, authlocal6, authlocal7, authlpr, authmail, authnews, authsyslog, authuser, authuucp. `priority' is one of emerg, alert, crit, err, warning, notice, info, debug.</p>
 <h2>FILES</h2>
<p>Menu files: (Earlier listed directories override those listed later.)</p>
<p><i>~/.menu/*</i></p><p>Menu files added by the user. (Isn't read if root runs update-menus)</p><p><i>/etc/menu/*</i></p><p>Menu files added by the system administrator.</p><p><i>/usr/lib/menu/*</i></p><p>Architecture-dependant menu files provided by other Debian packages.</p><p><i>/usr/share/menu/*</i></p><p>Architecture-independant menu files provided by other Debian packages.</p><p><i>/usr/share/menu/default/*</i></p><p>Menu files provided by the menu package.</p><p>Menu methods:</p><p><i>/etc/menu-methods/</i></p><p>Executable configuration files that are added by window managers and other menu programs, these files are run by <i>update-menus</i> to generate menus for the different programs. Also in this directory is the translate_menus file, used for local configuration of the shape of the menu trees.</p> <p><i>~/.menu-methods/</i></p><p>For users to override the system-defaults of /etc/menu-methods. If this directory exists, no files in /etc/menu-methods are read any more.</p> <h2>DISTRIBUTION</h2>
<p>Distribution is subject to the GNU General Public License.</p> <h2>BUGS</h2>
<p><i>update-menus</i> may not work properly when run by a normal user, to generate menus for that user. This is usually because the window manager doesn't expect the system.${wm}rc files in the directory (usually ~/.${wm}, configurable in /etc/menu-methods). If you see such a thing, and you find a solution, please mail &lt;menu@packages.debian.org&gt;. It should work OK for fvwm and fvwm2: I usually test the package first as an ordinary user.</p> <h2>AUTHORS</h2>
<p>Joost Witteveen &lt;joostje@debian.org&gt;, original idea by Lars Wirzenius &lt;liw@iki.fi&gt;. Now maintained by Bill Allombert &lt;ballombe@debian.org&gt;.</p> <h2>THANKS</h2>
<p>To Joey Hess, for a lot of good ideas and pre-release testing, and to Tom Lees for a update-menus in pure C (of which I only used one function, but that's life).</p>
<p>Man page by Joey Hess, &lt;joeyh@debian.org&gt;</p> <h2>SEE ALSO</h2>
<p><b>menufile</b>(5), <b>/usr/share/doc/menu/html</b></p>
