---
title: "Config::Model::models::Dpkg::Control::Source(3)"
name: "config-model-models-dpkg-control-source"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-models-dpkg-control-source/"
description: "This field contains a human-readable synopsis of the package. However, it is not used directly. Binary packages can reference it via the \"${{source:Synopsis}}\" substvars. Without any of these substvars, the..."
---

<p>Config::Model::models::Dpkg::Control::Source – Configuration class Dpkg::Control::Source</p> <h2>DESCRIPTION</h2>
<p>Configuration classes used by Config::Model</p> <h2>Elements</h2> <h3>Source - source package name</h3>
<p>Source package name. Defaults to the name of the current directory or undef if the directory name does not match Debian requirements for a source package. <i> Mandatory. Type uniline. </i></p>
<p>Note: Source is computed with</p>

<pre> use Cwd; my $res = getcwd =~ m!/([a-z0-9][a-z0-9+.-]+)$! ? $1 : undef;
</pre>
<p>and with:</p>
<dl> 
<dt>•</dt> 

</dl> <h3>debhelper-version</h3>
<p>Debhelper version. This parameter is hidden because it does not exist in control. It's used to drive warp mechanism for parameters that depend on debhelper version. <i> Optional. Type integer. </i></p>
<dl> 
<dt>default value :</dt> 
<dd>0</dd>
</dl> <h3>X-Style - Uncompromising file formatting of Debian packaging files</h3>
<p>Uncompromising file formatting of Debian packaging files</p>
<p>By using it, you agree to cede control over minutiae of hand-formatting. In return, the formatter gives you speed, determinism, and freedom from style discussions about formatting.</p>
<p>The &quot;black&quot; style is inspired by the &quot;black&quot; Python code formatter. As with &quot;black&quot;, the style will evolve over time. <i> Optional. Type uniline. </i></p> <h3>Standards-Version - Debian policy version number this package complies to</h3>
<p>This field indicates the Debian policy version number this package complies to.</p>
<p>Before updating this field, please read upgrading-checklist &lt;https://www.debian.org/doc/debian-policy/upgrading-checklist.html&gt; to know what changes came with a new policy version number and apply the required changes (if any) to your package. <i> Mandatory. Type uniline. </i></p> <h3>Maintainer - package maintainer's name and email address</h3>
<p>The package maintainer's name and email address. The name must come first, then the email address inside angle brackets &lt;&gt; (in RFC822 format).</p>
<p>If the maintainer's name contains a full stop then the whole field will not work directly as an email address due to a misfeature in the syntax specified in RFC822; a program using this field as an address must check for this and correct the problem if necessary (for example by putting the name in round brackets and moving it to the end, and bringing the email address forward). <i> Optional. Type uniline. </i></p>
<p>Note: Maintainer is computed with</p>

<pre> my $name = $ENV{DEBFULLNAME};
 my $email = $ENV{DEBEMAIL} ;
 my $ret;
 $ret = &quot;$name &lt;$email&gt;&quot; if $name and $email;
 $ret;
</pre>
<p>and with:</p>
<dl> 
<dt>•</dt> 

