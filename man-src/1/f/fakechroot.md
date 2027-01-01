---

title: "fakechroot(1)"
name: "fakechroot"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fakechroot/"
description: "fakechroot – gives a fake chroot environment"
---

<p>fakechroot – gives a fake chroot environment</p> <h2>SYNOPSIS</h2>
<p>fakechroot [-s|--use-system-libs] [-l|--lib library] [-d|--elfloader ldso] [-e|--environment type] [-c|--config-dir directory] [-b|--bindir directory] [--] [command]</p><p>fakechroot -h|--help</p><p>fakechroot -v|--version</p><h2>DESCRIPTION</h2>
<p>fakechroot runs a command in an environment where is additional possibility to use <b><a href="/docs/linux/man/8-chroot/">chroot</a></b>(8) command without root privileges. This is useful for allowing users to create own chrooted environment with possibility to install another packages without need for root privileges.</p>
<p>fakechroot replaces some C library functions (<b><a href="/docs/linux/man/2-chroot/">chroot</a></b>(2), <b><a href="/docs/linux/man/2-open/">open</a></b>(2), etc.) by ones that simulate the effect of being called with root privileges.</p>
<p>These wrapper functions are provided as a shared library <i>libfakechroot.so</i> which is loaded through the &quot;LD_PRELOAD&quot; mechanism of the dynamic loader. (See <b><a href="/docs/linux/man/8-ld-so/">ld.so</a></b>(8))</p>
<p>In fake chroot you can install i.e. Debian bootstrap with <b><a href="/docs/linux/man/8-debootstrap/">debootstrap</a></b>(8) command. In such environment you can run i.e. <b><a href="/docs/linux/man/8-apt-get/">apt-get</a></b>(8) command to install another packages. You don't need a special privileges and you can run it on common user's account.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b>|<b>--bindir</b> <i>directory</i></dt> 
<dd>Specify a directory which contains the replacement executables shipped with fakechroot. Those are script files with the extension &quot;.fakechroot&quot;. By default they are distributed over the &quot;bin&quot; and &quot;sbin&quot; directories in fakechroot's install prefix, but sometimes a fixed location at build time is not feasible.</dd> 
<dt><b>-c</b>|<b>--config-dir</b> <i>directory</i></dt> 
<dd>Specify a directory which contains additional configuration for fakechroot. The default directory are &quot;$HOME/.fakechroot&quot; and &quot;/etc/fakechroot&quot;.</dd> 
<dt><b>-d</b> <i>ldso</i>|<b>--elfloader</b> <i>ldso</i></dt> 
<dd>Specify an alternative dynamic linker. This dynamic linker will be invoked directly.</dd> 
<dt><b>-e</b>|<b>--environment</b> <i>type</i></dt> 
<dd>Load additional configuration with environment. This configuration file is a shell script which is executed before calling <i>command</i>. The script can set additional environment variables, like i.e.: &quot;FAKECHROOT_EXCLUDE_PATH&quot;, &quot;FAKECHROOT_CMD_SUBST&quot; or &quot;LD_LIBRARY_PATH&quot;. <p>The environment type is guessed based on command name with optional extension removed (e.g. running <i>gettext.sh</i> loads &quot;gettext&quot; environment file). If <i>command</i> argument is <b><a href="/docs/linux/man/1-fakeroot/">fakeroot</a></b>(1) this argument is omitted and next argument is taken as environment type.</p> <p>The configuration file name is <i>type.env</i> and is searched at <i>$HOME</i><i>/.fakechroot</i> and <i>/etc/fakechroot</i> directories.</p> <p>The default environment type is <b>default</b> and its configuration file name is &quot;default.env&quot;.</p> <p>The special environment <b>none</b> means that no environment settings are loaded at all.</p> </dd> 
<dt><b>-l</b> <i>library</i>|<b>--lib</b> <i>library</i></dt> 
<dd>Specify an alternative wrapper library. The default is <i>libfakechroot.so</i></dd> 
<dt><b>-h</b>|<b>--help</b></dt> 
<dd>Display help.</dd> 
<dt><b>-s</b>|<b>--use-system-libs</b></dt> 
<dd>Use system libraries before chroot's libraries. This might be a workaround if system dynamic linker cannot load <i>libc.so</i> from fake chroot. <p>Try this setting if you noticed following errors:</p>  <pre> $ fakechroot /usr/sbin/chroot /tmp/sarge /bin/true
 /bin/true: relocation error: /srv/sarge/lib/tls/libc.so.6: symbol _dl
 _starting_up, version GLIBC_PRIVATE not defined in file ld-linux.so.2
  with link time reference
 $ fakechroot /usr/sbin/chroot /tmp/centos4 /bin/true
 Segmentation fault
    </pre> </dd> 
