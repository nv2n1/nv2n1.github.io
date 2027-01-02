---
title: "makepkg-template(1)"
name: "makepkg-template"
section: "1"
letter: "m"
url: "/docs/linux/man/1-makepkg-template/"
description: "makepkg-template – package build templating utility"
---

<p>makepkg-template – package build templating utility</p> <h2>SYNOPSIS</h2>
<pre><code>makepkg-template [options]</code></pre><h2>DESCRIPTION</h2>
<p><i>makepkg-template</i> is a script to ease the work of maintaining multiple similar PKGBUILDs. It allows you to move most of the code from the PKGBUILD into a template file and uses markers to allow in-place updating of existing PKGBUILDs if the template has been changed.</p>
<p>Template files can contain any code allowed in a PKGBUILD. You can think of them like external files included with &quot;.&quot; or &quot;source&quot;, but they will be inlined into the PKGBUILD by <i>makepkg-template</i> so you do not depend on the template file when building the package.</p>
<p>Markers are bash comments in the form of:</p>
 <pre># template start; key=value; key2=value2; ...</pre> <p>and</p>
 <pre># template end;</pre> <p>Currently used keys are: name (mandatory) and version. Template names are limited to alphanumerics, &quot;@&quot;, &quot;+&quot;, &quot;.&quot;, &quot;-&quot;, and &quot;_&quot;. Versions are limited to numbers and &quot;.&quot;.</p>
<p>For initial creation there is a one line short cut which does not need an end marker:</p>
 <pre># template input; key=value;</pre> <p>Using this short-cut will result in <i>makepkg-template</i> replacing it with start and end markers and the template code on the first run.</p>
<p>Template files should be stored in one directory and filenames should be &quot;$template_name-$version.template&quot; with a symlink &quot;$template_name.template&quot; pointing to the most recent template. If the version is not set in the marker, <i>makepkg-template</i> will automatically use the target of &quot;$template_name.template&quot;, otherwise the specified version will be used. This allows for easier verification of untrusted PKGBUILDs if the template is trusted. You verify the non-template code and then use a command similar to this:</p>
 <pre>diff -u &lt;(makepkg-template -o -) PKGBUILD</pre> <p>Template files may also contain markers leading to nested templates in the resulting PKGBUILD. If you use markers in a template, please set the version you used/tested with in the start/input marker so other people can properly recreate from templates.</p> <h2>OPTIONS</h2>
<p><b>-p, --input</b> &lt;build script&gt;</p>
<p>Read the package script build script instead of the default.</p>
<p><b>-o, --output</b> &lt;build script&gt;</p>
<p>Write the updated file to build script instead of overwriting the input file.</p>
<p><b>-n, --newest</b></p>
<p>Always use the newest available template file.</p>
<p><b>--template-dir</b> &lt;dir&gt;</p>
<p>Change the dir where we are looking for template files. This option may be given multiple times in which case files found in directory given last will take precedence.</p> <h2>EXAMPLE PKGBUILD</h2> <pre>pkgname=perl-config-simple
pkgver=4.58
pkgrel=1
pkgdesc=&quot;simple configuration file class&quot;
arch=('any')
license=('PerlArtistic' 'GPL')
depends=('perl')
source=(&quot;http://search.cpan.org/CPAN/authors/id/S/SH/SHERZODR/Config-Simple-${pkgver}.tar.gz&quot;)
sha256sums=('dd9995706f0f9384a15ccffe116c3b6e22f42ba2e58d8f24ed03c4a0e386edb4')
_distname=&quot;Config-Simple&quot;</pre>  <pre># template start; name=perl-module; version=1.0;
_distdir=&quot;${_distname}-${pkgver}&quot;
url=&quot;https://metacpan.org/release/${_distname}&quot;
options+=('!emptydirs')</pre>  <pre>build() {
        cd &quot;$srcdir/$_distdir&quot;
        perl Makefile.PL INSTALLDIRS=vendor
        make
}</pre>  <pre>check() {
        cd &quot;$srcdir/$_distdir&quot;
        make test
}</pre>  <pre>package() {
        cd &quot;$srcdir/$_distdir&quot;
        make DESTDIR=&quot;$pkgdir&quot; install
}
# template end;</pre> <h2>SEE ALSO</h2>
<p><b>makepkg</b>(8), <b>PKGBUILD</b>(5)</p>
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