</dl> <h3>Uploaders</h3>
<p><i> Optional. Type list of uniline. </i></p> <h3>Section</h3>
<p>The packages in the archive areas main, contrib and non-free are grouped further into sections to simplify handling.</p>
<p>The archive area and section for each package should be specified in the package's Section control record (see Section 5.6.5 &lt;https://www.debian.org/doc/debian-policy/#section&gt;). However, the maintainer of the Debian archive may override this selection to ensure the consistency of the Debian distribution. The Section field should be of the form:</p>
<ul> <li>section if the package is in the main archive area,</li> <li>area/section if the package is in the contrib or non-free archive areas.</li>
</ul>
<p><i> Optional. Type uniline. </i></p>
<dl> 
<dt>default value :</dt> 
<dd>misc</dd>
</dl> <h3>XS-Testsuite - name of the non regression test suite</h3>
<p>Enable a test suite to be used with this package. For more details see README.package-tests.rst &lt;https://anonscm.debian.org/cgit/autopkgtest/autopkgtest.git/plain/doc/README.package-tests.rst&gt; <b>Deprecated</b> <i> Optional. Type uniline. </i></p> <h3>Testsuite - name of the non regression test suite</h3>
<p>Enable a test suite to be used with this package. For more details see README.package-tests.rst &lt;https://salsa.debian.org/ci-team/autopkgtest/blob/master/doc/README.package-tests.rst&gt; <i> Optional. Type uniline. </i></p>
<p>Note: Testsuite is migrated with '$xs_testsuite' and with:</p>
<dl> 
<dt>•</dt> 
<dd>$xs_testsuite =&gt; &quot;- XS-Testsuite&quot;</dd>
</dl> <h3>XS-Autobuild - Allow automatic build of non-free or contrib package</h3>
<p>Read the full description from section 5.10.5 &lt;https://www.debian.org/doc/manuals/developers-reference/pkgs.html#non-free-buildd&gt; in Debian developer reference. <i> Optional. Type boolean. </i></p>
<dl> 
<dt>default value :</dt> 
<dd>0</dd>
</dl> <h3>Priority</h3>
<p><i> Optional. Type enum. choice: 'required', 'important', 'standard', 'optional', 'extra'. </i></p>
<p>Here are some explanations on the possible values:</p>
<dl> 
<dt>'extra'</dt> 
<dd>This contains all packages that conflict with others with required, important, standard or optional priorities, or are only likely to be useful if you already know what they are or have specialized requirements (such as packages containing only detached debugging symbols).</dd> 
<dt>'important'</dt> 
<dd>Important programs, including those which one would expect to find on any Unix-like system. If the expectation is that an experienced Unix person who found it missing would say &quot;What on earth is going on, where is foo?&quot;, it must be an important package.[5] Other packages without which the system will not run well or be usable must also have priority important. This does not include Emacs, the X Window System, TeX or any other large applications. The important packages are just a bare minimum of commonly-expected and necessary tools.</dd> 
<dt>'optional'</dt> 
<dd>(In a sense everything that isn't required is optional, but that's not what is meant here.) This is all the software that you might reasonably want to install if you didn't know what it was and don't have specialized requirements. This is a much larger system and includes the X Window System, a full TeX distribution, and many applications. Note that optional packages should not conflict with each other.</dd> 
<dt>'required'</dt> 
<dd>Packages which are necessary for the proper functioning of the system (usually, this means that dpkg functionality depends on these packages). Removing a required package may cause your system to become totally broken and you may not even be able to use dpkg to put things back, so only do so if you know what you are doing. Systems with only the required packages are probably unusable, but they do have enough functionality to allow the sysadmin to boot and install more software.</dd> 
<dt>'standard'</dt> 
<dd>These packages provide a reasonably small but not too limited character-mode system. This is what will be installed by default if the user doesn't select anything else. It doesn't include many large applications.</dd>
</dl> <h3>Build-Driver - Which build-driver implementation dpkg should use for the package build</h3>
<p>The name of the build driver that dpkg (`dpkg-buildpackage`) will use for assembling the package. <i> Optional. Type uniline. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>debian-rules</dd>
</dl> <h3>Build-Depends - List of package required during clean or build of architecture-dependent packages</h3>
<p>List of packages that must be installed:</p>
<ul> <li>during clean</li> <li>to build architecture-dependent binaries (&quot;Architecture: any&quot; or specific architectures).</li>
</ul>
<p>Technically, these packages must be installed for the following build targets: clean, build-arch, and binary-arch. See build target &lt;https://www.debian.org/doc/debian-policy/#relationships-between-source-and-binary-packages-build-depends-build-depends-indep-build-depends-arch-build-conflicts-build-conflicts-indep-build-conflicts-arch&gt;.</p>
<p>On the other hand, the list of packages that must be installed to build architecture-independent binaries (&quot;Architecture: all&quot;) should be listed in &quot;Build-Depends-Indep&quot; field.</p>
<p>Including a dependency in this field does not have the exact same effect as including it in both Build-Depends-Arch and Build-Depends-Indep, because the dependency also needs to be satisfied when building the source package.</p>
<p>See also deb-src-control &lt;https://manpages.debian.org/unstable/dpkg-dev/deb-src-control.5.en.html&gt; man page.</p>
<p>This parameter can aslo have restriction formula. For instance:</p>