<dt><b>-v</b>|<b>--version</b></dt> 
<dd>Display version.</dd> 
<dt>[<b>--</b>] <i>command</i></dt> 
<dd>Any command you want to be run as fakechroot. Use '<b>--</b>' if in the command you have other options that may confuse fakechroot's option parsing.</dd>
</dl> <h2>EXAMPLES</h2>
<p>An example session with fakechroot:</p>

<pre>  $ id
  uid=1000(dexter) gid=1000(dexter) groups=1000(dexter)
  $ fakechroot fakeroot debootstrap sid /tmp/sid
  I: Retrieving Release 
  I: Retrieving Release.gpg 
  I: Checking Release signature
  ...
  I: Base system installed successfully.
  $ fakechroot fakeroot chroot /tmp/sid apt-get install -q hello
  Reading package lists...
  Building dependency tree...
  Reading state information...
  The following NEW packages will be installed:
    hello
  0 upgraded, 1 newly installed, 0 to remove and 0 not upgraded.
  Need to get 57.4 kB of archives.
  After this operation, 558 kB of additional disk space will be used.
  Get:1 http://ftp.us.debian.org/debian/ sid/main hello amd64 2.8-4 [57.4 kB]
  Fetched 57.4 kB in 0s (127 kB/s)
  Selecting previously unselected package hello.
  (Reading database ... 24594 files and directories currently installed.)
  Unpacking hello (from .../archives/hello_2.8-4_amd64.deb) ...
  Processing triggers for man-db ...
  Processing triggers for install-info ...
  Setting up hello (2.8-4) ...
  $ fakechroot chroot /tmp/sid hello
  Hello, world!
</pre> <h2>FAKEROOT</h2>
<p><b><a href="/docs/linux/man/1-fakeroot/">fakeroot</a></b>(1) is a complementary tool which emulates root environment. fakeroot and fakechroot might wrap the same C library functions, i.e. <b><a href="/docs/linux/man/2-mknod/">mknod</a></b>(2) function. It is important to start fake environment in proper order. fakeroot should be started inside fakechroot:</p>

<pre>  $ fakechroot fakeroot chroot /tmp/sid /bin/mknod /tmp/device c 1 2
</pre> <h2>SECURITY ASPECTS</h2>
<p>fakechroot is a regular, non-setuid program. It does not enhance a user's privileges.</p>
<p>fakechroot should not be used as a tool for enhancing system security i.e. by separating (sandboxing) applications. It is very easy to escape from a fake chroot environment.</p>
<p>fakechroot should not be run with real root privileges. It might decrease the security of the system because the fakechroot provides own version of core functions with behavior depended on some environment variables.</p> <h2>FILES</h2>
<dl> 
<dt><i>libfakechroot.so</i></dt> 
<dd>The shared library containing the wrapper functions.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>FAKECHROOT</b></dt> 
<dd>The value is true for fake chroot environment.</dd> 
<dt><b>FAKECHROOT_AF_UNIX_PATH</b></dt> 
<dd>The root directory for unix sockets. The default value is the same as &quot;FAKECHROOT_BASE&quot; and it can be set separately if the &quot;FAKECHROOT_BASE&quot; is too long and the unix socket path could exceed the limit of <b>108</b> bytes.</dd> 
<dt><b>FAKECHROOT_BASE</b></dt> 
<dd>The root directory of fake chroot environment.</dd> 
<dt><b>FAKECHROOT_CMD_SUBST</b></dt> 
<dd>A list of command substitutions. If a program tries to execute one of the commands given (path relative to the chroot, trailing dot is removed) then the substitute command runs instead (path to substitute command is not chrooted). <p>The substituted command inherits &quot;FAKECHROOT_*&quot; variables but the original &quot;FAKECHROOT_BASE&quot; variable which is saved as &quot;FAKECHROOT_BASE_ORIG&quot;. It means that substituted command runs outside fakechroot environment. Also original command name is saved as &quot;FAKECHROOT_CMD_ORIG&quot;.</p> <p>For example:</p>  <pre>  export FAKECHROOT_CMD_SUBST=/usr/bin/mkfifo=/bin/true
    </pre> <p>will substitute &quot;/bin/true&quot; for &quot;/usr/bin/mkfifo&quot; and will make possible to install sysvinit binary package.</p> <p>Give as many substitute commands as you want, separated by &quot;:&quot; (colon) characters.</p> <p>It is suggested to substitute at least:</p> </dd>
