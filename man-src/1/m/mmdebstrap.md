---
title: "mmdebstrap(1)"
name: "mmdebstrap"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mmdebstrap/"
description: "mmdebstrap – multi-mirror Debian chroot creation"
---

<p>mmdebstrap – multi-mirror Debian chroot creation</p> <h2>SYNOPSIS</h2>
<pre><code>mmdebstrap [OPTION...] [SUITE [TARGET [MIRROR...]]]</code></pre><h2>DESCRIPTION</h2>
<p><b>mmdebstrap</b> creates a Debian chroot of <i>SUITE</i> into <i>TARGET</i> from one or more <i>MIRROR</i>s. It is meant as an alternative to the debootstrap tool (see section <b>DEBOOTSTRAP</b>). In contrast to debootstrap it uses apt to resolve dependencies and is thus able to use more than one mirror and resolve more complex dependency relationships. See section <b>OPERATION</b> for an overview of how <b>mmdebstrap</b> works internally.</p>
<p>The <i>SUITE</i> option may either be a valid release code name (eg, sid, bookworm, trixie) or a symbolic name (eg, unstable, testing, stable, oldstable). Any suite name that works with apt on the given mirror will work. The <i>SUITE</i> option is optional if no <i>TARGET</i> and no <i>MIRROR</i> option is provided. If <i>SUITE</i> is missing, then the information of the desired suite has to come from standard input as part of a valid apt sources.list file or be set up via hooks. The value of the <i>SUITE</i> argument will be used to determine which apt index to use for finding out the set of &quot;Essential:yes&quot; packages and/or the set of packages with the right priority for the selected variant. This functionality can be disabled by choosing the empty string for <i>SUITE</i>. See the section <b>VARIANTS</b> for more information.</p>
<p>The <i>TARGET</i> option may either be the path to a directory, the path to a tarball filename, the path to a squashfs image, the path to an ext2 or ext4 image, a FIFO, a character special device, or &quot;-&quot;. The <i>TARGET</i> option is optional if no <i>MIRROR</i> option is provided. If <i>TARGET</i> is missing or if <i>TARGET</i> is &quot;-&quot;, an uncompressed tarball will be sent to standard output. Without the <b>--format</b> option, <i>TARGET</i> will be used to choose the format. See the section <b>FORMATS</b> for more information.</p>
<p>The <i>MIRROR</i> option may either be provided as a URI, in apt one-line format, as a path to a file in apt's one-line or deb822-format, or &quot;-&quot;. If no <i>MIRROR</i> option is provided, then &lt;http://deb.debian.org/debian&gt; is used as the default. If <i>SUITE</i> does not refer to &quot;unstable&quot; or &quot;testing&quot;, then <i>SUITE</i>-updates and <i>SUITE</i>-security mirrors are automatically added. If a <i>MIRROR</i> option starts with &quot;deb &quot; or &quot;deb-src &quot; then it is used as a one-line format entry for apt's sources.list inside the chroot. If a <i>MIRROR</i> option contains a &quot;://&quot; then it is interpreted as a mirror URI and the apt line inside the chroot is assembled as &quot;deb [arch=A] B C D&quot; where A is the host's native architecture, B is the <i>MIRROR</i>, C is the given <i>SUITE</i> and D is the components given via <b>--components</b> (defaults to &quot;main&quot;). If a <i>MIRROR</i> option happens to be an existing file, then its contents are written into the chroot's sources.list (if the first <i>MIRROR</i> is a file in one-line format) or into the chroot's sources.list.d directory, named with the extension .list or .sources, depending on whether the file is in one-line or deb822 format, respectively. If <i>MIRROR</i> is &quot;-&quot; then standard input is pasted into the chroot's sources.list. More than one mirror can be specified and are appended to the chroot's sources.list in the given order. If you specify a https or tor <i>MIRROR</i> and you want the chroot to be able to update itself, don't forget to also install the ca-certificates package, the apt-transport-https package for apt versions less than 1.5 and/or the apt-transport-tor package using the <b>--include</b> option, as necessary.</p>
<p>All status output is printed to standard error unless <b>--logfile</b> is used to redirect it to a file or <b>--quiet</b> or <b>--silent</b> is used to suppress any output on standard error. Help and version information will be printed to standard error with the <b>--help</b> and <b>--version</b> options, respectively. Otherwise, an uncompressed tarball might be sent to standard output if <i>TARGET</i> is &quot;-&quot; or if no <i>TARGET</i> was specified.</p> <h2>OPTIONS</h2>
<p>Options are case insensitive. Short options may be bundled. Long options require a double dash and may be abbreviated to uniqueness. Options can be placed anywhere on the command line, even before or mixed with the <i>SUITE</i>, <i>TARGET</i>, and <i>MIRROR</i> arguments. A double dash &quot;--&quot; can be used to stop interpreting command line arguments as options to allow <i>SUITE</i>, <i>TARGET</i> and <i>MIRROR</i> arguments that start with a single or double dash. Option order only matters for options that can be passed multiple times as documented below.</p>
<dl> 
<dt><b>-h,--help</b></dt> 
<dd>Print synopsis and options of this man page and exit.</dd> 
<dt><b>--man</b></dt> 
<dd>Show the full man page as generated from Perl POD in a pager. This requires the perldoc program from the perl-doc package. This is the same as running:  <pre>    pod2man /usr/bin/mmdebstrap | man -l -
    </pre> </dd> 