<pre>    Build-Depends: foo (&gt;= 1.0) [i386 arm] &lt;!nocheck&gt; &lt;!cross&gt;, bar
</pre>
<p>See debian wiki &lt;https://wiki.debian.org/BuildProfileSpec#Build-Depends_syntax_extension_.28restriction_formulas.29&gt; for more details. <i> Optional. Type list of uniline. </i></p> <h3>Build-Depends-Arch - List of package required to build architecture-dependent packages</h3>
<p>Same as Build-Depends, but these packages are only needed when building the architecture dependent packages. The Build-Depends are also installed in this case.</p>
<p>See deb-src-control man page &lt;https://manpages.debian.org/unstable/dpkg-dev/deb-src-control.5.en.html&gt; for details. <i> Optional. Type list of uniline. </i></p> <h3>Build-Depends-Indep - List of package required during build of architecture-independent package</h3>
<p>List of packages that must be installed to build architecture-independent binaries (&quot;Architecture: all&quot;).</p>
<p>Technically, these packages must be installed for the following build targets: build, build-indep, binary, and binary-indep. See build target &lt;https://www.debian.org/doc/debian-policy/#relationships-between-source-and-binary-packages-build-depends-build-depends-indep-build-depends-arch-build-conflicts-build-conflicts-indep-build-conflicts-arch&gt;.</p>
<p>Note that packages required during &quot;clean&quot; phase must be declared in &quot;Build-Depends&quot; field.</p>
<p>This parameter can aslo have restriction formula. For instance:</p>

<pre>    Build-Depends: foo (&gt;= 1.0) [i386 arm] &lt;!nocheck&gt; &lt;!cross&gt;, bar
</pre>
<p>See debian wiki &lt;https://wiki.debian.org/BuildProfileSpec#Build-Depends_syntax_extension_.28restriction_formulas.29&gt; for more details. <i> Optional. Type list of uniline. </i></p> <h3>Build-Conflicts - List of package not wanted during clean or build of architecture-dependent packages</h3>
<p>List of packages that must be missing (i.e. <b>not</b> installed):</p>
<ul> <li>during clean</li> <li>to build architecture-dependent binaries (&quot;Architecture: any&quot; or specific architectures).</li>
</ul>
<p>Technically, these packages must <b>not</b> be installed for the following build targets: clean, build-arch, and binary-arch. See build target &lt;https://www.debian.org/doc/debian-policy/#relationships-between-source-and-binary-packages-build-depends-build-depends-indep-build-depends-arch-build-conflicts-build-conflicts-indep-build-conflicts-arch&gt;.</p>
<p>On the other hand, the list of packages that must <b>not</b> be installed to build architecture-independent binaries (&quot;Architecture: all&quot;) should be listed in &quot;Build-Conflicts-Indep&quot; field.</p>
<p>Including a dependency in this list has the same effect as including it in both Build-Conflicts-Arch and Build-Conflicts-Indep, with the additional effect of being used for source-only builds.</p>
<p>See deb-src-control man page &lt;https://manpages.debian.org/unstable/dpkg-dev/deb-src-control.5.en.html&gt; for details. <i> Optional. Type list of uniline. </i></p> <h3>Build-Conflicts-Arch - List of package not wanted during build of architecture dependent packages</h3>
<p>List of packages that must be missing (i.e. <b>not</b> installed) to build archictecture dependent binaries</p>
<p>See deb-src-control man page &lt;https://manpages.debian.org/unstable/dpkg-dev/deb-src-control.5.en.html&gt; for details. <i> Optional. Type list of uniline. </i></p> <h3>Build-Conflicts-Indep - List of package not wanted during build of architecture-independent packages</h3>
<p>List of packages that must be missing (i.e. <b>not</b> installed) to build binaries with arch set to &quot;all.</p>
<p>Technically, these packages must <b>not</b> be installed for the following build targets: build, build-indep, binary, and binary-indep. See build target &lt;https://www.debian.org/doc/debian-policy/#relationships-between-source-and-binary-packages-build-depends-build-depends-indep-build-depends-arch-build-conflicts-build-conflicts-indep-build-conflicts-arch&gt;.</p>
<p>Note that packages not wanted during &quot;clean&quot; phase must be declared in &quot;Build-Conflicts&quot; field. <i> Optional. Type list of uniline. </i></p> <h3>Built-Using - Additional source packages used to build the binary</h3>
<pre> Some binary packages incorporate parts of other packages when built but do not have to depend on those packages. Examples include linking with static libraries
or incorporating source code from another package during the build. In this case, the source packages of those other packages are a required part of the complete source (the binary package is not reproducible without them).
</pre>
<p>A Built-Using field must list the corresponding source package for any such binary package incorporated during the build, including an <b>exactly equal</b> (&quot;=&quot;) version relation on the version that was used to build that binary package[57].</p>
<p>A package using the source code from the gcc-4.6-source binary package built from the gcc-4.6 source package would have this field in its control file:</p>

