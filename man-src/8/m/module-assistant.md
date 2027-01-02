---
title: "module-assistant(8)"
name: "module-assistant"
section: "8"
letter: "m"
url: "/docs/linux/man/8-module-assistant/"
description: "module-assistant – manage kernel modules packages"
---

<p>module-assistant – manage kernel modules packages</p> <h2>SYNOPSIS</h2>
<p>module-assistant [ -fihnqstv ] [ -k source/headers directory ] [ -l kernel versions ] { update | search | prepare | auto-install | list | list-available | list-installed | auto-unpacked | get | unpack | build | install | clean | purge | fakesource } [ pkg ... ]</p><p>m-a ...</p><h2>DESCRIPTION</h2>
<p><b>module-assistant</b> is the command-line tool for handling module-source packages that have been prepared for the Debian distribution. It helps users to build and install module package(s) easily for one or more custom kernels.</p>
<p>Unless the <b>-h</b>, or <b>--help</b> option is given, one of the commands below should be present to invoke a function explicitly. If no (or no valid) command is specified and the dialog tool is available, a simple graphical user interface will pop up and guide you trough the available functionality.</p>
<p>NOTE: don't even think about using some random linux-source-x.y.z package contents (or linux-x.y.z tarball from the Internet) to specify the kernel source for your currently running kernel. <b>Don't!</b> Those source is not exactly what have been used to build the running kernel and its configuration most likely does not match yours. You need the configured kernel source directory or at least the derived linux-headers-... package containing the kernel configuration for the exact kernel version (complete version string). If you do not understand anything of the above, run &quot;m-a prepare&quot; and/or look at the description and contents of some linux-headers-... package. Please run the <b>module-assistant prepare</b> command once before you do anything else.</p>
<p>For some packages, linux-headers (reduced source) is not enough. You will have the choice to run a completely customized kernel, or to recreate the source that have been used to build the current one. The <b>fakesource</b> function may be useful, see below.</p>
<p>In order to configure a kernel source properly, you need to make sure that the file version.h is generated. To get it, configure the options as usual (<b>make menuconfig</b> etc.) and run <b>make dep</b> (for kernel 2.4.x) or <b>make</b> <b>prepare</b> (for newer ones).</p> <h2>COMMANDS</h2>
<p>Most commands require a specification of the package names that they should be applied on. <b>pkg</b> can be a single word (package name) or multiple names. The word <b>all</b> will be expanded to the list of all available packages, the word <b>alli</b> to the list of currently installed (source) packages and the word <b>allu</b> will be expanded to the list of packages that seem to be installed and unpacked in the base source directory. If a source package with the given name is not available, <b>module-assistant</b> (abbreviated: <b>m-a</b>) will extend the package name with the popular suffixes like -kernel, -driver, -module, -source and combinations of them.</p>
<p>Multiple commands can be specified in one invocation, eg. &quot;<b>m-a clean,get,build arla cdfs</b>&quot; is the short way to write &quot;module-assistant clean arla-modules-source ; module-assistant clean cdfs-src ; module-assistant get arla-modules-source cdfs-src ; module-assistant build arla-modules-source cdfs-src&quot; (or similar).</p>
<p>If you do not like the dialog/whiptail GUI, feel free to use the <b>-t</b> switch to disable it.</p>
<dl> 
<dt><b>update</b></dt> 
<dd>update is used to resynchronize the version index files from their sources. This happens with helper scripts provided by the packages. <b>module-assistant</b> has a default built-in list of the packages that it should look for but other packages can be registered by <b>module-assistant</b> if the maintainer adds the helper script.</dd> 
<dt><b>prepare</b></dt> 
<dd>Tries to determine the name of the required linux-headers package (either the one matching the currently running kernel or for the versions specified with <b>-l</b>), installs it if needed and creates the /usr/src/linux symlink if needed. Also installs the build-essential package to ensure that a sane compiler environment is established.</dd> 
<dt><b>fakesource</b></dt> 
<dd>Experimental function which tries to determine the name of the required/compatible linux-source package, installs it, modifies the Makefile to look like the original source and runs configuration routines as needed. Warning: DO NOT RELY ON THE RESULTING SOURCE. It may be very different from the original version.</dd> 
<dt><b>list | list-available | la</b></dt> 
<dd>list-available (abbreviated with la) presents a list of details about specified packages, including installed version, installable versions and recently built binary packages. If the package names are omitted, shows all known packages. With <b>-v</b>, prints long package paths.</dd> 
<dt><b>list-installed | li</b></dt> 
<dd>Synonym to list alli. Acts like list-available but limits the list to the installed source packages.</dd> 
<dt><b>search</b></dt> 
<dd>Synonym to list -s. Looks for locally compiled packages first and (if none found) searches for alternative installation candidates with apt-cache.</dd> 
<dt><b>get</b></dt> 
<dd>get followed by the package list installs the package source, downloading source packages when needed.</dd> 
<dt><b>unpack</b></dt> 
<dd>unpack is followed by one or more previously-installed source packages that should be extracted from their source tarballs into build directories.</dd> 
<dt><b>build</b></dt> 
<dd>build is followed by one or more source packages that should be built. It chooses the kernel source appropriate for the currently running kernel unless different directories have been specified. If the build fails, look for the most recent log file in /var/cache/modass (or the user-specified location).</dd> 
<dt><b>install</b></dt> 
<dd>install is followed by one or more packages desired for installation. The last built package for the current running kernel is chosen.</dd> 
<dt><b>auto-install | a-i</b></dt> 
<dd>auto-install is followed by one or more packages desired for installation. It will run prepare to configure your system to build packages, get the package source, try to build it for the current kernel and install it. You can use alli or allu shortcuts to select all installed modules source packages or only those that have been unpacked before (similar to the make-kpkg tool normally does, looking in $MODULE_LOC)</dd> 
<dt><b>auto-build | a-b</b></dt> 
<dd>like auto-install but does not install the package immediately</dd> 
<dt><b>clean</b></dt> 
<dd>clean clears the build directories of the kernel packages.</dd> 
<dt><b>purge</b></dt> 
<dd>purge clears the information cache of a source package and removes all binary packages locally built from it (that module-assistant knows about). USE WITH CARE!</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b></dt> 
 