<dt><b>--version</b></dt> 
<dd>Print the <b>mmdebstrap</b> version and exit.</dd> 
<dt><b>--variant</b>=<i>name</i></dt> 
<dd>Choose which package set to install. Valid variant <i>name</i>s are <b>extract</b>, <b>custom</b>, <b>essential</b>, <b>apt</b>, <b>required</b>, <b>minbase</b>, <b>buildd</b>, <b>important</b>, <b>debootstrap</b>, <b>-</b>, and <b>standard</b>. The default variant is <b>debootstrap</b>. See the section <b>VARIANTS</b> for more information.</dd> 
<dt><b>--mode</b>=<i>name</i></dt> 
<dd>Choose how to perform the chroot operation and create a filesystem with ownership information different from the current user. Valid mode <i>name</i>s are <b>auto</b>, <b>sudo</b>, <b>root</b>, <b>unshare</b>, <b>fakeroot</b>, <b>fakechroot</b> and <b>chrootless</b>. The default mode is <b>auto</b>. See the section <b>MODES</b> for more information.</dd> 
<dt><b>--format</b>=<i>name</i></dt> 
<dd>Choose the output format. Valid format <i>name</i>s are <b>auto</b>, <b>directory</b>, <b>tar</b>, <b>squashfs</b>, <b>ext2</b>, <b>ext4</b> and <b>null</b>. The default format is <b>auto</b>. See the section <b>FORMATS</b> for more information.</dd> 
<dt><b>--aptopt</b>=<i>option</i>|<i>file</i></dt> 
<dd>Pass arbitrary <i>option</i>s to apt. Will be permamently added to <i>/etc/apt/apt.conf.d/99mmdebstrap</i> inside the chroot. Use hooks for temporary configuration options. Can be specified multiple times. Each <i>option</i> will be appended to 99mmdebstrap. A semicolon will be added at the end of the option if necessary. If the command line argument is an existing <i>file</i>, the content of the file will be appended to 99mmdebstrap verbatim. <p>Example: This is necessary for allowing old timestamps from snapshot.debian.org</p>  <pre>    --aptopt='Acquire::Check-Valid-Until &quot;false&quot;'
    --aptopt='Apt::Key::gpgvcommand &quot;/usr/libexec/mmdebstrap/gpgvnoexpkeysig&quot;'
    </pre> <p>Example: Settings controlling download of package description translations</p>  <pre>    --aptopt='Acquire::Languages { &quot;environment&quot;; &quot;en&quot;; }'
    --aptopt='Acquire::Languages &quot;none&quot;'
    </pre> <p>Example: Enable installing Recommends (by default <b>mmdebstrap</b> doesn't)</p>  <pre>    --aptopt='Apt::Install-Recommends &quot;true&quot;'
    </pre> <p>Example: Configure apt-cacher or apt-cacher-ng as an apt proxy</p>  <pre>    --aptopt='Acquire::http { Proxy &quot;http://127.0.0.1:3142&quot;; }'
    </pre> <p>Example: For situations in which the apt sandbox user cannot access the chroot</p>  <pre>    --aptopt='APT::Sandbox::User &quot;root&quot;'
    </pre> <p>Example: Minimizing the number of packages installed from experimental</p>  <pre>    --aptopt='APT::Solver &quot;aspcud&quot;'
    --aptopt='APT::Solver::aspcud::Preferences
       &quot;-count(solution,APT-Release:=/a=experimental/),-removed,-changed,-new&quot;'
    </pre> </dd> 
<dt><b>--keyring</b>=<i>file</i>|<i>directory</i></dt> 
<dd>Change the default keyring to use by apt during the initial setup. This is similar to setting <b>Dir::Etc::Trusted</b> and <b>Dir::Etc::TrustedParts</b> using <b>--aptopt</b> except that the latter setting will be permanently stored in the chroot while the keyrings passed via <b>--keyring</b> will only be visible to apt as run by <b>mmdebstrap</b>. Do not use <b>--keyring</b> if apt inside the chroot needs to know about your keys after the initial chroot creation by <b>mmdebstrap</b>. This option is mainly intended for users who use <b>mmdebstrap</b> as a <b>deboostrap</b> drop-in replacement. As such, it is probably not what you want to use if you use <b>mmdebstrap</b> with more than a single mirror unless you pass it a directory containing all the keyrings you need. <p>By default, the local setting of <b>Dir::Etc::Trusted</b> and <b>Dir::Etc::TrustedParts</b> are used to choose the keyring used by apt as run by <b>mmdebstrap</b>. These two locations are set to <i>/etc/apt/trusted.gpg</i> and <i>/etc/apt/trusted.gpg.d</i> by default. Depending on whether a file or directory is passed to this option, the former and latter default can be changed, respectively. Since apt only supports a single keyring file and directory, respectively, you can <b>not</b> use this option to pass multiple files and/or directories. Using the &quot;--keyring&quot; argument in the following way is equal to keeping the default:</p>  <pre>    --keyring=/etc/apt/trusted.gpg --keyring=/etc/apt/trusted.gpg.d
    </pre> <p>If you need to pass multiple keyrings, use the &quot;signed-by&quot; option when specifying the mirror like this:</p>  <pre>    mmdebstrap mysuite out.tar &quot;deb [signed-by=/path/to/key.gpg] http://...&quot;
    </pre> <p>Another reason to use &quot;signed-by&quot; instead of <b>--keyring</b> is if apt inside the chroot needs to know by what key the repository is signed even after the initial chroot creation.</p> <p>The &quot;signed-by&quot; option will automatically be added to the final &quot;sources.list&quot; if the keyring required for the selected <i>SUITE</i> is not yet trusted by apt. Automatically adding the &quot;signed-by&quot; option in these cases requires &quot;gpg&quot; to be installed. If &quot;gpg&quot; and &quot;ubuntu-archive-keyring&quot; are installed, then you can create a Ubuntu Bionic chroot on Debian like this:</p>  <pre>    mmdebstrap bionic ubuntu-bionic.tar
    </pre> <p>The resulting chroot will have a &quot;source.list&quot; with a &quot;signed-by&quot; option pointing to <i>/usr/share/keyrings/ubuntu-archive-keyring.gpg</i>.</p> <p>You do not need to use <b>--keyring</b> or &quot;signed-by&quot; if you placed the keys that apt needs to know about into <i>/etc/apt/trusted.gpg.d</i> in the <b>--setup-hook</b> (which is before &quot;apt update&quot; runs), for example by using the <b>copy-in</b> special hook. You also need to copy your keys into the chroot explicitly if the key you passed via &quot;signed-by&quot; points to a location that is not otherwise populated during chroot creation (for example by installing a keyring package).</p> </dd> 
<dt><b>--dpkgopt</b>=<i>option</i>|<i>file</i></dt> 
<dd>Pass arbitrary <i>option</i>s to dpkg. Will be permanently added to <i>/etc/dpkg/dpkg.cfg.d/99mmdebstrap</i> inside the chroot. Use hooks for temporary configuration options. Can be specified multiple times. Each <i>option</i> will be appended to 99mmdebstrap. If the command line argument is an existing <i>file</i>, the content of the file will be appended to 99mmdebstrap verbatim. <p>Example: Exclude paths to reduce chroot size</p>  <pre>    --dpkgopt='path-exclude=/usr/share/man/*'
    --dpkgopt='path-include=/usr/share/man/man[1-9]/*'
    --dpkgopt='path-exclude=/usr/share/locale/*'
    --dpkgopt='path-include=/usr/share/locale/locale.alias'
    --dpkgopt='path-exclude=/usr/share/doc/*'
    --dpkgopt='path-include=/usr/share/doc/*/copyright'
    --dpkgopt='path-include=/usr/share/doc/*/changelog.Debian.*'
    </pre> </dd> 
<dt><b>--include</b>=<i>pkg1</i>[,<i>pkg2</i>,...]</dt> 
<dd>Comma or whitespace separated list of packages which will be installed in addition to the packages installed by the specified variant. The direct and indirect hard dependencies will also be installed. The behaviour of this option depends on the selected variant. The <b>extract</b> and <b>custom</b> variants install no packages by default, so for these variants, the packages specified by this option will be the only ones that get either extracted or installed by dpkg, respectively. For all other variants, apt is used to install the additional packages. Package names are directly passed to apt and thus, you can use apt features like &quot;pkg/suite&quot;, &quot;pkg=version&quot;, &quot;pkg-&quot;, use a glob or regex for &quot;pkg&quot;, use apt patterns or pass a path to a .deb package file (see below for notes concerning passing the path to a .deb package file in <b>unshare</b> mode). See <b><a href="/docs/linux/man/8-apt/">apt</a></b>(8) for the supported syntax. <p>The option can be specified multiple times and the packages are concatenated in the order in which they are given on the command line. If later list items are repeated, then they get dropped so that the resulting package list is free of duplicates. So the following are equivalent:</p>  <pre>    --include=&quot;pkg1/stable pkg2=1.0 pkg3-&quot;
    --include=pkg1/stable,pkg2=1.0,pkg3-,,,
    --incl=pkg1/stable --incl=&quot;pkg2=1.0 pkg3-&quot; --incl=pkg2=1.0,pkg3-
    </pre> <p>Since the list of packages is separated by comma or whitespace, it is not possible to mix apt patterns or .deb package file paths containing either commas or whitespace with normal package names. If you do, your patterns and paths will be split by comma and whitespace as well and become useless. To pass such a pattern or package file path, put them into their own <b>--include</b> option. If the argument to <b>--include</b> starts with an apt pattern or with a file path, then it will not be split:</p>  <pre>    --include=&quot;?or(?priority(required), ?priority(important))&quot;
    --include=&quot;./path/to/deb with spaces/and,commas/foo.deb&quot;
    </pre> <p>Specifically, all arguments to <b>--include</b> that start with a &quot;?&quot;, &quot;!&quot;, &quot;~&quot;, &quot;(&quot;, &quot;/&quot;, &quot;./&quot; or &quot;../&quot; are not split and treated as single arguments to apt. To add more packages, use multiple <b>--include</b> options. To disable this detection of patterns and paths, start the argument to <b>--include</b> with a comma or whitespace.</p> <p>If you pass the path to a .deb package file using <b>--include</b>, <b>mmdebstrap</b> will ensure that the path exists. If the path is a relative path, it will internally by converted to an absolute path. Since apt (outside the chroot) passes paths to dpkg (on the inside) verbatim, you have to make the .deb package available under the same path inside the chroot as well or otherwise dpkg inside the chroot will be unable to access it. This can be achieved using a setup-hook. A hook that automatically makes the contents of &quot;file://&quot; mirrors as well as .deb packages given with <b>--include</b> available inside the chroot is provided by <b>mmdebstrap</b> as <b>--hook-dir=/usr/share/mmdebstrap/hooks/file-mirror-automount</b>. This hook takes care of copying all relevant file to their correct locations and cleans up those files at the end. In <b>unshare</b> mode, the .deb package paths have to be accessible by the unshared user as well. This means that the package itself likely must be made world-readable and all directory components on the path to it world-executable.</p> </dd> 
<dt><b>--components</b>=<i>comp1</i>[,<i>comp2</i>,...]</dt> 
<dd>Comma or whitespace separated list of components like main, contrib, non-free and non-free-firmware which will be used for all URI-only <i>MIRROR</i> arguments. The option can be specified multiple times and the components are concatenated in the order in which they are given on the command line. If later list items are repeated, then they get dropped so that the resulting component list is free of duplicates. So the following are equivalent:  <pre>    --components=&quot;main contrib non-free non-free-firmware&quot;
    --components=main,contrib,non-free,non-free-firmware
    --comp=main --comp=&quot;contrib non-free&quot; --comp=&quot;main,non-free-firmware&quot;
    </pre> </dd> 
<dt><b>--architectures</b>=<i>native</i>[,<i>foreign1</i>,...]</dt> 
<dd>Comma or whitespace separated list of architectures. The first architecture is the <i>native</i> architecture inside the chroot. The remaining architectures will be added to the foreign dpkg architectures. Without this option, the <i>native</i> architecture of the chroot defaults to the native architecture of the system running <b>mmdebstrap</b>. The option can be specified multiple times and values are concatenated. If later list items are repeated, then they get dropped so that the resulting list is free of duplicates. So the following are equivalent:  <pre>    --architectures=&quot;amd64 armhf mipsel&quot;
    --architectures=amd64,armhf,mipsel
    --arch=amd64 --arch=&quot;armhf mipsel&quot; --arch=armhf,mipsel
    </pre> </dd> 
<dt><b>--simulate</b>, <b>--dry-run</b></dt> 
<dd>Run apt-get with <b>--simulate</b>. Only the package cache is initialized but no binary packages are downloaded or installed. Use this option to quickly check whether a package selection within a certain suite and variant can in principle be installed as far as their dependencies go. If the output is a tarball, then no output is produced. If the output is a directory, then the directory will be left populated with the skeleton files and directories necessary for apt to run in it. No hooks are executed in with <b>--simulate</b> or <b>--dry-run</b>.</dd> 
<dt><b>--setup-hook</b>=<i>command</i></dt> 
<dd>Execute arbitrary <i>command</i>s right after initial setup (directory creation, configuration of apt and dpkg, ...) but before any packages are downloaded or installed. At that point, the chroot directory does not contain any executables and thus cannot be chroot-ed into. See section <b>HOOKS</b> for more information. <p>Example: add additional apt sources entries on top of the default ones:</p>  <pre>    --setup-hook='echo &quot;deb http...&quot; &gt; &quot;$1&quot;/etc/apt/sources.list.d/custom.list'
    </pre> <p>Example: Setup chroot for installing a sub-essential busybox-based chroot with --variant=custom --include=dpkg,busybox,libc-bin,base-files,base-passwd,debianutils</p>  <pre>    --setup-hook='mkdir -p &quot;$1/bin&quot;'
    --setup-hook='for p in awk cat chmod chown cp diff echo env grep less ln
        mkdir mount rm rmdir sed sh sleep sort touch uname mktemp; do
        ln -s busybox &quot;$1/bin/$p&quot;; done'
    --setup-hook='echo root:x:0:0:root:/root:/bin/sh &gt; &quot;$1/etc/passwd&quot;'
    --setup-hook='printf &quot;root:x:0:\nmail:x:8:\nutmp:x:43:\n&quot; &gt; &quot;$1/etc/group&quot;'
    </pre> <p>For a more elegant way for setting up a sub-essential busybox-based chroot, see the <b>--hook-dir</b> option below.</p> </dd> 
<dt><b>--extract-hook</b>=<i>command</i></dt> 
<dd>Execute arbitrary <i>command</i>s after the Essential:yes packages have been extracted but before installing them. See section <b>HOOKS</b> for more information. <p>Example: Install busybox symlinks</p>  <pre>    --extract-hook='chroot &quot;$1&quot; /bin/busybox --install -s'
    </pre> </dd> 
<dt><b>--essential-hook</b>=<i>command</i></dt> 
<dd>Execute arbitrary <i>command</i>s after the Essential:yes packages have been installed but before installing the remaining packages. The hook is not executed for the <b>extract</b> and <b>custom</b> variants. See section <b>HOOKS</b> for more information. <p>Example: Enable unattended upgrades</p>  <pre>    --essential-hook='echo unattended-upgrades
        unattended-upgrades/enable_auto_updates boolean true
        | chroot &quot;$1&quot; debconf-set-selections'
    </pre> <p>Example: Select Europe/Berlin as the timezone</p>  <pre>    --essential-hook='echo tzdata tzdata/Areas select Europe
        | chroot &quot;$1&quot; debconf-set-selections'
    --essential-hook='echo tzdata tzdata/Zones/Europe select Berlin
        | chroot &quot;$1&quot; debconf-set-selections'
    </pre> </dd> 
<dt><b>--customize-hook</b>=<i>command</i></dt> 
<dd>Execute arbitrary <i>command</i>s after the chroot is set up and all packages got installed but before final cleanup actions are carried out. See section <b>HOOKS</b> for more information. <p>Example: Add a user without a password</p>  <pre>    --customize-hook='chroot &quot;$1&quot; useradd --home-dir /home/user
        --create-home user'
    --customize-hook='chroot &quot;$1&quot; passwd --delete user'
    </pre> <p>Example: set up <i>/etc/hostname</i> and <i>/etc/hosts</i></p>  <pre>    --customize-hook='echo host &gt; &quot;$1/etc/hostname&quot;'
    --customize-hook='echo &quot;127.0.0.1 localhost host&quot; &gt; &quot;$1/etc/hosts&quot;'
    </pre> <p>Example: to mimic <b>debootstrap</b> behaviour, <b>mmdebstrap</b> copies from the host. Remove them in a <b>--customize-hook</b> to make the chroot reproducible across multiple hosts:</p>  <pre>    --customize-hook='rm &quot;$1&quot;/etc/resolv.conf'
    --customize-hook='rm &quot;$1&quot;/etc/hostname'
    </pre> </dd> 
<dt><b>--hook-directory</b>=<i>directory</i></dt> 
<dd>Execute scripts in <i>directory</i> with filenames starting with &quot;setup&quot;, &quot;extract&quot;, &quot;essential&quot; or &quot;customize&quot;, at the respective stages during an mmdebstrap run. The files must be marked executable. Their extension is ignored. Subdirectories are not traversed. This option is a short-hand for specifying the remaining four hook options individually for each file in the directory. If there are more than one script for a stage, then they are added alphabetically. This is useful in cases, where a user wants to run the same hooks frequently. For example, given a directory &quot;./hooks&quot; with two scripts &quot;setup01-foo.sh&quot; and &quot;setup02-bar.sh&quot;, this call:  <pre>    mmdebstrap --customize=./scriptA --hook-dir=./hooks --setup=./scriptB
    </pre> <p>is equivalent to this call:</p>  <pre>    mmdebstrap --customize=./scriptA --setup=./hooks/setup01-foo.sh \
        --setup=./hooks/setup02-bar.sh --setup=./scriptB
    </pre> <p>The option can be specified multiple times and scripts are added to the respective hooks in the order the options are given on the command line. Thus, if the scripts in two directories depend upon each other, the scripts must be placed into a common directory and be named such that they get added in the correct order.</p> <p>Example 1: Run mmdebstrap with eatmydata</p>  <pre>    --hook-dir=/usr/share/mmdebstrap/hooks/eatmydata
    </pre> <p>Example 2: Setup chroot for installing a sub-essential busybox-based chroot</p>  <pre>    --hook-dir=/usr/share/mmdebstrap/hooks/busybox
    </pre> <p>Example 3: Automatically mount all directories referenced by &quot;file://&quot; mirrors into the chroot</p>  <pre>    --hook-dir=/usr/share/mmdebstrap/hooks/file-mirror-automount
    </pre> </dd> 
<dt><b>--skip</b>=<i>stage</i>[,<i>stage</i>,...]</dt> 
<dd><b>mmdebstrap</b> tries hard to implement sensible defaults and will try to stop you before shooting yourself in the foot. This option is for when you are sure you know what you are doing and allows one to skip certain actions and safety checks. See section <b>OPERATION</b> for a list of possible arguments and their context. The option can be specified multiple times or you can separate multiple values by comma or whitespace.</dd> 
<dt><b>-q,--quiet</b>, <b>-s,--silent</b></dt> 
<dd>Do not write anything to standard error. If used together with <b>--verbose</b> or <b>--debug</b>, only the last option will take effect.</dd> 
<dt><b>-v,--verbose</b></dt> 
<dd>Instead of progress bars, write the dpkg and apt output directly to standard error. If used together with <b>--quiet</b> or <b>--debug</b>, only the last option will take effect.</dd> 
<dt><b>-d,--debug</b></dt> 
<dd>In addition to the output produced by <b>--verbose</b>, write detailed debugging information to standard error. Errors will print a backtrace. If used together with <b>--quiet</b> or <b>--verbose</b>, only the last option will take effect.</dd> 
<dt><b>--logfile</b>=<i>filename</i></dt> 
<dd>Instead of writing status information to standard error, write it into the file given by <i>filename</i>.</dd>
</dl> <h2>MODES</h2>
<p>Creating a Debian chroot requires not only permissions for running chroot but also the ability to create files owned by the superuser. The selected mode decides which way this is achieved.</p>
<dl> 
<dt><b>auto</b></dt> 
<dd>This mode automatically selects a fitting mode. If the effective user id is the one of the superuser, then the <b>sudo</b> mode is chosen. Otherwise, the <b>unshare</b> mode is picked if <i>/etc/subuid</i> and <i>/etc/subgid</i> are set up correctly. Should that not be the case and if the fakechroot binary exists, the <b>fakechroot</b> mode is chosen.</dd> 
<dt><b>sudo</b>, <b>root</b></dt> 
<dd>This mode directly executes chroot and is the same mode of operation as is used by debootstrap. It is the only mode that can directly create a directory chroot with the right permissions. If the chroot directory is not accessible by the _apt user, then apt sandboxing will be automatically disabled. This mode needs to be able to mount and thus requires &quot;CAP_SYS_ADMIN&quot;.</dd> 
<dt><b>unshare</b></dt> 
<dd>When used as a normal (not root) user, this mode uses Linux user namespaces to allow unprivileged use of chroot and creation of files that appear to be owned by the superuser inside the unshared namespace. A tarball created in this mode will be bit-by-bit identical to a tarball created with the <b>root</b> mode. With this mode, the only binaries that will run as the root user will be <b><a href="/docs/linux/man/1-newuidmap/">newuidmap</a></b>(1) and <b><a href="/docs/linux/man/1-newgidmap/">newgidmap</a></b>(1) via their setuid bit. Running those successfully requires <i>/etc/subuid</i> and <i>/etc/subgid</i> to have an entry for your username. This entry was usually created by <b><a href="/docs/linux/man/8-adduser/">adduser</a></b>(8) already. <p>The unshared user will not automatically have access to the same files as you do. This is intentional and an additional security against unintended changes to your files that could theoretically result from running <b>mmdebstrap</b> and package maintainer scripts. To copy files in and out of the chroot, either use globally readable or writable directories or use special hooks like <b>copy-in</b> and <b>copy-out</b>.</p> <p>Besides the user namespace, the mount, pid (process ids), uts (hostname) and ipc namespaces will be unshared as well. See the man pages of <b><a href="/docs/linux/man/7-namespaces/">namespaces</a></b>(7) and <b><a href="/docs/linux/man/2-unshare/">unshare</a></b>(2) as well as the manual pages they are linking to.</p> <p>A directory chroot created with this mode will end up with wrong ownership information (seen from outside the unshared user namespace). For correct ownership information, the directory must be accessed from a user namespace with the right subuid/subgid offset, like so:</p>  <pre>    $ lxc-usernsexec -- lxc-unshare -s 'MOUNT|PID|UTSNAME|IPC' -- \
    &gt; /usr/sbin/chroot ./debian-rootfs /bin/bash
    </pre> <p>Or without LXC:</p>  <pre>    $ mmdebstrap --unshare-helper /usr/sbin/chroot ./debian-rootfs /bin/bash
    </pre> <p>Or without mmdebstrap:</p>  <pre>    $ unshare --map-auto --map-user=65536 --map-group=65536 --keep-caps -- \
    &gt; /usr/sbin/chroot ./debian-rootfs /bin/bash
    </pre> <p>The above uses &quot;--map-auto&quot; to map the block of user/group ids for the effective user/group to a block starting at user/group ID 0. We also want to map the current effective user/group ID into the subuid/subgid range using &quot;--map-user&quot; and &quot;--map-group&quot;, respectively. But if that uid/gid overlaps with the respective range, a &quot;hole&quot; will be removed from the mapping by the <b><a href="/docs/linux/man/1-unshare/">unshare</a></b>(1) utility and the remaining uid/gid values will get shifted. Thus, we map the current effective user/group ID to the highest possible uid/gid, putting them at the end. Since that means that the user/group will be &quot;nobody&quot; and not &quot;root&quot; inside the namespace, &quot;--keep-caps&quot; propagate permitted capabilities into the ambient set and thus give the user &quot;CAP_DAC_OVERRIDE&quot; and other capabilities that it would've had. The following does <b>NOT</b> work:</p>  <pre>    $ unshare --map-root-user --map-auto ...            # or equavalient:
    $ unshare --map-user=0 --map-group=0 --map-users=auto --map-groups=auto ...
    </pre> <p>Using the format of <b><a href="/docs/linux/man/1-lxc-usernsexec/">lxc-usernsexec</a></b>(1), these options will result in the following mapping:</p>  <pre>    0:$UID:1 + 1:$SUBUIDBASE:65535
    </pre> <p>So a hole is punched in the automatically mapped range at the very beginning to make space for the user id of the current user as root inside the namespace and the remaining uids are shifted. With &quot;--map-user=65536&quot; the mapping is as follows and places the current user at the end of the range, preventing any shifting:</p>  <pre>    0:$SUBUIDBASE:65536 + 65536:$UID:1
    </pre> <p>Lastly, if you don't mind using superuser privileges and have systemd-nspawn available and you know your subuid/subgid offset (100000 in this example):</p>  <pre>    $ sudo systemd-nspawn --private-users=100000 \
    &gt; --directory=./debian-rootfs /bin/bash
    </pre> <p>A directory created in <b>unshare</b> mode cannot be removed the normal way. Instead, use something like this:</p>  <pre>    $ unshare --map-root-user --map-auto rm -rf ./debian-rootfs
    </pre> <p>The above <b><a href="/docs/linux/man/1-unshare/">unshare</a></b>(1) command will map user and group ids into different ranges compared to the mapping used by <b>mmdebstrap</b> (effectively shifting them one up) but it will provide the required capabilities for the removal operation.</p> <p>If this mode is used as the root user, the user namespace is not unshared (but the mount namespace and other still are) and created directories will have correct ownership information. This is also useful in cases where the root user wants the benefits of an unshared mount namespace to prevent accidentally messing up the system.</p> </dd> 
<dt><b>fakeroot</b>, <b>fakechroot</b></dt> 
<dd>This mode will exec <b>mmdebstrap</b> again under &quot;fakechroot fakeroot&quot;. A directory chroot created with this mode will end up with wrong permissions. If you need a directory then run <b>mmdebstrap</b> under &quot;fakechroot fakeroot -s fakeroot.env&quot; and use &quot;fakeroot.env&quot; later when entering the chroot with &quot;fakechroot fakeroot -i fakeroot.env chroot ...&quot;. This mode will not work if maintainer scripts are unable to handle &quot;LD_PRELOAD&quot; correctly like the package <b>initramfs-tools</b> until version 0.132. This mode will also not work with a different libc inside the chroot than on the outside. See the section <b>LIMITATIONS</b> in <b><a href="/docs/linux/man/1-fakechroot/">fakechroot</a></b>(1).</dd> 
<dt><b>chrootless</b></dt> 
<dd>Uses the dpkg option &quot;--force-script-chrootless&quot; to install packages into <i>TARGET</i> without dpkg and apt inside <i>TARGET</i> but using apt and dpkg from the machine running <b>mmdebstrap</b>. Maintainer scripts are run without chrooting into <i>TARGET</i> and rely on their dependencies being installed on the machine running <b>mmdebstrap</b>. Only very few packages support this mode. Namely, as of 2022, not all essential packages support it. See https://wiki.debian.org/Teams/Dpkg/Spec/InstallBootstrap or the dpkg-root-support usertag of debian-dpkg@lists.debian.org in the Debian bug tracking system. <b>WARNING</b>: if this option is used carelessly with packages that do not support &quot;DPKG_ROOT&quot;, this mode can result in undesired changes to the system running <b>mmdebstrap</b> because maintainer-scripts will be run without <b><a href="/docs/linux/man/1-chroot/">chroot</a></b>(1). Make sure to run this mode without superuser privileges and/or inside a throw-away chroot environment like so:  <pre>    mmdebstrap --variant=apt --include=mmdebstrap \
        --customize-hook='chroot &quot;$1&quot; mmdebstrap --mode=chrootless
                          --variant=apt unstable chrootless.tar' \
        --customize-hook='copy-out chrootless.tar .' unstable /dev/null
    </pre> </dd>
</dl> <h2>VARIANTS</h2>
<p>All package sets also include the direct and indirect hard dependencies (but not recommends) of the selected package sets. The variants <b>minbase</b>, <b>buildd</b> and <b>-</b>, resemble the package sets that debootstrap would install with the same <i>--variant</i> argument. The release with a name matching the <i>SUITE</i> argument as well as the native architecture will be used to determine the &quot;Essential:yes&quot; and priority values. To select packages with matching priority from any suite, specify the empty string for <i>SUITE</i>. The default variant is <b>debootstrap</b>.</p>
<dl> 
<dt><b>extract</b></dt> 
<dd>Installs nothing by default (not even &quot;Essential:yes&quot; packages). Packages given by the &quot;--include&quot; option are extracted but will not be installed.</dd> 
<dt><b>custom</b></dt> 
<dd>Installs nothing by default (not even &quot;Essential:yes&quot; packages). Packages given by the &quot;--include&quot; option will be installed. If another mode than <b>chrootless</b> was selected and dpkg was not part of the included package set, then this variant will fail because it cannot configure the packages.</dd> 
<dt><b>essential</b></dt> 
<dd>&quot;Essential:yes&quot; packages. If <i>SUITE</i> is a non-empty string, then only packages from the archive with suite or codename matching <i>SUITE</i> will be considered for selection of &quot;Essential:yes&quot; packages.</dd> 
<dt><b>apt</b></dt> 
<dd>The <b>essential</b> set plus apt. It is roughly equivalent to running mmdebstrap with  <pre>    --variant=essential --include=&quot;apt&quot;
    </pre> </dd> 
<dt><b>buildd</b></dt> 
<dd>The <b>essential</b> set plus apt and build-essential. It is roughly equivalent to running mmdebstrap with  <pre>    --variant=essential --include=&quot;apt,build-essential&quot;
    </pre> </dd> 
<dt><b>required</b>, <b>minbase</b></dt> 
<dd>The <b>essential</b> set plus all packages with Priority:required. It is roughly equivalent to running mmdebstrap with  <pre>    --variant=essential --include=&quot;?priority(required)&quot;
    </pre> </dd> 
<dt><b>important</b>, <b>debootstrap</b>, <b>-</b></dt> 
<dd>The <b>required</b> set plus all packages with Priority:important. This is the default of debootstrap. It is roughly equivalent to running mmdebstrap with  <pre>    --variant=essential --include=&quot;~prequired|~pimportant&quot;
    </pre> </dd> 
<dt><b>standard</b></dt> 
<dd>The <b>important</b> set plus all packages with Priority:standard. It is roughly equivalent to running mmdebstrap with  <pre>    --variant=essential --include=&quot;~prequired|~pimportant|~pstandard&quot;
    </pre> </dd>
</dl> <h2>FORMATS</h2>
<p>The output format of <b>mmdebstrap</b> is specified using the <b>--format</b> option. Without that option the default format is <i>auto</i>. The following formats exist:</p>
<dl> 
<dt><b>auto</b></dt> 
<dd>When selecting this format (the default), the actual format will be inferred from the <i>TARGET</i> positional argument. If <i>TARGET</i> was not specified, then the <b>tar</b> format will be chosen. If <i>TARGET</i> happens to be <i>/dev/null</i> or if standard output is <i>/dev/null</i>, then the <b>null</b> format will be chosen. If <i>TARGET</i> is an existing directory, and does not equal to &quot;-&quot;, then the <b>directory</b> format will be chosen. If <i>TARGET</i> ends with &quot;.tar&quot; or with one of the filename extensions listed in the section <b>COMPRESSION</b>, or if <i>TARGET</i> equals &quot;-&quot;, or if <i>TARGET</i> is a named pipe (fifo) or if <i>TARGET</i> is a character special file, then the <b>tar</b> format will be chosen. If <i>TARGET</i> ends with &quot;.squashfs&quot; or &quot;.sqfs&quot;, then the <b>squashfs</b> format will be chosen. If <i>TARGET</i> ends with &quot;.ext2&quot; then the <b>ext2</b> format will be chosen. If <i>TARGET</i> ends with &quot;.ext4&quot; then the <b>ext4</b> format will be chosen. If none of these conditions apply, the <b>directory</b> format will be chosen.</dd> 
<dt><b>directory</b>, <b>dir</b></dt> 
<dd>A chroot directory will be created in <i>TARGET</i>. If the directory already exists, it must either be empty or only contain an empty &quot;lost+found&quot; directory. The special <i>TARGET</i> &quot;-&quot; does not work with this format because a directory cannot be written to standard output. If you need your directory be named &quot;-&quot;, then just explicitly pass the relative path to it like <i>./-</i>. If a directory is chosen as output in any other mode than <b>sudo</b>, then its contents will have wrong ownership information and special device files will be missing. Refer to the section <b>MODES</b> for more information.</dd> 
<dt><b>tar</b></dt> 
<dd>A temporary chroot directory will be created in $TMPDIR or <i>/tmp</i> if $TMPDIR is not set. A tarball of that directory will be stored in <i>TARGET</i> or sent to standard output if <i>TARGET</i> was omitted or if <i>TARGET</i> equals &quot;-&quot;. If <i>TARGET</i> ends with one of the filename extensions listed in the section <b>COMPRESSION</b>, then a compressed tarball will be created. The tarball will be in POSIX 1003.1-2001 (pax) format and will contain extended attributes. To preserve the extended attributes, you have to pass <b>--xattrs</b> <b>--xattrs-include='*'</b> to tar when extracting the tarball.</dd> 
<dt><b>squashfs</b>, <b>sqfs</b></dt> 
<dd>A temporary chroot directory will be created in $TMPDIR or <i>/tmp</i> if $TMPDIR is not set. A tarball of that directory will be piped to the &quot;tar2sqfs&quot; utility, which will create an xz compressed squashfs image with a blocksize of 1048576 bytes in <i>TARGET</i>. The special <i>TARGET</i> &quot;-&quot; does not work with this format because &quot;tar2sqfs&quot; can only write to a regular file. If you need your squashfs image be named &quot;-&quot;, then just explicitly pass the relative path to it like <i>./-</i>. The &quot;tar2sqfs&quot; tool only supports a limited set of extended attribute prefixes. Therefore, extended attributes are disabled in the resulting image. If you need them, create a tarball first and remove the extended attributes from its pax headers. Refer to the <b>EXAMPLES</b> section for how to achieve this.</dd> 
<dt><b>ext2</b></dt> 
<dd>A temporary chroot directory will be created in $TMPDIR or <i>/tmp</i> if $TMPDIR is not set. A tarball of that directory will be piped to the &quot;genext2fs&quot; utility, which will create an ext2 image that will be approximately 90% full in <i>TARGET</i>. The special <i>TARGET</i> &quot;-&quot; does not work with this format because &quot;genext2fs&quot; can only write to a regular file. If you need your ext2 image be named &quot;-&quot;, then just explicitly pass the relative path to it like <i>./-</i>. To convert the result to an ext3 image, use &quot;tune2fs -O has_journal TARGET&quot; and to convert it to ext4, use &quot;tune2fs -O extents,uninit_bg,dir_index,has_journal TARGET&quot;. <p><b>CAUTION</b>: the ext2 format does not support timestamps beyond 2038 January 19, does not support sub-second precision timestamps and does not support extended attributes. Its inode size of 128 prevents adding these features with tune2fs later on.</p> </dd> 
<dt><b>ext4</b></dt> 
<dd>A temporary chroot directory will be created in $TMPDIR or <i>/tmp</i> if $TMPDIR is not set. A tarball of that directory will be piped to the &quot;mke2fs&quot; utility, which will create an ext4 image that will be approximately 90% full in <i>TARGET</i>. The special <i>TARGET</i> &quot;-&quot; does not work with this format because &quot;mke2fs&quot; can only write to a regular file. If you need your ext4 image be named &quot;-&quot;, then just explicitly pass the relative path to it like <i>./-</i>. If &quot;SOURCE_DATE_EPOCH&quot; is set, the filesystem UUID and hash_seed will be set to a UUID derived from SOURCE_DATE_EPOCH to create reproducible images.</dd> 
<dt><b>null</b></dt> 
<dd>A temporary chroot directory will be created in $TMPDIR or <i>/tmp</i> if $TMPDIR is not set. After the bootstrap is complete, the temporary chroot will be deleted without being part of the output. This is most useful when the desired artifact is generated inside the chroot and it is transferred using special hooks such as <b>sync-out</b>. It is also useful in situations where only the exit code or stdout or stderr of a process run in a hook is of interest.</dd>
</dl> <h2>HOOKS</h2>
<p>This section describes properties of the hook options <b>--setup-hook</b>, <b>--extract-hook</b>, <b>--essential-hook</b> and <b>--customize-hook</b> which are common to all four of them. Any information specific to each hook is documented under the specific hook options in the section <b>OPTIONS</b>.</p>
<p>The options can be specified multiple times and the commands are executed in the order in which they are given on the command line. There are four different types of hook option arguments. If the argument passed to the hook option starts with &quot;copy-in&quot;, &quot;copy-out&quot;, &quot;tar-in&quot;, &quot;tar-out&quot;, &quot;upload&quot; or &quot;download&quot; followed by a space, then the hook is interpreted as a special hook. Otherwise, if <i>command</i> is an existing executable file from $PATH or if <i>command</i> does not contain any shell metacharacters, then <i>command</i> is directly exec-ed with the path to the chroot directory passed as the first argument. Otherwise, <i>command</i> is executed under <i>sh</i> and the chroot directory can be accessed via <i>$1</i><i></i>. Background (daemon) processes spawned in a hook are not guaranteed to persist beyond the hook that created them.</p>
<p>Most environment variables set by <b>mmdebstrap</b> (like &quot;DEBIAN_FRONTEND&quot;, &quot;LC_ALL&quot; and &quot;PATH&quot;) are preserved. Most notably, &quot;APT_CONFIG&quot; is being unset. If you need the path to &quot;APT_CONFIG&quot; as written by mmdebstrap it can be found in the &quot;MMDEBSTRAP_APT_CONFIG&quot; environment variable. All environment variables set by the user are preserved, except for &quot;TMPDIR&quot; which is cleared. See section <b>TMPDIR</b>. Furthermore, &quot;MMDEBSTRAP_MODE&quot; will store the mode set by <b>--mode</b>, &quot;MMDEBSTRAP_FORMAT&quot; stores the format chosen by <b>--format</b>, &quot;MMDEBSTRAP_HOOK&quot; stores which hook is currently run (setup, extract, essential, customize), &quot;MMDEBSTRAP_ARGV0&quot; stores the name of the binary with which <b>mmdebstrap</b> was executed and &quot;MMDEBSTRAP_VERBOSITY&quot; stores the numerical verbosity level (0 for no output, 1 for normal, 2 for verbose and 3 for debug output). The &quot;MMDEBSTRAP_INCLUDE&quot; variable stores the list of packages, apt patterns or file paths given by the <b>--include</b> option, separated by a comma and with commas and percent signs in the option values urlencoded. If <i>SUITE</i> name was supplied, it's stored in &quot;MMDEBSTRAP_SUITE&quot;.</p>
<p>In special hooks, the paths inside the chroot are relative to the root directory of the chroot. The path on the outside is relative to current directory of the original <b>mmdebstrap</b> invocation. The path inside the chroot must already exist. Paths outside the chroot are created as necessary.</p>
<p>In <b>fakechroot</b> mode, &quot;tar&quot;, or &quot;sh&quot; and &quot;cat&quot; have to be run inside the chroot or otherwise, symlinks will be wrongly resolved and/or permissions will be off. This means that the special hooks might fail in <b>fakechroot</b> mode for the <b>setup</b> hook or for the <b>extract</b> and <b>custom</b> variants if no &quot;tar&quot; or &quot;sh&quot; and &quot;cat&quot; is available inside the chroot.</p>
<dl> 
<dt><b>copy-out</b> <i>pathinside</i> [<i>pathinside</i> ...] <i>pathoutside</i></dt> 
<dd>Recursively copies one or more files and directories recursively from <i>pathinside</i> inside the chroot to <i>pathoutside</i> outside of the chroot.</dd> 
<dt><b>copy-in</b> <i>pathoutside</i> [<i>pathoutside</i> ...] <i>pathinside</i></dt> 
<dd>Recursively copies one or more files and directories into the chroot into, placing them into <i>pathinside</i> inside of the chroot.</dd> 
<dt><b>sync-out</b> <i>pathinside</i> <i>pathoutside</i></dt> 
<dd>Recursively copy everything inside <i>pathinside</i> inside the chroot into <i>pathoutside</i>. In contrast to <b>copy-out</b>, this command synchronizes the content of <i>pathinside</i> with the content of <i>pathoutside</i> without deleting anything from <i>pathoutside</i> but overwriting content as necessary. Use this command over <b>copy-out</b> if you don't want to create a new directory outside the chroot but only update the content of an existing directory.</dd> 
<dt><b>sync-in</b> <i>pathoutside</i> <i>pathinside</i></dt> 
<dd>Recursively copy everything inside <i>pathoutside</i> into <i>pathinside</i> inside the chroot. In contrast to <b>copy-in</b>, this command synchronizes the content of <i>pathoutside</i> with the content of <i>pathinside</i> without deleting anything from <i>pathinside</i> but overwriting content as necessary. Use this command over <b>copy-in</b> if you don't want to create a new directory inside the chroot but only update the content of an existing directory.</dd> 
<dt><b>tar-in</b> <i>outside.tar</i> <i>pathinside</i></dt> 
<dd>Unpacks a tarball <i>outside.tar</i> from outside the chroot into a certain location <i>pathinside</i> inside the chroot. In <b>unshare</b> mode, device nodes cannot be created. To ignore device nodes in tarballs, use <b>--skip=tar-in/mknod</b>.</dd> 
<dt><b>tar-out</b> <i>pathinside</i> <i>outside.tar</i></dt> 
<dd>Packs the path <i>pathinside</i> from inside the chroot into a tarball, placing it into a certain location <i>outside.tar</i> outside the chroot. To emulate behaviour of &quot;cp&quot; and to provide control over the path which gets put into the tarball, a chdir() is performed to the dirname() of <i>pathinside</i> and then the basename() of <i>pathinside</i> is packaged as a tarball. For example, if <i>pathinside</i> is &quot;/boot/.&quot; then first a chdir() into &quot;/boot&quot; will be performed before packing up the contents of &quot;.&quot; inside &quot;/boot&quot;.</dd> 
<dt><b>download</b> <i>fileinside</i> <i>fileoutside</i></dt> 
<dd>Copy the file given by <i>fileinside</i> from inside the chroot to outside the chroot as <i>fileoutside</i>. In contrast to <b>copy-out</b>, this command only handles files and not directories. To copy a directory recursively out of the chroot, use <b>copy-out</b> or <b>tar-out</b>. Its advantage is, that by being able to specify the full path on the outside, including the filename, the file on the outside can have a different name from the file on the inside. In contrast to <b>copy-out</b> and <b>tar-out</b>, this command follows symlinks.</dd> 
<dt><b>upload</b> <i>fileoutside</i> <i>fileinside</i></dt> 
<dd>Copy the file given by <i>fileoutside</i> from outside the chroot to inside the chroot as <i>fileinside</i>. In contrast to <b>copy-in</b>, this command only handles files and not directories. To copy a directory recursively into the chroot, use <b>copy-in</b> or <b>tar-in</b>. Its advantage is, that by being able to specify the full path on the inside, including the filename, the file on the inside can have a different name from the file on the outside. In contrast to <b>copy-in</b> and <b>tar-in</b>, permission and ownership information will not be retained.</dd>
</dl> <h2>OPERATION</h2>
<p>This section gives an overview of the different steps to create a chroot. At its core, what <b>mmdebstrap</b> does can be put into a 14 line shell script:</p>

<pre>    mkdir -p &quot;$2/etc/apt&quot; &quot;$2/var/cache&quot; &quot;$2/var/lib&quot;
    cat &lt;&lt; END &gt; &quot;$2/apt.conf&quot;
    Apt::Architecture &quot;$(dpkg --print-architecture)&quot;;
    Apt::Architectures &quot;$(dpkg --print-architecture)&quot;;
    Dir &quot;$(cd &quot;$2&quot; &amp;&amp; pwd)&quot;;
    Dir::Etc::Trusted &quot;$(eval &quot;$(apt-config shell v Dir::Etc::Trusted/f)&quot;; printf %s &quot;$v&quot;)&quot;;
    Dir::Etc::TrustedParts &quot;$(eval &quot;$(apt-config shell v Dir::Etc::TrustedParts/d)&quot;; printf %s &quot;$v&quot;)&quot;;
    END
    echo &quot;deb http://deb.debian.org/debian/ $1 main&quot; &gt; &quot;$2/etc/apt/sources.list&quot;
    APT_CONFIG=&quot;$2/apt.conf&quot; apt-get update
    APT_CONFIG=&quot;$2/apt.conf&quot; apt-get --yes --download-only install '?essential'
    for f in &quot;$2&quot;/var/cache/apt/archives/*.deb; do dpkg-deb --extract &quot;$f&quot; &quot;$2&quot;; done
    chroot &quot;$2&quot; sh -c &quot;dpkg --install --force-depends /var/cache/apt/archives/*.deb&quot;
</pre>
<p>The additional complexity of <b>mmdebstrap</b> is to support operation without superuser privileges, bit-by-bit reproducible output, hooks and foreign architecture support.</p>
<p>The remainder of this section explains what <b>mmdebstrap</b> does step-by-step.</p>
<dl> 
<dt><b>check</b></dt> 
<dd>Upon startup, several checks are carried out, like:</dd>
</dl> <ul> <li>whether required utilities (apt, dpkg, tar) are installed</li> <li>which mode to use and whether prerequisites are met</li> <li>do not allow chrootless mode as root (without fakeroot) unless inside a chroot. This check can be disabled using <b>--skip=check/chrootless</b></li> <li>whether the requested architecture can be executed (requires arch-test) using qemu binfmt_misc support. This requires arch-test and can be disabled using <b>--skip=check/qemu</b></li> <li>how the apt sources can be assembled from <i>SUITE</i>, <i>MIRROR</i> and <b>--components</b> and/or from standard input as deb822 or one-line format and whether the required GPG keys exist.</li> <li>which output format to pick depending on the <b>--format</b> argument or name of <i>TARGET</i> or its type.</li> <li>whether the output directory is empty. This check can be disabled using <b>--skip=check/empty</b></li> <li>whether adding a &quot;signed-by&quot; to &quot;apt/sources.list&quot; is necessary. This requires gpg and can be disabled using <b>--skip=check/signed-by</b></li>
</ul> 
<dl> 
<dt><b>setup</b></dt> 
<dd>The following tasks are carried out unless <b>--skip=setup</b> is used:</dd>
</dl> <ul> <li>create required directories</li> <li>write out the temporary apt config file</li> <li>populates <i>/etc/apt/apt.conf.d/99mmdebstrap</i> and <i>/etc/dpkg/dpkg.cfg.d/99mmdebstrap</i> with config options from <b>--aptopt</b> and <b>--dpkgopt</b>, respectively</li> <li>write out <i>/etc/apt/sources.list</i></li> <li>copy over <i>/etc/resolv.conf</i> and <i>/etc/hostname</i></li> <li>populate <i>/dev</i> if mknod is possible</li>
</ul> 
<dl> 
<dt><b>setup-hook</b></dt> 
<dd>Run <b>--setup-hook</b> options and all <i>setup*</i> scripts in <b>--hook-dir</b>.</dd> 
<dt><b>update</b></dt> 
<dd>Runs &quot;apt-get update&quot; using the temporary apt configuration file created in the <b>setup</b> step. This can be disabled using <b>--skip=update</b>.</dd> 
<dt><b>download</b></dt> 
<dd>In the <b>extract</b> and <b>custom</b> variants, &quot;apt-get install&quot; is used to download all the packages requested via the <b>--include</b> option. In the remaining variants, apt patterns are used to find the &quot;Essential:yes&quot; packages from the native architecture. If <i>SUITE</i> is a non-empty string, then only packages from the archive with suite or codename matching <i>SUITE</i> will be considered for selection of &quot;Essential:yes&quot; packages.</dd> 
<dt><b>mount</b></dt> 
<dd>Mount relevant device nodes, <i>/proc</i> and <i>/sys</i> into the chroot and unmount them afterwards. This can be disabled using <b>--skip=chroot/mount</b> or specifically by <b>--skip=chroot/mount/dev</b>, <b>--skip=chroot/mount/proc</b> and <b>--skip=chroot/mount/sys</b>, respectively. <b>mmdebstrap</b> will disable running services by temporarily moving <i>/usr/sbin/policy-rc.d</i> and <i>/usr/sbin/start-stop-daemon</i> if they exist. This can be disabled with <b>--skip=chroot/policy-rc.d</b> and <b>--skip=chroot/start-stop-daemon</b>, respectively.</dd> 
<dt><b>extract</b></dt> 
<dd>Extract the downloaded packages into the rootfs.</dd> 
<dt><b>prepare</b></dt> 
<dd>In <b>fakechroot</b> mode, environment variables &quot;LD_LIBRARY_PATH&quot; will be set up correctly. For foreign <b>fakechroot</b> environments, &quot;LD_LIBRARY_PATH&quot; and &quot;QEMU_LD_PREFIX&quot; are set up accordingly. This step is not carried out in <b>extract</b> mode and neither for the <b>chrootless</b> variant.</dd> 
<dt><b>extract-hook</b></dt> 
<dd>Run <b>--extract-hook</b> options and all <i>extract*</i> scripts in <b>--hook-dir</b>.</dd> 
<dt><b>essential</b></dt> 
<dd>Uses &quot;dpkg --install&quot; to properly install all packages that have been extracted before. Removes all packages downloaded in the <b>download</b> step, except those which were present in <i>/var/cache/apt/archives/</i> before (if any). This can be disabled using <b>--skip=essential/unlink</b>. This step is not carried out in <b>extract</b> mode.</dd> 
<dt><b>essential-hook</b></dt> 
<dd>Run <b>--essential-hook</b> options and all <i>essential*</i> scripts in <b>--hook-dir</b>. This step is not carried out in <b>extract</b> mode.</dd> 
<dt><b>install</b></dt> 
<dd>Install the apt package into the chroot, if necessary and then run apt from inside the chroot to install all remaining packages. This step is not carried out in <b>extract</b> mode.</dd> 
<dt><b>customize-hook</b></dt> 
<dd>Run <b>--customize-hook</b> options and all <i>customize*</i> scripts in <b>--hook-dir</b>. This step is not carried out in <b>extract</b> mode.</dd> 
<dt><b>unmount</b></dt> 
<dd>Unmount everything that was mounted during the <b>mount</b> stage and restores <i>/usr/sbin/policy-rc.d</i> and <i>/usr/sbin/start-stop-daemon</i> if necessary.</dd> 
<dt><b>zombie-reaping</b></dt> 
<dd>Wait for (reap) still running processes (background processes or zombie processes), unless <b>--skip=zombie-reaping</b> is used.</dd> 
<dt><b>cleanup</b></dt> 
<dd>Performs cleanup tasks, unless <b>--skip=cleanup</b> is used:</dd>
</dl> <ul> <li>Removes the package lists (unless <b>--skip=cleanup/apt/lists</b>) and apt cache (unless <b>--skip=cleanup/apt/cache</b>). Both removals can be disabled by using <b>--skip=cleanup/apt</b>.</li> <li>Remove all files that were put into the chroot for setup purposes, like <i>/etc/apt/apt.conf.d/00mmdebstrap</i> and the temporary apt config. This can be disabled using <b>--skip=cleanup/mmdebstrap</b>.</li> <li>Remove files that make the result unreproducible and write the empty string to /etc/machine-id if it exists. This can be disabled using <b>--skip=cleanup/reproducible</b>. Note that this will not remove files that make the result unreproducible on machines with differing <i>/etc/resolv.conf</i> or <i>/etc/hostname</i>. Use a <b>--customize-hook</b> to make those two files reproducible across multiple hosts. See section &quot;SOURCE_DATE_EPOCH&quot; for more information. The following files will be removed:</li>
</ul> <ul> <li><i>/var/log/dpkg.log</i></li> <li><i>/var/log/apt/history.log</i></li> <li><i>/var/log/apt/term.log</i></li> <li><i>/var/log/alternatives.log</i></li> <li><i>/var/cache/ldconfig/aux-cache</i></li> <li><i>/var/log/apt/eipp.log.xz</i></li> <li><i>/var/lib/dbus/machine-id</i></li>
</ul> 
<ul> <li>Remove everything in <i>/run</i> inside the chroot. This can be disabled using <b>--skip=cleanup/run</b>.</li> <li>Remove everything in <i>/tmp</i> inside the chroot. This can be disabled using <b>--skip=cleanup/tmp</b>.</li>
</ul> 
<dl> 
<dt><b>output</b></dt> 
<dd>For formats other than <b>directory</b>, pack up the temporary chroot directory into a tarball, ext2 image, ext4 image or squashfs image and delete the temporary chroot directory. <p>If <b>--skip=output/dev</b> is added, the resulting chroot will not contain the device nodes, directories and symlinks that <b>debootstrap</b> creates but just an empty /dev as created by <b>base-files</b>.</p> <p>If <b>--skip=output/mknod</b> is added, the resulting chroot will not contain device nodes (neither block nor character special devices). This is useful if the chroot tarball is to be exatracted in environments where mknod does not function like in unshared user namespaces.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<p>Use like debootstrap:</p>

<pre>    $ sudo mmdebstrap unstable ./unstable-chroot
</pre>
<p>Without superuser privileges:</p>

<pre>    $ mmdebstrap unstable unstable-chroot.tar
</pre>
<p>With no command line arguments at all. The chroot content is entirely defined by a sources.list file on standard input.</p>

<pre>    $ mmdebstrap &lt; /etc/apt/sources.list &gt; unstable-chroot.tar
</pre>
<p>Since the tarball is output on stdout, members of it can be excluded using tar on-the-fly. For example the /dev directory can be removed from the final tarbal in cases where it is to be extracted by a non-root user who cannot create device nodes:</p>

<pre>    $ mmdebstrap unstable | tar --delete ./dev &gt; unstable-chroot.tar
</pre>
<p>Create a tarball for use with &quot;sbuild --chroot-mode=unshare&quot;:</p>

<pre>    $ mmdebstrap --variant=buildd unstable ~/.cache/sbuild/unstable-amd64.tar
</pre>
<p>Create a buildd tarball for EOL distro:</p>

<pre>    $ mmdebstrap --include=apt --variant=buildd --aptopt \
        'Apt::Key::gpgvcommand &quot;/usr/libexec/mmdebstrap/gpgvnoexpkeysig&quot;' \
        --aptopt='Acquire::Check-Valid-Until &quot;false&quot;' \
        --keyring=/usr/share/keyrings/debian-archive-removed-keys.gpg \
        --hook-dir=/usr/share/mmdebstrap/hooks/maybe-jessie-or-older \
        jessie ~/.cache/sbuild/jessie-arm64.tar \
        http://archive.debian.org/debian
</pre>
<p>Instead of a tarball, a squashfs image can be created:</p>

<pre>    $ mmdebstrap unstable unstable-chroot.squashfs
</pre>
<p>By default, <b>mmdebstrap</b> runs <b>tar2sqfs</b> with &quot;--no-skip --exportable --compressor xz --block-size 1048576&quot;. To choose a different set of options, and to filter out all extended attributes not supported by <b>tar2sqfs</b>, pipe the output of <b>mmdebstrap</b> into <b>tar2sqfs</b> manually like so:</p>

<pre>    $ mmdebstrap unstable \
        | mmtarfilter --pax-exclude='*' \
            --pax-include='SCHILY.xattr.user.*' \
            --pax-include='SCHILY.xattr.trusted.*' \
            --pax-include='SCHILY.xattr.security.*' \
        | tar2sqfs --quiet --no-skip --force --exportable --compressor xz \
            --block-size 1048576 unstable-chroot.squashfs
</pre>
<p>By default, debootstrapping a stable distribution will add mirrors for security and updates to the sources.list.</p>

<pre>    $ mmdebstrap stable stable-chroot.tar
</pre>
<p>If you don't want this behaviour, you can override it by manually specifying a mirror in various different ways:</p>

<pre>    $ mmdebstrap stable stable-chroot.tar http://deb.debian.org/debian
    $ mmdebstrap stable stable-chroot.tar &quot;deb http://deb.debian.org/debian stable main&quot;
    $ mmdebstrap stable stable-chroot.tar /path/to/sources.list
    $ mmdebstrap stable stable-chroot.tar - &lt; /path/to/sources.list
</pre>
<p>Drop locales (but not the symlink to the locale name alias database), translated manual packages (but not the untranslated ones), and documentation (but not copyright and Debian changelog).</p>

<pre>    $ mmdebstrap --variant=essential \
        --dpkgopt='path-exclude=/usr/share/man/*' \
        --dpkgopt='path-include=/usr/share/man/man[1-9]/*' \
        --dpkgopt='path-exclude=/usr/share/locale/*' \
        --dpkgopt='path-include=/usr/share/locale/locale.alias' \
        --dpkgopt='path-exclude=/usr/share/doc/*' \
        --dpkgopt='path-include=/usr/share/doc/*/copyright' \
        --dpkgopt='path-include=/usr/share/doc/*/changelog.Debian.*' \
        unstable debian-unstable.tar
</pre>
<p>Create a bootable USB Stick that boots into a full Debian desktop:</p>

<pre>    $ mmdebstrap --aptopt='Apt::Install-Recommends &quot;true&quot;' --customize-hook \
        'chroot &quot;$1&quot; adduser --comment user --disabled-password user' \
        --customize-hook='echo 'user:live' | chroot &quot;$1&quot; chpasswd' \
        --customize-hook='echo host &gt; &quot;$1/etc/hostname&quot;' \
        --customize-hook='echo &quot;127.0.0.1 localhost host&quot; &gt; &quot;$1/etc/hosts&quot;' \
        --include=linux-image-amd64,task-desktop unstable debian-unstable.tar
    $ cat &lt;&lt; END &gt; extlinux.conf
    &gt; default linux
    &gt; timeout 0
    &gt;
    &gt; label linux
    &gt; kernel /vmlinuz
    &gt; append initrd=/initrd.img root=LABEL=rootfs
    END
    # You can use $(sudo blockdev --getsize64 /dev/sdXXX) to get the right
    # image size for the target medium in bytes
    $ guestfish -N debian-unstable.img=disk:8G -- \
        part-disk /dev/sda mbr : \
        part-set-bootable /dev/sda 1 true : \
        mkfs ext4 /dev/sda1 : \
        set-label /dev/sda1 rootfs : \
        mount /dev/sda1 / : \
        tar-in debian-unstable.tar / xattrs:true : \
        upload /usr/lib/EXTLINUX/mbr.bin /boot/mbr.bin : \
        copy-file-to-device /boot/mbr.bin /dev/sda size:440 : \
        extlinux / : copy-in extlinux.conf / : sync : umount / : shutdown
    $ qemu-system-x86_64 -m 1G -enable-kvm debian-unstable.img
    $ sudo dd if=debian-unstable.img of=/dev/sdXXX status=progress
</pre>
<p>On architectures without extlinux you can also boot using grub2:</p>

<pre>    $ mmdebstrap --include=linux-image-amd64,grub2,systemd-sysv unstable fs.tar
    $ guestfish -N debian-unstable.img=disk:2G -- \
        part-disk /dev/sda mbr : \
        part-set-bootable /dev/sda 1 true : \
        mkfs ext4 /dev/sda1 : \
        set-label /dev/sda1 rootfs : \
        mount /dev/sda1 / : \
        tar-in fs.tar / xattrs:true : \
        command &quot;grub-install /dev/sda&quot; : \
        command update-grub : \
        sync : umount / : shutdown
    $ qemu-system-x86_64 -m 1G -enable-kvm debian-unstable.img
</pre>
<p>Build libdvdcss2.deb without installing installing anything or changing apt sources on the current system:</p>

<pre>    $ mmdebstrap --variant=apt --components=main,contrib --include=libdvd-pkg \
        --customize-hook='chroot $1 /usr/lib/libdvd-pkg/b-i_libdvdcss.sh' \
        | tar --extract --verbose --strip-components=4 \
            --wildcards './usr/src/libdvd-pkg/libdvdcss2_*_*.deb'
    $ ls libdvdcss2_*_*.deb
</pre>
<p>Use as replacement for autopkgtest-build-qemu and vmdb2 for all architectures supporting EFI booting (amd64, arm64, armhf, i386, riscv64), use a convenience wrapper around <b>mmdebstrap</b>:</p>

<pre>    $ mmdebstrap-autopkgtest-build-qemu unstable ./autopkgtest.img
</pre>
<p>Use as replacement for autopkgtest-build-qemu and vmdb2 on architectures supporting extlinux (amd64 and i386):</p>

<pre>    $ mmdebstrap --variant=important --include=linux-image-amd64 \
        --customize-hook='chroot &quot;$1&quot; passwd --delete root' \
        --customize-hook='chroot &quot;$1&quot; useradd --home-dir /home/user --create-home user' \
        --customize-hook='chroot &quot;$1&quot; passwd --delete user' \
        --customize-hook='echo host &gt; &quot;$1/etc/hostname&quot;' \
        --customize-hook='echo &quot;127.0.0.1 localhost host&quot; &gt; &quot;$1/etc/hosts&quot;' \
        --customize-hook=/usr/share/autopkgtest/setup-commands/setup-testbed \
        unstable debian-unstable.tar
    $ cat &lt;&lt; END &gt; extlinux.conf
    &gt; default linux
    &gt; timeout 0
    &gt;
    &gt; label linux
    &gt; kernel /vmlinuz
    &gt; append initrd=/initrd.img root=/dev/vda1 rw console=ttyS0
    END
    $ guestfish -N debian-unstable.img=disk:8G -- \
        part-disk /dev/sda mbr : \
        part-set-bootable /dev/sda 1 true : \
        mkfs ext4 /dev/sda1 : mount /dev/sda1 / : \
        tar-in debian-unstable.tar / xattrs:true : \
        upload /usr/lib/EXTLINUX/mbr.bin /boot/mbr.bin : \
        copy-file-to-device /boot/mbr.bin /dev/sda size:440 : \
        extlinux / : copy-in extlinux.conf / : sync : umount / : shutdown
    $ qemu-img convert -O qcow2 debian-unstable.img debian-unstable.qcow2
</pre>
<p>As a debootstrap wrapper to run it without superuser privileges but using Linux user namespaces instead. This fixes Debian bug #829134.</p>

<pre>    $ mmdebstrap --variant=custom --mode=unshare \
        --setup-hook='debootstrap unstable &quot;$1&quot;' \
        - debian-debootstrap.tar
</pre>
<p>Build a non-Debian chroot like Ubuntu bionic:</p>

<pre>    $ mmdebstrap --aptopt='Dir::Etc::Trusted
       &quot;/usr/share/keyrings/ubuntu-keyring-2012-archive.gpg&quot;' bionic bionic.tar
</pre>
<p>If, for some reason, you cannot use a caching proxy like apt-cacher or apt-cacher-ng, you can use the <b>sync-in</b> and <b>sync-out</b> special hooks to synchronize a directory outside the chroot with <i>/var/cache/apt/archives</i> inside the chroot.</p>

<pre>    $ mmdebstrap --variant=apt --skip=essential/unlink \
        --setup-hook='mkdir -p ./cache &quot;$1&quot;/var/cache/apt/archives/' \
        --setup-hook='sync-in ./cache /var/cache/apt/archives/' \
        --customize-hook='sync-out /var/cache/apt/archives ./cache' \
        unstable /dev/null
</pre>
<p>Instead of copying potentially large amounts of data with <b>sync-in</b> you can also use a bind-mount in combination with a &quot;file://&quot; mirror to make packages from the outside available inside the chroot:</p>

<pre>    $ mmdebstrap --variant=apt --skip=essential/unlink \
        --setup-hook='mkdir &quot;$1/tmp/mirror&quot;' \
        --setup-hook='mount -o ro,bind /tmp/mirror &quot;$1/tmp/mirror&quot;' \
        --customize-hook='sync-out /var/cache/apt/archives ./cache' \
        --customize-hook='umount &quot;$1/tmp/mirror&quot;; rmdir &quot;$1/tmp/mirror&quot;;' \
        unstable /dev/null file:///tmp/mirror http://deb.debian.org/debian
</pre>
<p>To automatically mount all directories referenced by &quot;file://&quot; mirrors into the chroot you can use a hook:</p>

<pre>    $ mmdebstrap --variant=apt \
        --hook-dir=/usr/share/mmdebstrap/hooks/file-mirror-automount \
        unstable /dev/null file:///tmp/mirror1 file:///tmp/mirror2
</pre>
<p>Create a system that can be used with docker:</p>

<pre>    $ mmdebstrap unstable | sudo docker import - debian
    [...]
    $ sudo docker run -it --rm debian whoami
    root
    $ sudo docker rmi debian
</pre>
<p>Create and boot a qemu virtual machine for an arbitrary architecture using the <b>debvm-create</b> wrapper script around <b>mmdebstrap</b>:</p>

<pre>    $ debvm-create -r stable -- --architecture=riscv64
    $ debvm-run
</pre>
<p>Create a system that can be used with podman:</p>

<pre>    $ mmdebstrap unstable | podman import - debian
    [...]
    $ podman run --network=none -it --rm debian whoami
    root
    $ podman rmi debian
</pre>
<p>As a docker/podman replacement:</p>

<pre>    $ mmdebstrap unstable chroot.tar
    [...]
    $ mmdebstrap --variant=custom --skip=update,tar-in/mknod \
        --setup-hook='tar-in chroot.tar /' \
        --customize-hook='chroot &quot;$1&quot; whoami' unstable /dev/null
    [...]
    root
    $ rm chroot.tar
</pre>
<p>You can re-use a chroot tarball created with mmdebstrap for further refinement. Say you want to create a minimal chroot and a chroot with more packages installed, then instead of downloading and installing the essential packages twice you can instead build on top of the already present minimal chroot:</p>

<pre>    $ mmdebstrap --variant=apt unstable chroot.tar
    $ mmdebstrap --variant=custom --skip=update,setup,cleanup,tar-in/mknod \
        --setup-hook='tar-in chroot.tar /' \
        --customize-hook='chroot &quot;$1&quot; apt-get install --yes pkg1 pkg2' \
        '' chroot-full.tar
</pre> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>&quot;SOURCE_DATE_EPOCH&quot;</dt> 
<dd>By setting &quot;SOURCE_DATE_EPOCH&quot; the result will be reproducible across multiple runs with the same options and mirror content. Note that for debootstrap compatibility, <b>mmdebstrap</b> will copy the host's <i>/etc/resolv.conf</i> and <i>/etc/hostname</i> into the chroot. This means that the <b>mmdebstrap</b> output will differ if it is run on machines with differing <i>/etc/resolv.conf</i> and <i>/etc/hostname</i> contents. To make the result reproducible across different hosts, you need to manually either delete both files from the output:  <pre>    $ mmdebstrap --customize-hook='rm &quot;$1&quot;/etc/resolv.conf' \
                 --customize-hook='rm &quot;$1&quot;/etc/hostname' ...
    </pre> <p>or fill them with reproducible content:</p>  <pre>    $ mmdebstrap --customize-hook='echo nameserver X &gt; &quot;$1&quot;/etc/resolv.conf' \
                 --customize-hook='echo host &gt; &quot;$1&quot;/etc/hostname' ...
    </pre> </dd> 
<dt>&quot;TMPDIR&quot;</dt> 
<dd>When creating a tarball, a temporary directory is populated with the rootfs before the tarball is packed. The location of that temporary directory will be in <i>/tmp</i> or the location pointed to by &quot;TMPDIR&quot; if that environment variable is set. Setting &quot;TMPDIR&quot; to a different directory than <i>/tmp</i> is useful if you have <i>/tmp</i> on a tmpfs that is too small for your rootfs. <p>If you set &quot;TMPDIR&quot; in <b>unshare</b> mode, then the unshared user must be able to access the directory. This means that the directory itself must be world-writable and all its ancestors must be at least world-executable.</p> <p>Since &quot;TMPDIR&quot; is only valid outside the chroot, the variable is being unset when running hook scripts. If you need a valid temporary directory in a hook, consider using <i>/tmp</i> inside your target directory.</p> </dd>
</dl> <h2>DEBOOTSTRAP</h2>
<p>This section lists some differences to debootstrap.</p>
<ul> <li>More than one mirror possible</li> <li>Default mirrors for stable releases include updates and security mirror</li> <li>Multiple ways to operate as non-root: fakechroot and unshare</li> <li>twice as fast</li> <li>Can create a chroot with only &quot;Essential:yes&quot; packages and their deps</li> <li>Reproducible output by default if $SOURCE_DATE_EPOCH is set</li> <li>Can create output on filesystems with nodev set</li> <li>apt cache and lists are cleaned at the end</li> <li>foreign architecture chroots using qemu-user</li>
</ul>
<p>Limitations in comparison to debootstrap:</p>
<ul> <li>Only runs on systems with apt installed (Debian and derivatives)</li> <li>No <i>SCRIPT</i> argument (use hooks instead)</li> <li>Some debootstrap options don't exist, namely: <p><i>--second-stage</i>, <i>--exclude</i>, <i>--resolve-deps</i>, <i>--force-check-gpg</i>, <i>--merged-usr</i>, <i>--no-merged-usr</i> and <i>--cache-dir</i>.</p> </li>
</ul> <h2>MERGED-/USR</h2>
<p><b>mmdebstrap</b> will create a merged-/usr chroot or not depending on whether packages setting up merged-/usr (i.e. the <b>usrmerge</b> package) are installed or not. In Debian, the essential package <b>init-system-helpers</b> depends on the <b>usrmerge</b> package, starting with Debian 12 (Bookworm).</p>
<p>Before Debian 12 (Bookworm), to force <b>mmdebstrap</b> to create a chroot with merged-/usr using symlinks, either explicitly install the <b>usrmerge</b> package:</p>

<pre>    --include=usrmerge
</pre>
<p>or setup merged-/usr using the debootstrap-method which takes care of the architecture specific symlinks and installs the <b>usr-is-merged</b> package.</p>

<pre>    --hook-dir=/usr/share/mmdebstrap/hooks/merged-usr
</pre>
<p>To force <b>mmdebstrap</b> to create a chroot without merged-/usr even after the Debian 12 (Bookworm) release, you can use the following hook:</p>

<pre>    --hook-dir=/usr/share/mmdebstrap/hooks/no-merged-usr
</pre>
<p>This will write &quot;this system will not be supported in the future&quot; into <i>/etc/unsupported-skip-usrmerge-conversion</i> inside the chroot and install the <b>usr-is-merged</b> package to avoid the installation of the <b>usrmerge</b> package and its dependencies.</p>
<p>If you are using <b>mmdebstrap</b> in a setup where you do not know upfront whether the chroot you are creating should be merged-/usr or not and you want to avoid installation of the <b>usrmerge</b> package and it's dependencies, you can use:</p>

<pre>    --hook-dir=/usr/share/mmdebstrap/hooks/maybe-merged-usr
</pre>
<p>That hook will use the availability of the <b>usr-is-merged</b> package to decide whether to call the <b>merged-usr</b> hook or not.</p> <h2>COMPRESSION</h2>
<p><b>mmdebstrap</b> will choose a suitable compressor for the output tarball depending on the filename extension. The following mapping from filename extension to compressor applies:</p>

<pre> extension compressor
 --------------------
 .tar      none
 .gz       gzip
 .tgz      gzip
 .taz      gzip
 .Z        compress
 .taZ      compress
 .bz2      bzip2
 .tbz      bzip2
 .tbz2     bzip2
 .tz2      bzip2
 .lz       lzip
 .lzma     lzma
 .tlz      lzma
 .lzo      lzop
 .lz4      lz4
 .xz       xz
 .txz      xz
 .zst      zstd
</pre>
<p>To change compression specific options, either use the respecitve environment variables like <b>XZ_OPT</b> or send <b>mmdebstrap</b> output to your compressor of choice with a pipe.</p> <h2>WRAPPERS</h2> <h3>debvm</h3>
<p><b>debvm</b> helps create and run virtual machines for various Debian releases and architectures. The tool <b>debvm-create</b> can be used to create a virtual machine image and the tool <b>debvm-run</b> can be used to run such a machine image. Their purpose primarily is testing software using qemu as a containment technology. These are relatively thin wrappers around <b>mmdebstrap</b> and <b>qemu</b>.</p> <h3>bdebstrap</h3>
<p><b>bdebstrap</b> is a YAML config based multi-mirror Debian chroot creation tool. <b>bdebstrap</b> is an alternative to <b>debootstrap</b> and a wrapper around <b>mmdebstrap</b> to support YAML based configuration files. It inherits all benefits from <b>mmdebstrap</b>. The support for configuration allows storing all customization in a YAML file instead of having to use a very long one-liner call to <b>mmdebstrap</b>. It also layering multiple customizations on top of each other, e.g. to support flavors of an image.</p> <h2>BUGS</h2>
<p>https://gitlab.mister-muffin.de/josch/mmdebstrap/issues</p>
<p>https://bugs.debian.org/src:mmdebstrap</p>
<p>As of version 1.20.9, dpkg does not provide facilities preventing it from reading the dpkg configuration of the machine running <b>mmdebstrap</b>. Therefore, until this dpkg limitation is fixed, a default dpkg configuration is recommended on machines running <b>mmdebstrap</b>. If you are using <b>mmdebstrap</b> as the non-root user, then as a workaround you could run &quot;chmod 600 /etc/dpkg/dpkg.cfg.d/*&quot; so that the config files are only accessible by the root user. See Debian bug #808203.</p>
<p>With apt versions before 2.1.16, setting &quot;[trusted=yes]&quot; or &quot;Acquire::AllowInsecureRepositories &quot;1&quot;&quot; to allow signed archives without a known public key or unsigned archives will fail because of a gpg warning in the apt output. Since apt does not communicate its status via any other means than human readable strings, and because <b>mmdebstrap</b> wants to treat transient network errors as errors, <b>mmdebstrap</b> treats any warning from &quot;apt-get update&quot; as an error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-debootstrap/">debootstrap</a></b>(8), <b>debvm</b>(1), <b>bdebstrap</b>(1)</p>