<pre>     Built-Using: gcc-4.6 (= 4.6.0-11)
</pre>
<p>A package including binaries from grub2 and loadlin would have this field in its control file:</p>

<pre>     Built-Using: grub2 (= 1.99-9), loadlin (= 1.6e-1)
I&lt; Optional. Type list of uniline.  &gt;
</pre> <h3>Vcs-Browser - web-browsable URL of the VCS repository</h3>
<p>Value of this field should be a https:// URL pointing to a web-browsable copy of the Version Control System repository used to maintain the given package, if available.</p>
<p>The information is meant to be useful for the final user, willing to browse the latest work done on the package (e.g. when looking for the patch fixing a bug tagged as pending in the bug tracking system). <i> Optional. Type uniline. </i></p>
<p>Note: Vcs-Browser is computed with</p>

<pre>   $pkgname =~ /r-cran-/ ? &quot;https://salsa.debian.org/r-pkg-team/$pkgname&quot;
 : $maintainer =~ /pkg-perl/ ? &quot;https://salsa.debian.org/perl-team/modules/packages/$pkgname&quot;
 : $maintainer =~ /pkg-ruby-extras/ ? &quot;https://salsa.debian.org/ruby-team/$pkgname&quot;
 : $maintainer =~ /pkg-javascript/ ? &quot;https://salsa.debian.org/js-team/$pkgname&quot;
 : $maintainer =~ /debian-med-packaging/ ? &quot;https://salsa.debian.org/med-team/$pkgname&quot;
 : $maintainer =~ /team\@neuro.debian.net/ ? &quot;https://salsa.debian.org/neurodebian-team/$pkgname&quot;
 : $maintainer =~ /debian-science-maintainers/ ? &quot;https://salsa.debian.org/science-team/$pkgname&quot;
 : $maintainer =~ /pkg-phototools-devel/ ? &quot;https://salsa.debian.org/debian-phototools-team/$pkgname&quot;
 : $maintainer =~ /pkg-java-maintainers/ ? &quot;https://salsa.debian.org/java-team/$pkgname&quot;
 : $maintainer =~ /r-pkg-team/ ? &quot;https://salsa.debian.org/r-pkg-team/$pkgname&quot;
 :                                                     undef ;
