---
title: "PKGBUILD(5)"
name: "pkgbuild"
section: "5"
letter: "p"
url: "/docs/linux/man/5-pkgbuild/"
description: "PKGBUILD – Package build description file"
---

<p>PKGBUILD – Package build description file</p> <h2>SYNOPSIS</h2>
<pre><code>PKGBUILD</code></pre><h2>DESCRIPTION</h2>
<p>This manual page describes general rules about PKGBUILDs. Once a PKGBUILD is written, the actual package is built using makepkg and installed with pacman.</p>

<p><br/>
<b>Note</b></p><p>An example PKGBUILD, useful for reference, is located in <i>/usr/share/pacman</i> along with other example files such as an install script. You can copy the provided PKGBUILD.proto file to a new package build directory and make customizations to suit your needs.</p>
 <h2>OPTIONS AND DIRECTIVES</h2>
<p>The following is a list of standard options and directives available for use in a PKGBUILD. These are all understood and interpreted by makepkg, and most of them will be directly transferred to the built package. The mandatory fields for a minimally functional PKGBUILD are <b>pkgname</b>, <b>pkgver</b>, <b>pkgrel</b> and <b>arch</b>.</p>
<p>If you need to create any custom variables for use in your build process, it is recommended to prefix their name with an <i>_</i> (underscore). This will prevent any possible name clashes with internal makepkg variables. For example, to store the base kernel version in a variable, use something similar to $_basekernver.</p>
<p><b>pkgname (array)</b></p>
<p>Either the name of the package or an array of names for split packages. Valid characters for members of this array are alphanumerics, and any of the following characters: “@ . _ + -”. Additionally, names are not allowed to start with hyphens or dots.</p>
<p><b>pkgver</b></p>
<p>The version of the software as released from the author (e.g., <i>2.7.1</i>). The variable is not allowed to contain colons, forward slashes, hyphens or whitespace.</p><p>The pkgver variable can be automatically updated by providing a pkgver() function in the PKGBUILD that outputs the new package version. This is run after downloading and extracting the sources and running the prepare() function (if present), so it can use those files in determining the new pkgver. This is most useful when used with sources from version control systems (see below).</p> <p><b>pkgrel</b></p>
<p>This is the release number specific to the distribution. This allows package maintainers to make updates to the package’s configure flags, for example. This is typically set to <i>1</i> for each new upstream software release and incremented for intermediate PKGBUILD updates. The variable is a positive integer, with an optional subrelease level specified by adding another positive integer separated by a period (i.e. in the form x.y).</p>
<p><b>epoch</b></p>
<p>Used to force the package to be seen as newer than any previous versions with a lower epoch, even if the version number would normally not trigger such an upgrade. This value is required to be a positive integer; the default value if left unspecified is <i>0</i>. This is useful when the version numbering scheme of a package changes (or is alphanumeric), breaking normal version comparison logic. See <b>pacman</b>(8) for more information on version comparisons.</p>
<p><b>pkgdesc</b></p>
<p>This should be a brief description of the package and its functionality. Try to keep the description to one line of text and to not use the package’s name.</p>
<p><b>url</b></p>
<p>This field contains a URL that is associated with the software being packaged. This is typically the project’s web site.</p>
<p><b>license (array)</b></p>
<p>This field specifies the license(s) that apply to the package. If multiple licenses are applicable, list all of them: license=('GPL' 'FDL').</p>
<p><b>install</b></p>
<p>Specifies a special install script that is to be included in the package. This file should reside in the same directory as the PKGBUILD and will be copied into the package by makepkg. It does not need to be included in the source array (e.g., install=$pkgname.install).</p>
<p><b>changelog</b></p>
<p>Specifies a changelog file that is to be included in the package. The changelog file should end in a single newline. This file should reside in the same directory as the PKGBUILD and will be copied into the package by makepkg. It does not need to be included in the source array (e.g., changelog=$pkgname.changelog).</p>
<p><b>source (array)</b></p>
<p>An array of source files required to build the package. Source files must either reside in the same directory as the PKGBUILD, or be a fully-qualified URL that makepkg can use to download the file. To simplify the maintenance of PKGBUILDs, use the $pkgname and $pkgver variables when specifying the download location, if possible. Compressed files will be extracted automatically unless found in the noextract array described below.</p><p>Additional architecture-specific sources can be added by appending an underscore and the architecture name e.g., <i>source_x86_64=()</i>. There must be a corresponding integrity array with checksums, e.g. <i>cksums_x86_64=()</i>.</p>
<p>It is also possible to change the name of the downloaded file, which is helpful with weird URLs and for handling multiple source files with the same name. The syntax is: source=('filename::url').</p>
<p>makepkg also supports building developmental versions of packages using sources downloaded from version control systems (VCS). For more information, see Using VCS Sources below.</p>
<p>Files in the source array with extensions .sig, .sign or, .asc are recognized by makepkg as PGP signatures and will be automatically used to verify the integrity of the corresponding source file.</p> <p><b>validpgpkeys (array)</b></p>
<p>An array of PGP fingerprints. If this array is non-empty, makepkg will only accept signatures from the keys listed here and will ignore the trust values from the keyring. If the source file was signed with a subkey, makepkg will still use the primary key for comparison.</p><p>Only full fingerprints are accepted. They must be uppercase and must not contain whitespace characters.</p> <p><b>noextract (array)</b></p>
<p>An array of file names corresponding to those from the source array. Files listed here will not be extracted with the rest of the source files. This is useful for packages that use compressed data directly.</p>
<p><b>cksums (array)</b></p>
<p>This array contains CRC checksums for every source file specified in the source array (in the same order). makepkg will use this to verify source file integrity during subsequent builds. If <i>SKIP</i> is put in the array in place of a normal hash, the integrity check for that source file will be skipped. To easily generate cksums, run “makepkg -g &gt;&gt; PKGBUILD”. If desired, move the cksums line to an appropriate location. Note that checksums generated by &quot;makepkg -g&quot; should be verified using checksum values provided by the software developer.</p>
<p><b>md5sums, sha1sums, sha224sums, sha256sums, sha384sums, sha512sums, b2sums (arrays)</b></p>
<p>Alternative integrity checks that makepkg supports; these all behave similar to the cksums option described above. To enable use and generation of these checksums, be sure to set up the INTEGRITY_CHECK option in <b>makepkg.conf</b>(5).</p>
<p><b>groups (array)</b></p>
<p>An array of symbolic names that represent groups of packages, allowing you to install multiple packages by requesting a single target. For example, one could install all KDE packages by installing the <i>kde</i> group.</p>
<p><b>arch (array)</b></p>
<p>Defines on which architectures the given package is available (e.g., arch=('i686' 'x86_64')). Packages that contain no architecture specific files should use arch=('any'). Valid characters for members of this array are alphanumerics and “_”.</p>
<p><b>backup (array)</b></p>
<p>An array of file names, without preceding slashes, that should be backed up if the package is removed or upgraded. This is commonly used for packages placing configuration files in <i>/etc</i>. See &quot;Handling Config Files&quot; in <b>pacman</b>(8) for more information.</p>
<p><b>depends (array)</b></p>
<p>An array of packages this package depends on to run. Entries in this list should be surrounded with single quotes and contain at least the package name. Entries can also include a version requirement of the form <i>name&lt;&gt;version</i>, where &lt;&gt; is one of five comparisons: &gt;= (greater than or equal to), &lt;= (less than or equal to), = (equal to), &gt; (greater than), or &lt; (less than).</p><p>Additional architecture-specific depends can be added by appending an underscore and the architecture name e.g., <i>depends_x86_64=()</i>.</p> <p><b>makedepends (array)</b></p>
<p>An array of packages this package depends on to build but are not needed at runtime. Packages in this list follow the same format as depends.</p><p>Additional architecture-specific makedepends can be added by appending an underscore and the architecture name e.g., <i>makedepends_x86_64=()</i>.</p> <p><b>checkdepends (array)</b></p>
<p>An array of packages this package depends on to run its test suite but are not needed at runtime. Packages in this list follow the same format as depends. These dependencies are only considered when the check() function is present and is to be run by makepkg.</p><p>Additional architecture-specific checkdepends can be added by appending an underscore and the architecture name e.g., <i>checkdepends_x86_64=()</i>.</p> <p><b>optdepends (array)</b></p>
<p>An array of packages (and accompanying reasons) that are not essential for base functionality, but may be necessary to make full use of the contents of this package. optdepends are currently for informational purposes only and are not utilized by pacman during dependency resolution. Packages in this list follow the same format as depends, with an optional description appended. The format for specifying optdepends descriptions is:</p> <pre>optdepends=('python: for library bindings')</pre> <p>Additional architecture-specific optdepends can be added by appending an underscore and the architecture name e.g., <i>optdepends_x86_64=()</i>.</p> <p><b>conflicts (array)</b></p>
<p>An array of packages that will conflict with this package (i.e. they cannot both be installed at the same time). This directive follows the same format as depends. Versioned conflicts are supported using the operators as described in depends.</p><p>Additional architecture-specific conflicts can be added by appending an underscore and the architecture name e.g., <i>conflicts_x86_64=()</i>.</p> <p><b>provides (array)</b></p>
<p>An array of “virtual provisions” this package provides. This allows a package to provide dependencies other than its own package name. For example, the dcron package can provide <i>cron</i>, which allows packages to depend on <i>cron</i> rather than <i>dcron OR fcron</i>.</p><p>Versioned provisions are also possible, in the <i>name=version</i> format. For example, dcron can provide <i>cron=2.0</i> to satisfy the <i>cron&gt;=2.0</i> dependency of other packages. Provisions involving the &gt; and &lt; operators are invalid as only specific versions of a package may be provided.</p>
<p>Additional architecture-specific provides can be added by appending an underscore and the architecture name e.g., <i>provides_x86_64=()</i>.</p> <p><b>replaces (array)</b></p>
<p>An array of packages this package should replace. This can be used to handle renamed/combined packages. For example, if the <i>j2re</i> package is renamed to <i>jre</i>, this directive allows future upgrades to continue as expected even though the package has moved. Versioned replaces are supported using the operators as described in depends.</p><p>Sysupgrade is currently the only pacman operation that utilizes this field. A normal sync or upgrade will not use its value.</p>
<p>Additional architecture-specific replaces can be added by appending an underscore and the architecture name e.g., <i>replaces_x86_64=()</i>.</p> <p><b>options (array)</b></p>
<p>This array allows you to override some of makepkg’s default behavior when building packages. To set an option, just include the option name in the options array. To reverse the default behavior, place an “!” at the front of the option. Only specify the options you specifically want to override, the rest will be taken from <b>makepkg.conf</b>(5). <b>NOTE:</b> <i>force</i> is a now-removed option in favor of the top level <i>epoch</i> variable.</p><p><b>strip</b></p>
<p>Strip symbols from binaries and libraries. If you frequently use a debugger on programs or libraries, it may be helpful to disable this option.</p>
<p><b>docs</b></p>
<p>Save doc directories. If you wish to delete doc directories, specify !docs in the array.</p>
<p><b>libtool</b></p>
<p>Leave libtool (.la) files in packages. Specify !libtool to remove them.</p>
<p><b>staticlibs</b></p>
<p>Leave static library (.a) files in packages. Specify !staticlibs to remove them (if they have a shared counterpart).</p>
<p><b>emptydirs</b></p>
<p>Leave empty directories in packages.</p>
<p><b>zipman</b></p>
<p>Compress man and info pages with gzip.</p>
<p><b>ccache</b></p>
<p>Allow the use of ccache during build(). More useful in its negative form !ccache with select packages that have problems building with ccache.</p>
<p><b>distcc</b></p>
<p>Allow the use of distcc during build(). More useful in its negative form !distcc with select packages that have problems building with distcc.</p>
<p><b>buildflags</b></p>
<p>Allow the use of user-specific buildflags (CPPFLAGS, CFLAGS, CXXFLAGS, LDFLAGS) during build() as specified in <b>makepkg.conf</b>(5). More useful in its negative form !buildflags with select packages that have problems building with custom buildflags.</p>
<p><b>makeflags</b></p>
<p>Allow the use of user-specific makeflags during build() as specified in <b>makepkg.conf</b>(5). More useful in its negative form !makeflags with select packages that have problems building with custom makeflags such as -j2 (or higher).</p>
<p><b>debug</b></p>
<p>Add the user-specified debug flags (DEBUG_CFLAGS, DEBUG_CXXFLAGS) to their counterpart buildflags as specified in <b>makepkg.conf</b>(5). When used in combination with the ‘strip’ option, a separate package containing the debug symbols is created.</p>
<p><b>lto</b></p>
<p>Enable building packages using link time optimization. Adds <i>-flto</i> to both CFLAGS and CXXFLAGS.</p> <p>Additional architecture-specific options can be added by appending an underscore and the architecture name e.g., <i>options_x86_64=()</i>.</p>
<p><b>xdata (array)</b></p>
<p>This array allows you to add additional metadata to the package. This data is neither used by pacman nor by makepkg; It has purely informational purpose, or may be interpreted by third-party tools.</p><p>All entries in that array must have the form <i>key=value</i>, where <i>key</i> is an arbitrary non-empty string and <i>value</i> must not contain an equal sign. Furthermore, the key “pkgtype” is reserved for the makepkg program.</p> <h2>PACKAGING FUNCTIONS</h2>
<p>In addition to the above directives, PKGBUILDs require a set of functions that provide instructions to build and install the package. As a minimum, the PKGBUILD must contain a package() function which installs all the package’s files into the packaging directory, with optional prepare(), build(), and check() functions being used to create those files from source.</p>
<p>This is directly sourced and executed by makepkg, so anything that Bash or the system has available is available for use here. Be sure any exotic commands used are covered by the makedepends array.</p>
<p>If you create any variables of your own in any of these functions, it is recommended to use the Bash local keyword to scope the variable to inside the function.</p>
<p><b>package() Function</b></p>
<p>The package() function is used to install files into the directory that will become the root directory of the built package and is run after all the optional functions listed below. The packaging stage is run using fakeroot to ensure correct file permissions in the resulting package. All other functions will be run as the user calling makepkg. This function is run inside $srcdir.</p>
<p><b>verify() Function</b></p>
<p>An optional verify() function can be specified to implement arbitrary source authentication. The function should return a non-zero exit code when verification fails. This function is run before sources are extracted. This function is run inside $startdir.</p>
<p><b>prepare() Function</b></p>
<p>An optional prepare() function can be specified in which operations to prepare the sources for building, such as patching, are performed. This function is run after the source extraction and before the build() function. The prepare() function is skipped when source extraction is skipped. This function is run inside $srcdir.</p>
<p><b>build() Function</b></p>
<p>The optional build() function is used to compile and/or adjust the source files in preparation to be installed by the package() function. This function is run inside $srcdir.</p>
<p><b>check() Function</b></p>
<p>An optional check() function can be specified in which a package’s test-suite may be run. This function is run between the build() and package() functions. Be sure any exotic commands used are covered by the checkdepends array. This function is run inside $srcdir.</p>
<p>All of the above variables such as $pkgname and $pkgver are available for use in the packaging functions. In addition, makepkg defines the following variables:</p>
<p><b>srcdir</b></p>
<p>This contains the directory where makepkg extracts, or copies, all source files.</p>
<p><b>pkgdir</b></p>
<p>This contains the directory where makepkg bundles the installed package. This directory will become the root directory of your built package. This variable should only be used in the package() function.</p>
<p><b>startdir</b></p>
<p>This contains the absolute path to the directory where the PKGBUILD is located, which is usually the output of $(pwd) when makepkg is started. Use of this variable is deprecated and strongly discouraged.</p> <h2>PACKAGE SPLITTING</h2>
<p>makepkg supports building multiple packages from a single PKGBUILD. This is achieved by assigning an array of package names to the pkgname directive. Each split package uses a corresponding packaging function with name package_foo(), where foo is the name of the split package.</p>
<p>All options and directives for the split packages default to the global values given in the PKGBUILD. Nevertheless, the following ones can be overridden within each split package’s packaging function: pkgdesc, arch, url, license, groups, depends, optdepends, provides, conflicts, replaces, backup, options, install, and changelog.</p>
<p>Note that makepkg does not consider split package depends when checking if dependencies are installed before package building and with --syncdeps. All packages required to make the package are required to be specified in the global depends and makedepends arrays.</p>
<p>An optional global directive is available when building a split package:</p>
<p><b>pkgbase</b></p>
<p>The name used to refer to the group of packages in the output of makepkg and in the naming of source-only tarballs. If not specified, the first element in the pkgname array is used. Valid characters for this variable are alphanumerics, and any of the following characters: “@ . _ + -”. Additionally, the variable is not allowed to start with hyphens or dots.</p> <h2>INSTALL/UPGRADE/REMOVE SCRIPTING</h2>
<p>Pacman has the ability to store and execute a package-specific script when it installs, removes, or upgrades a package. This allows a package to configure itself after installation and perform an opposite action upon removal.</p>
<p>The exact time the script is run varies with each operation, and should be self-explanatory. Note that during an upgrade operation, none of the install or remove functions will be called.</p>
<p>Scripts are passed either one or two “full version strings”, where a full version string is either <i>pkgver-pkgrel</i> or <i>epoch:pkgver-pkgrel</i>, if epoch is non-zero.</p>
<p><b>pre_install</b></p>
<p>Run right before files are extracted. One argument is passed: new package full version string.</p>
<p><b>post_install</b></p>
<p>Run right after files are extracted. One argument is passed: new package full version string.</p>
<p><b>pre_upgrade</b></p>
<p>Run right before files are extracted. Two arguments are passed in this order: new package full version string, old package full version string.</p>
<p><b>post_upgrade</b></p>
<p>Run after files are extracted. Two arguments are passed in this order: new package full version string, old package full version string.</p>
<p><b>pre_remove</b></p>
<p>Run right before files are removed. One argument is passed: old package full version string.</p>
<p><b>post_remove</b></p>
<p>Run right after files are removed. One argument is passed: old package full version string.</p>
<p>To use this feature, create a file such as <i>pkgname.install</i> and put it in the same directory as the PKGBUILD script. Then use the install directive:</p>
 <pre>install=pkgname.install</pre> <p>The install script does not need to be specified in the source array. A template install file is available in <i>/usr/share/pacman</i> as <i>proto.install</i> for reference with all of the available functions defined.</p> <h2>USING VCS SOURCES</h2>