</dl> <ul> <li>&quot;/bin/mount=/bin/true&quot;</li> <li>&quot;/sbin/insserv=/bin/true&quot;</li> <li>&quot;/sbin/ldconfig=/bin/true&quot;</li> <li>&quot;/usr/bin/env=/usr/bin/env.fakechroot&quot;</li> <li>&quot;/usr/bin/ischroot=/bin/true&quot;</li> <li>&quot;/usr/bin/ldd=/usr/bin/ldd.fakechroot&quot;</li> <li>&quot;/usr/bin/mkfifo=/bin/true&quot;</li>
</ul> <p>to make <b><a href="/docs/linux/man/8-debootstrap/">debootstrap</a></b>(8) working correctly.</p>
<p>To prevent some looping, the command substitution is done only if &quot;FAKECHROOT_CMD_ORIG&quot; variable is not set currently.</p> <dl> 
<dt><b>FAKECHROOT_DEBUG</b></dt> 
<dd>The fakechroot library will dump some debugging info if this variable is set.</dd> 
<dt><b>FAKECHROOT_DETECT</b></dt> 
<dd>If this variable is set then &quot;fakechroot <i>version</i>&quot; string is printed to standard output and the current process is terminated with status taken from this variable. It can be a method to check if fakechroot is preloaded correctly.  <pre>  $ case &quot;`FAKECHROOT_DETECT=1 /bin/echo`&quot; in fakechroot*) echo LOADED;; esac
    </pre> </dd> 