</pre>
<p>and with:</p>
<ul> <li>$maintainer =&gt; &quot;- Maintainer&quot;</li> <li>$pkgname =&gt; &quot;- Source&quot;</li>
</ul> <h3>Vcs-Arch - URL of the VCS repository</h3>
<p>Value of this field should be a string identifying unequivocally the location of the Version Control System repository used to maintain the given package, if available. * identify the Version Control System; currently the following systems are supported by the package tracking system: arch, bzr (Bazaar), cvs, darcs, git, hg (Mercurial), mtn (Monotone), svn (Subversion). It is allowed to specify different VCS fields for the same package: they will all be shown in the PTS web interface.</p>
<p>The information is meant to be useful for a user knowledgeable in the given Version Control System and willing to build the current version of a package from the VCS sources. Other uses of this information might include automatic building of the latest VCS version of the given package. To this end the location pointed to by the field should better be version agnostic and point to the main branch (for VCSs supporting such a concept). Also, the location pointed to should be accessible to the final user; fulfilling this requirement might imply pointing to an anonymous access of the repository instead of pointing to an SSH-accessible version of the same. <i> Optional. Type uniline. </i></p> <h3>Vcs-Bzr - URL of the VCS repository</h3>
<p>Value of this field should be a string identifying unequivocally the location of the Version Control System repository used to maintain the given package, if available. * identify the Version Control System; currently the following systems are supported by the package tracking system: arch, bzr (Bazaar), cvs, darcs, git, hg (Mercurial), mtn (Monotone), svn (Subversion). It is allowed to specify different VCS fields for the same package: they will all be shown in the PTS web interface.</p>
<p>The information is meant to be useful for a user knowledgeable in the given Version Control System and willing to build the current version of a package from the VCS sources. Other uses of this information might include automatic building of the latest VCS version of the given package. To this end the location pointed to by the field should better be version agnostic and point to the main branch (for VCSs supporting such a concept). Also, the location pointed to should be accessible to the final user; fulfilling this requirement might imply pointing to an anonymous access of the repository instead of pointing to an SSH-accessible version of the same. <i> Optional. Type uniline. </i></p> <h3>Vcs-Cvs - URL of the VCS repository</h3>
<p>Value of this field should be a string identifying unequivocally the location of the Version Control System repository used to maintain the given package, if available. * identify the Version Control System; currently the following systems are supported by the package tracking system: arch, bzr (Bazaar), cvs, darcs, git, hg (Mercurial), mtn (Monotone), svn (Subversion). It is allowed to specify different VCS fields for the same package: they will all be shown in the PTS web interface.</p>
<p>The information is meant to be useful for a user knowledgeable in the given Version Control System and willing to build the current version of a package from the VCS sources. Other uses of this information might include automatic building of the latest VCS version of the given package. To this end the location pointed to by the field should better be version agnostic and point to the main branch (for VCSs supporting such a concept). Also, the location pointed to should be accessible to the final user; fulfilling this requirement might imply pointing to an anonymous access of the repository instead of pointing to an SSH-accessible version of the same. <i> Optional. Type uniline. </i></p> <h3>Vcs-Darcs - URL of the VCS repository</h3>
<p>Value of this field should be a string identifying unequivocally the location of the Version Control System repository used to maintain the given package, if available. * identify the Version Control System; currently the following systems are supported by the package tracking system: arch, bzr (Bazaar), cvs, darcs, git, hg (Mercurial), mtn (Monotone), svn (Subversion). It is allowed to specify different VCS fields for the same package: they will all be shown in the PTS web interface.</p>
<p>The information is meant to be useful for a user knowledgeable in the given Version Control System and willing to build the current version of a package from the VCS sources. Other uses of this information might include automatic building of the latest VCS version of the given package. To this end the location pointed to by the field should better be version agnostic and point to the main branch (for VCSs supporting such a concept). Also, the location pointed to should be accessible to the final user; fulfilling this requirement might imply pointing to an anonymous access of the repository instead of pointing to an SSH-accessible version of the same. <i> Optional. Type uniline. </i></p> <h3>Vcs-Git - URL of the VCS repository</h3>
<p>Value of this field should be a string identifying unequivocally the location of the Version Control System repository used to maintain the given package, if available. * identify the Version Control System; currently the following systems are supported by the package tracking system: arch, bzr (Bazaar), cvs, darcs, git, hg (Mercurial), mtn (Monotone), svn (Subversion). It is allowed to specify different VCS fields for the same package: they will all be shown in the PTS web interface.</p>
<p>The information is meant to be useful for a user knowledgeable in the given Version Control System and willing to build the current version of a package from the VCS sources. Other uses of this information might include automatic building of the latest VCS version of the given package. To this end the location pointed to by the field should better be version agnostic and point to the main branch (for VCSs supporting such a concept). Also, the location pointed to should be accessible to the final user; fulfilling this requirement might imply pointing to an anonymous access of the repository instead of pointing to an SSH-accessible version of the same. <i> Optional. Type uniline. </i></p>
<p>Note: Vcs-Git is computed with</p>