<p>Building a developmental version of a package using sources from a version control system (VCS) is enabled by specifying the source in the form:</p>
 <pre>source=('directory::url#fragment?query')</pre> <p>Currently makepkg supports the Bazaar, Git, Subversion, Fossil and Mercurial version control systems. For other version control systems, manual cloning of upstream repositories must be done in the prepare() function.</p>
<p>Some VCS Sources like Git support pinning the checkout by a checksum of its content using deterministic export functionality like “git archive”.</p>
<p>The source URL is divided into four components:</p>
<p><b>directory</b></p>
<p>(optional) Specifies an alternate directory name for makepkg to download the VCS source into.</p>
<p><b>url</b></p>
<p>The URL to the VCS repository. This must include the VCS in the URL protocol for makepkg to recognize this as a VCS source. If the protocol does not include the VCS name, it can be added by prefixing the URL with vcs+. For example, using a Git repository over HTTPS would have a source URL in the form: git+https://....</p>
<p><b>fragment</b></p>
<p>(optional) Allows specifying a revision number or branch for makepkg to checkout from the VCS. A fragment has the form type=value, for example to checkout a given revision the source line would be source=(url#revision=123). The available types depends on the VCS being used:</p><p><b>bzr</b></p>
<p>revision (see 'bzr help revisionspec' for details)</p>
<p><b>fossil</b></p>
<p>branch, commit, tag</p>
<p><b>git</b></p>
<p>branch, commit, tag</p>
<p><b>hg</b></p>
<p>branch, revision, tag</p>
<p><b>svn</b></p>
<p>revision</p> <p><b>query</b></p>
<p>(optional) Allows specifying whether a VCS checkout should be checked for PGP-signed revisions. The source line should have the format source=(url#fragment?signed) or source=(url?signed#fragment). Currently only supported by Git.</p> <h2>EXAMPLE</h2>
<p>The following is an example PKGBUILD for the <i>patch</i> package. For more examples, look through the build files of your distribution’s packages.</p>
 <pre># Maintainer: Joe User &lt;joe.user@example.com&gt;
pkgname=patch
pkgver=2.7.1
pkgrel=1
pkgdesc=&quot;A utility to apply patch files to original sources&quot;
arch=('i686' 'x86_64')
url=&quot;https://www.gnu.org/software/patch/patch.html&quot;
license=('GPL')
groups=('base-devel')
depends=('glibc')
makedepends=('ed')
optdepends=('ed: for &quot;patch -e&quot; functionality')
source=(&quot;ftp://ftp.gnu.org/gnu/$pkgname/$pkgname-$pkgver.tar.xz&quot;{,.sig})
sha256sums=('9124ba46db0abd873d0995c2ca880e81252676bb6c03e0a37dfc5f608a9b0ceb'
            'SKIP')
build() {
        cd &quot;$srcdir/$pkgname-$pkgver&quot;
        ./configure --prefix=/usr
        make
}
package() {
        cd &quot;$srcdir/$pkgname-$pkgver&quot;
        make DESTDIR=&quot;$pkgdir/&quot; install
}</pre> <h2>SEE ALSO</h2>
<p><b>makepkg</b>(8), <b>pacman</b>(8), <b>makepkg.conf</b>(5)</p>
<p>See the pacman website at https://archlinux.org/pacman/ for current information on pacman and its related tools.</p> <h2>BUGS</h2>
<p>Bugs? You must be kidding; there are no bugs in this software. But if we happen to be wrong, please report them to the issue tracker at https://gitlab.archlinux.org/pacman/pacman/-/issues with specific information such as your command-line, the nature of the bug, and even the package database if it helps.</p> <h2>AUTHORS</h2>
<p>Current maintainers:</p>

<p>•Allan McRae &lt;allan@archlinux.org&gt;</p>

<p>•Andrew Gregory &lt;andrew.gregory.8@gmail.com&gt;</p>

<p>•Morgan Adamiec &lt;morganamilo@archlinux.org&gt;</p>
<p>Past major contributors:</p>

<p>•Judd Vinet &lt;jvinet@zeroflux.org&gt;</p>

<p>•Aurelien Foret &lt;aurelien@archlinux.org&gt;</p>

<p>•Aaron Griffin &lt;aaron@archlinux.org&gt;</p>

<p>•Dan McGee &lt;dan@archlinux.org&gt;</p>

<p>•Xavier Chantry &lt;shiningxc@gmail.com&gt;</p>

<p>•Nagy Gabor &lt;ngaba@bibl.u-szeged.hu&gt;</p>

<p>•Dave Reisner &lt;dreisner@archlinux.org&gt;</p>

<p>•Eli Schwartz &lt;eschwartz@archlinux.org&gt;</p>
<p>For additional contributors, use git shortlog -s on the pacman.git repository.</p>