<dt><b>FAKECHROOT_ELFLOADER</b></dt> 
<dd>A path to another dynamic linker (i.e. <i>/lib/ld-linux.so.2</i> for i386 architecture, <i>/lib64/ld-linux-x86-64.so.2</i> for x86_64 architecture). <p>This dynamic linker will be invoked directly. The dynamic linker don't allow to change &quot;argv[0]&quot; besides the file name of the executable file, so some application won't work correctly, i.e. <b><a href="/docs/linux/man/1-busybox/">busybox</a></b>(1).</p> </dd> 
<dt><b>FAKECHROOT_EXCLUDE_PATH</b></dt> 
<dd>The list of directories which are excluded from being chrooted. The elements of list are separated with colon. <p>The <i>/dev</i>, <i>/proc</i> and <i>/sys</i> directories are excluded by default if this environment variable is not set.</p> <p>This list has to contain at most 100 elements.</p> </dd> 
<dt><b>FAKECHROOT_EXTRA_LIBRARY_PATH</b></dt> 
<dd>The list of extra directories in fake chroot environment that are added to &quot;LD_LIBRARY_PATH&quot; variable. The directories might be used by some important commands which use libraries placed in the <i>runpath</i>. In that case dynamic linker can't find correct directory in a fake chroot environment without the extra library path. <p>The default value is &quot;/lib/systemd:/usr/lib/man-db&quot; for <b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1) and <b><a href="/docs/linux/man/1-man/">man</a></b>(1) commands.</p> </dd> 
<dt><b>FAKECHROOT_VERSION</b></dt> 
<dd>The version number of the current fakechroot library.</dd> 
<dt><b>LD_LIBRARY_PATH</b>, <b>LD_PRELOAD</b></dt> 
<dd>Fakechroot is implemented by wrapping system calls. This is accomplished by setting &quot;LD_PRELOAD=libfakechroot.so&quot;. If this library can't be found by dynamic linker, the <i>/etc/ld.so.conf</i> file or &quot;LD_LIBRARY_PATH&quot; variable have to be modified.</dd>
</dl> <h2>LIMITATIONS</h2>
<ul> <li><i>/lib/ld-linux.so.2</i> and <i>/lib64/ld-linux-x86-64.so.2</i> are always loaded from real environment. This path is hardcoded by linker for all binaries. You can set the &quot;FAKECHROOT_ELFLOADER&quot; environment variable or use &quot;--elfloader&quot; option.</li> <li>Every command executed within fakechroot needs to be linked to the same version of the dynamic linker from real environment. If the libraries in chroot are not compatible, try to use &quot;--use-system-libs&quot; option.</li> <li>You can provide symlinks to the outside. The symlink have to be created before chroot is called. It can be useful for accessing the real <i>/proc</i> and <i>/dev</i> directory. You can also set the &quot;FAKECHROOT_EXCLUDE_PATH&quot; environment variable:  <pre>  $ export FAKECHROOT_EXCLUDE_PATH=/tmp:/proc:/dev:/sys:/var/run:/home
    </pre> </li> <li>Statically linked binaries doesn't work, especially <b><a href="/docs/linux/man/8-ldconfig/">ldconfig</a></b>(8), so you have to wrap this command with dummy version and set the proper &quot;FAKECHROOT_CMD_SUBST&quot; environment variable.</li> <li><b><a href="/docs/linux/man/1-ldd/">ldd</a></b>(1) also doesn't work. You have to use &quot;alias ldd='LD_TRACE_LOADED_OBJECTS=1'&quot; or to use a wrapper instead. The wrapper is installed as <i>ldd.fakechroot</i> and can be used with &quot;FAKECHROOT_CMD_SUBST&quot; environment variable.</li> <li>The full screen applications hangs up if <i>/dev/tty</i> file is not a real device. Link <i>/dev/tty</i> file or whole <i>/dev</i> directory to the real one or remove it from fake chroot environment with &quot;FAKECHROOT_EXCLUDE_PATH&quot; variable.</li> <li><b><a href="/docs/linux/man/3-lckpwdf/">lckpwdf</a></b>(3) and <b><a href="/docs/linux/man/3-ulckpwdf/">ulckpwdf</a></b>(3) are ignored so <b><a href="/docs/linux/man/1-passwd/">passwd</a></b>(1) command should work</li> <li>Your real uid should exist in <i>/etc/passwd</i>. Create it with adduser --uid <i>realuid</i> <i>realuser</i> inside fake chroot environment.</li> <li><b>debuild</b>(1) cleans environment. Use --preserve-env option to prevent this behavior.</li> <li><b><a href="/docs/linux/man/8-rpmbuild/">rpmbuild</a></b>(8) uses own <b><a href="/docs/linux/man/3-glob/">glob</a></b>(3) implementation which breaks fakechroot so buildroot directory have to be the same inside and outside fakechroot.</li>
</ul> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-fakeroot/">fakeroot</a></b>(1), <b>debuild</b>(1), <b><a href="/docs/linux/man/8-debootstrap/">debootstrap</a></b>(8), <b>rinse</b>(8), http://fakechroot.alioth.debian.org/</p> <h2>BUGS</h2>
<p>If you find the bug or want to implement new features, please report it at &lt;https://github.com/fakechroot/fakechroot/issues&gt;</p> <h2>AUTHORS</h2>
<p>Copyright (c) 2003-2017, 2019 Piotr Roszatycki &lt;dexter@debian.org&gt;</p>
<p>Copyright (c) 2007 Mark Eichin &lt;eichin@metacarta.com&gt;</p>
<p>Copyright (c) 2006, 2007 Alexander Shishkin &lt;virtuoso@slind.org&gt;</p>
<p>Copyright (c) 2006, 2007 Lionel Tricon &lt;lionel.tricon@free.fr&gt;</p> <h2>COPYING</h2>
<p>fakechroot is distributed under the GNU Lesser General Public License (LGPL 2.1 or greater).</p>