<pre>   $pkgname =~ /r-cran-/ ? &quot;https://salsa.debian.org/r-pkg-team/$pkgname.git&quot;
 : $maintainer =~ /pkg-perl/                        ? &quot;https://salsa.debian.org/perl-team/modules/packages/$pkgname.git&quot;
 : $maintainer =~ /pkg-ruby-extras/ ? &quot;https://salsa.debian.org/ruby-team/$pkgname.git&quot;
 : $maintainer =~ /pkg-javascript/ ? &quot;https://salsa.debian.org/js-team/$pkgname.git&quot;
 : $maintainer =~ /debian-med-packaging/ ? &quot;https://salsa.debian.org/med-team/$pkgname.git&quot;
 : $maintainer =~ /team\@neuro.debian.net/ ? &quot;https://salsa.debian.org/neurodebian-team/$pkgname.git&quot;
 : $maintainer =~ /debian-science-maintainers/ ? &quot;https://salsa.debian.org/science-team/$pkgname.git&quot;
 : $maintainer =~ /pkg-phototools-devel/ ? &quot;https://salsa.debian.org/debian-phototools-team/$pkgname.git&quot;
 : $maintainer =~ /pkg-java-maintainers/ ? &quot;https://salsa.debian.org/java-team/$pkgname.git&quot;
 : $maintainer =~ /r-pkg-team/ ? &quot;https://salsa.debian.org/r-pkg-team/$pkgname.git&quot;
 :                                                    '' ;