<dt><b>--text-mode</b></dt> 
<dd>Show pure build/install/update logs, no progress bars.</dd> 
<dt><b>-k</b></dt> 
 
<dt><b>--kernel-dir</b></dt> 
<dd>The kernel source directories to be used for builds. You can specify multiple directories with multiple options or separated by commas or line separators (e.g using <b>-k &quot;`echo /usr/src/linux-headers-*`&quot;</b> ). The kernel versions detected in this directories are automatically added to the list of target kernel versions (see <b>--kvers-list</b> for details).</dd> 
<dt><b>-l</b></dt> 
 
<dt><b>--kvers-list</b></dt> 
<dd>List of kernel version strings (as in KVERS) to act on. If omitted, the version string of the currently running kernel is inserted. If <b>--kernel-dir</b> specifies additional source directories, the kernel versions that belong to them will be inserted too. <p>The locations of the kernel source (or headers) that belong to this kernel versions are either detected by a lookup in the &quot;usual&quot; locations on Linux systems, or they must be specified with the <b>--kernel-dir</b> option.</p> </dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--verbose</b></dt> 
<dd>Shows a bit more information, like full paths of the binary packages.</dd> 
<dt><b>-n</b></dt> 
 
<dt><b>--no-rebuild</b></dt> 
<dd>If a package that is to be generated does already exist in the target directory (maybe in on older version), <b>-n</b> prevents from building the package again. <p>The default behaviour is to skip when exactly the same file (with the same filename) is to be generated as the one that already exists, and the new filename could be detected before starting the build process (depends on the module package).</p> </dd> 
<dt><b>-f</b></dt> 
 
<dt><b>--force</b></dt> 
<dd>Never look for target file (in another version) and force a build. For the get command, download a newer version of a package even if it is already installed.</dd> 
<dt><b>-u</b></dt> 
 
<dt><b>--userdir</b></dt> 
<dd>All relevant environment variables with paths will be redirected to new directories under the one specified with this option.</dd> 
<dt><b>-i</b></dt> 
 
<dt><b>--non-inter</b></dt> 
<dd>When the package build was not successful, just continue with other candidates. By default, module-assistant will suggest to examine the build log. This option may also modify the behaviour of dpkg and apt-get to reduce the need for human interaction and install build dependencies as needed.</dd> 
<dt><b>-o</b></dt> 
 
<dt><b>--unpack-once</b></dt> 
<dd>Try to not unpack twice. The option needs to be also specified when the package is being unpacked for the first time. Experimental option, don't rely on it.</dd> 
<dt><b>-O</b></dt> 
 
<dt><b>--not-unpack</b></dt> 
<dd>Never unpack the source tarball. Useful after manual manipulation of module source.</dd> 
<dt><b>-q</b></dt> 
 
<dt><b>--quiet</b></dt> 
<dd>Suppress some of the noisy messages during the processing.</dd> 
<dt><b>-S</b></dt> 
 