</pre>
<p>and with:</p>
<ul> <li>$maintainer =&gt; &quot;- Maintainer&quot;</li> <li>$pkgname =&gt; &quot;- Source&quot;</li>
</ul> <h3>Vcs-Hg - URL of the VCS repository</h3>
<p>Value of this field should be a string identifying unequivocally the location of the Version Control System repository used to maintain the given package, if available. * identify the Version Control System; currently the following systems are supported by the package tracking system: arch, bzr (Bazaar), cvs, darcs, git, hg (Mercurial), mtn (Monotone), svn (Subversion). It is allowed to specify different VCS fields for the same package: they will all be shown in the PTS web interface.</p>
<p>The information is meant to be useful for a user knowledgeable in the given Version Control System and willing to build the current version of a package from the VCS sources. Other uses of this information might include automatic building of the latest VCS version of the given package. To this end the location pointed to by the field should better be version agnostic and point to the main branch (for VCSs supporting such a concept). Also, the location pointed to should be accessible to the final user; fulfilling this requirement might imply pointing to an anonymous access of the repository instead of pointing to an SSH-accessible version of the same. <i> Optional. Type uniline. </i></p> <h3>Vcs-Mtn - URL of the VCS repository</h3>
<p>Value of this field should be a string identifying unequivocally the location of the Version Control System repository used to maintain the given package, if available. * identify the Version Control System; currently the following systems are supported by the package tracking system: arch, bzr (Bazaar), cvs, darcs, git, hg (Mercurial), mtn (Monotone), svn (Subversion). It is allowed to specify different VCS fields for the same package: they will all be shown in the PTS web interface.</p>
<p>The information is meant to be useful for a user knowledgeable in the given Version Control System and willing to build the current version of a package from the VCS sources. Other uses of this information might include automatic building of the latest VCS version of the given package. To this end the location pointed to by the field should better be version agnostic and point to the main branch (for VCSs supporting such a concept). Also, the location pointed to should be accessible to the final user; fulfilling this requirement might imply pointing to an anonymous access of the repository instead of pointing to an SSH-accessible version of the same. <i> Optional. Type uniline. </i></p> <h3>Vcs-Svn - URL of the VCS repository</h3>
<p>Value of this field should be a string identifying unequivocally the location of the Version Control System repository used to maintain the given package, if available. * identify the Version Control System; currently the following systems are supported by the package tracking system: arch, bzr (Bazaar), cvs, darcs, git, hg (Mercurial), mtn (Monotone), svn (Subversion). It is allowed to specify different VCS fields for the same package: they will all be shown in the PTS web interface.</p>
<p>The information is meant to be useful for a user knowledgeable in the given Version Control System and willing to build the current version of a package from the VCS sources. Other uses of this information might include automatic building of the latest VCS version of the given package. To this end the location pointed to by the field should better be version agnostic and point to the main branch (for VCSs supporting such a concept). Also, the location pointed to should be accessible to the final user; fulfilling this requirement might imply pointing to an anonymous access of the repository instead of pointing to an SSH-accessible version of the same. <i> Optional. Type uniline. </i></p> <h3>DM-Upload-Allowed - The package may be uploaded by a Debian Maintainer</h3>
<p>If this field is present, then any Debian Maintainers listed in the Maintainer or Uploaders fields may upload the package directly to the Debian archive. For more information see the &quot;Debian Maintainer&quot; page at the Debian Wiki - https://wiki.debian.org/DebianMaintainer. <b>Deprecated</b> <i> Optional. Type uniline. </i></p> <h3>Homepage</h3>
<p><i> Optional. Type uniline. </i></p> <h3>Bugs - Custom bugtracker URL (for third-party packages)</h3>
<p>Provide a custom bug tracker URL</p>
<p>This field is *not* used by packages uploaded to Debian or most derivatives as the distro tooling has a default bugtracker built in. It is primarily useful for third-party provided packages so that bug reporting tooling can redirect the user to their bug tracker. <i> Optional. Type uniline. </i></p> <h3>Origin - Custom origin (for third-party packages)</h3>
<p>Declare the origin of the package.</p>
<p>This field is *not* used by packages uploaded to Debian or most derivatives as the origin would be the distribution. It is primarily useful for third-party provided packages as some tools will detect this field and change behavior, for instance by informing the user that the package is a third-party package. <i> Optional. Type uniline. </i></p> <h3>Rules-Requires-Root - Defines if access to root (or fakeroot) is required during build.</h3>
<p>Depending on the value of the Rules-Requires-Root field, the package builder (e.g. dpkg-buildpackage) may run the debian/rules target as an unprivileged user and provide a gain root command. This command allows the debian/rules target to run particular subcommands under (fake)root. Can be 'no', 'binary-targets' (default)), or a space separated list of keywords containing a forward slash (e.g. &quot;/&quot;).</p>
<p>For details, see section 5.6.31.2 of Debian policy &lt;https://www.debian.org/doc/debian-policy/ch-controlfields.html#rules-requires-root&gt; <i> Optional. Type uniline. </i></p>
<p>Here are some explanations on the possible values:</p>
<dl> 
<dt>'.+/'</dt> 
<dd>Space separated list of keywords. These keywords must always contain a forward slash, which sets them apart from the other possible values of Rules-Requires-Root. When this list is provided, the builder must provide a gain root command (as defined in debian/rules and Rules-Requires-Root) or pretend that the value was set to binary-targets, and both the builder and the package's debian/rules script must downgrade accordingly.</dd> 
<dt>'binary-targets'</dt> 
<dd>(Default) Declares that the package will need the root (or fakeroot) when either of the binary, binary-arch or binary-indep targets are called. This is how every tool behaved before this field was defined.</dd> 
<dt>'no'</dt> 
<dd>Declares that neither root nor fakeroot is required. Package builders (e.g. dpkg-buildpackage) may choose to invoke any target in debian/rules with an unprivileged user.</dd>
</dl> <h3>X-DH-Compat - Declare debhelper compat level (used for experimental compat levels)</h3>
<p>The &quot;X-DH-Compat&quot; field is accepted by &quot;debhelper&quot; as a way to declare the &quot;debhelper compat level&quot;. Though, whenever possible, it is better to add &quot;debhelper-compat (= N)&quot; to &quot;Build-Depends&quot; as a way to declare the debhelper compat level.</p>
<p>This field does <b>not</b> count as a build-dependency, so the package will still need an explicit build-dependency on &quot;debhelper&quot; on top of this field. As of &quot;debhelper compat&quot; level 14, this is the only supported way to request a &quot;debhelper compat&quot; level that is not yet stable.</p>
<p>Example:</p>

<pre>    Source: foo
    Build-Depends: debhelper (&gt;= 13.26~)
    # Use the experimental compat 14
    X-DH-Compat: 14
    # ...
</pre>
<p>This field replaces the &quot;debian/compat&quot; file that was the prior way of declaring unstable and experimental &quot;debhelper compat&quot; levels. <i> Optional. Type uniline. </i></p> <h3>X-Cargo-Crate - Name of the Rust cargo crate packaged in this source package</h3>
<p>This fields contains the name of the Rust cargo crate, which is packaged in this source package.</p>
<p>It is used by Debian's Rust tooling to reliably identify the crate when it needs it. The source package name is not always sufficient for this purpose. As an example, the package name for the `utf-8` crate can both be read as `utf` with a major version of `8` or a as the crate name `utf-8`. This field is used to avoid the ambiguity. It is recommended to always include it for Rust packages. <i> Optional. Type uniline. </i></p> <h3>XS-Python-Version</h3>
<p><b>Deprecated</b> <i> Optional. Type uniline. </i></p> <h3>X-Python-Version - supported versions of Python</h3>
<p>This field specifies the versions of Python (not versions of Python 3) supported by the source package. When not specified, they default to all currently supported Python (or Python 3) versions. For more detail, See python policy &lt;https://www.debian.org/doc/packaging-manuals/python-policy/ch-module_packages.html#s-specifying_versions&gt; <i> Optional. Type uniline. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>all</dd>
</dl>
<p>Note: X-Python-Version is migrated with</p>

<pre> my $old = $xspython ;
 my $new ;
 if ($old =~ /,/) {
    # list of versions
    my @list = sort split /\s*,\s*/, $old ;
    $new = &quot;&gt;= &quot;. (shift @list) . &quot;, &lt;&lt; &quot; .  (pop @list) ;
 }
 elsif ($old =~ /-/) {
    my @list = sort grep { $_ ;} split /\s*-\s*/, $old ;
    $new = &quot;&gt;= &quot;. shift @list ;
    $new .= &quot;, &lt;&lt; &quot;. pop @list if @list ;
 }
 else {
    $new = $old ;
 }
 $new ;
</pre>
<p>and with:</p>
<dl> 
<dt>•</dt> 
<dd>$xspython =&gt; &quot;- XS-Python-Version&quot;</dd>
</dl> <h3>X-Python3-Version - supported versions of Python3</h3>
<p>This field specifies the versions of Python 3 supported by the package. For more detail, See python policy &lt;https://www.debian.org/doc/packaging-manuals/python-policy/ch-module_packages.html#s-specifying_versions&gt; <i> Optional. Type uniline. </i></p> <h3>XS-Ruby-Versions</h3>
<p>indicate the versions of the interpreter supported by the library. <b>Deprecated</b> <i> Optional. Type uniline. </i></p> <h3>Synopsis - Common base synopsis for all packages via substvar</h3> <h2>NAME</h2>
<p>This field contains a human-readable synopsis of the package. However, it is not used directly. Binary packages can reference it via the &quot;${{source:Synopsis}}&quot; substvars. Without any of these substvars, the &quot;Synopsis&quot; (part of the &quot;Description&quot; field) of the &quot;Source&quot; stanza remains unused. The Synopsis is a short &quot;noun-phrase&quot; intended to provide a one-line summary of a package.</p>
<p>The Synopsis is usually displayed in cases where there is limited space such as when reviewing the search results from &quot;apt search foo&quot;. It is often a good idea to imagine that the Synopsis part is inserted into a sentence like &quot;The package provides {{Synopsis-goes-here}}&quot;.</p>
<p>Please see control field doc &lt;https://www.debian.org/doc/debian-policy/ch-controlfields.html#description&gt; for more details about the description field and suggestions for how to write it. <br/> Optional. Type string.</p> <h3>Description - Common base description for all packages via substvar</h3> <h2>NAME</h2>
<p>This field contains a human-readable description of the package. However, it is not used directly. Binary packages can reference parts it via the &quot;${{source:Extended-Description}}&quot; substvars. Without this substvars, the &quot;Description&quot; field of the &quot;Source&quot; stanza remains unused.</p>
<p>The Extended Description is a standalone description that should describe what the package does and how it relates to the rest of the system (in terms of, for example, which subsystem it is which part of).</p>
<p>Please see control field doc &lt;https://www.debian.org/doc/debian-policy/ch-controlfields.html#description&gt; for more details about the description field and suggestions for how to write it. <br/> Optional. Type string.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>cme</dd>
</dl> <h2>AUTHOR</h2>
<dl> 
<dt>Dominique Dumont</dt> 

</dl> <h2>COPYRIGHT</h2>
<dl> 
<dt>2010,2011 Dominique Dumont</dt> 

</dl> <h2>LICENSE</h2>
<dl> 
<dt>LGPL2</dt> 

</dl>