<dt><b>--sudo-cmd</b></dt> 
<dd>A replacement command for superuser commands to be used instead of sudo.</dd> 
<dt><b>-s</b></dt> 
 
<dt><b>--apt-search</b></dt> 
<dd>See search command for details.</dd> 
<dt><b>-h</b></dt> 
 
<dt><b>--help</b></dt> 
<dd>Prints the usage overview.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>You can export the following environment variables to modify the behaviour of the build scripts. Some packages may ignore them or interpret them differently.</p>
<dl> 
<dt><b>KPKG_DEST_DIR</b></dt> 
<dd>KPKG_DEST_DIR specify the target directory where the resulting Debian package should be installed into. However, many packages ignore this variable and install the file into the directory above the kernel source directory or above the current directory.</dd> 
<dt><b>KERNELDIRS</b></dt> 
<dd>KERNELDIRS specifies or extends the list of kernel source/header directory which m-a should build modules for. See /-k/-Option for details.</dd> 
<dt><b>SIGNCHANGES</b></dt> 
<dd>If SIGNCHANGES is set, .changes files will be generated (calling kdist_image rule instead of kdist) and debsign (or gpg or pgp) will be executed to sign the changes.</dd> 
<dt><b>KMAINT | DEBFULLNAME | DEBNAME</b></dt> 
<dd>Specifies the realname of the person building the package (interesting for .changes file only)</dd> 
<dt><b>KEMAIL | DEBEMAIL</b></dt> 
<dd>Specifies the email address of the person building the package (interesting for .changes file only).</dd> 
<dt><b>MODULE_LOC</b></dt> 
<dd>A different location for the (already extracted) module source directories. Default is <i>/usr/src/modules</i>.</dd> 
<dt><b>MA_VARDIR</b></dt> 
<dd>A different location for cached data, used by helper scripts from <b>module-assistant</b>. Default is <i>/var/cache/modass</i>.</dd> 
<dt><b>MA_APTCMD</b></dt> 
<dd>Command to download install packages, to use instead of the <b>apt-get</b>.</dd> 
<dt><b>MOD_SRCDIR</b></dt> 
<dd>A different location for module source tarballs. Default is <i>/usr/src</i>.</dd> 
<dt><b>ROOT_CMD</b></dt> 
<dd>Wrapper command to execute command as root. If you are not root, fakeroot is chosen automatically. This variable must be interpreted by individual packages so some of them may ignore it. However, you can still run module-assistant inside of the ROOT_CMD wrapper.</dd>
</dl> <h2>NON-ROOT USAGE</h2>
<p><b>module-assistant</b> can work without being root. However you won't be able to use apt-get or dpkg to install the packages, and you cannot write to <i>/var/cache/modass</i> on a normal Debian system. So the commands are <b>get</b>, <b>install</b>, <b>auto-install</b> and <b>prepare</b> are taboo for regular users. However, if the sudo program is installed, it will be invoked for apt-get and dpkg operations. All remaining commands except of <b>list</b> require additional environment variables to move the target paths to locations writable for the user. They all can be trimmed to a certain location (a writable directory) using the <b>-u</b> switch.</p> <h2>FILES</h2>
<dl> 
<dt><b></b><i>/usr/share/modass/packages/*</i><b></b></dt> 
<dd>List of helper scripts shipped with the module-assistant package.</dd> 
<dt><b></b><i>/usr/share/modass/overrides/*</i><b></b></dt> 
<dd>Helper scripts installed by other packages.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>make-kpkg</b>(1), <b></b><i>/usr/share/doc/module-assistant/README</i><b></b></p> <h2>BUGS</h2>
<p>See the module-assistant bug page &lt;URL:http://bugs.debian.org/src:module-assistant&gt;. If you wish to report a bug in module-assistant, please use the <b><a href="/docs/linux/man/1-reportbug/">reportbug</a></b>(1) command.</p> <h2>RETURN CODES</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>Success</dd> 
<dt><b>1..249</b></dt> 
<dd>various errors during the build process</dd> 
<dt><b>254</b></dt> 
<dd>problem with permissions</dd> 
<dt><b>255</b></dt> 
<dd>fixable error after user intervention</dd>
</dl> <h2>TODO</h2>
<p>Quicklist (fast output without details)</p>
<p>Integration into APT and/or into the init system</p>
<p>&quot;Aggressive&quot; debianisation using the templates set (to generate a package with guessed name from any source that looks like being compatible with kernel 2.6 build system)</p>
<p>Automatic transformation of kernel sources to generate .udeb packages</p> <h2>AUTHOR</h2>
<p>Module-Assistant was written by Eduard Bloch &lt;blade@debian.org&gt; for the Debian distribution.</p>
