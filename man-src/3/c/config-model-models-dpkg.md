---
title: "Config::Model::models::Dpkg(3)"
name: "config-model-models-dpkg"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-models-dpkg/"
description: "Config::Model::models::Dpkg – Configuration class Dpkg"
---

<p>Config::Model::models::Dpkg – Configuration class Dpkg</p> <h2>DESCRIPTION</h2>
<p>Configuration classes used by Config::Model</p>
<p>Model of Debian source package files (e.g debian/control, debian/copyright...)</p> <h2>Elements</h2> <h3>my_config</h3>
<p>This element contains a set of parameters to tune the behavior of this dpkg editor. You can for instance specify e-mail replacements. These parameters are stored in ~/.dpkg-meta.yml or ~/.local/share/.dpkg-meta.yml. These parameters can be applied to all Debian packages you maintain in this unix account. <i> Optional. Type node of class Dpkg::Meta . </i></p> <h3>compat</h3>
<p>compat file defines the debhelper compatibility level. <i> Optional. Type integer. </i></p> <h3>control</h3>
<p>Package control file. Specifies the most vital (and version-independent) information about the source package and about the binary packages it creates. <i> Optional. Type node of class Dpkg::Control . </i></p> <h3>rules - package build rules</h3>
<p>debian/rules is a makefile containing all instructions required to build a debian package. <i> Optional. Type string. </i></p>
<dl> 
<dt>default value :</dt> 
<dd>#!/usr/bin/make -f # See <b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7) (uncomment to enable) # output every command that modifies files on the build system. #DH_VERBOSE = 1 <p># see EXAMPLES in <b><a href="/docs/linux/man/1-dpkg-buildflags/">dpkg-buildflags</a></b>(1) and read /usr/share/dpkg/* DPKG_EXPORT_BUILDFLAGS = 1 include /usr/share/dpkg/default.mk</p> <p># see FEATURE AREAS in <b><a href="/docs/linux/man/1-dpkg-buildflags/">dpkg-buildflags</a></b>(1) #export DEB_BUILD_MAINT_OPTIONS = hardening=+all</p> <p># see ENVIRONMENT in <b><a href="/docs/linux/man/1-dpkg-buildflags/">dpkg-buildflags</a></b>(1) # package maintainers to append CFLAGS #export DEB_CFLAGS_MAINT_APPEND = -Wall -pedantic # package maintainers to append LDFLAGS #export DEB_LDFLAGS_MAINT_APPEND = -Wl,--as-needed</p> <p># main packaging script based on dh7 syntax %: 	dh $@</p> </dd>
</dl> <h3>changelog</h3>
<p>Dummy changelog entry with a dummy date. Don't forget to change the version number. Use dch command to update. <i> Optional. Type string. </i></p>
<p>Note: changelog is computed with</p>

<pre> $pkg_name (0.0.0.0-0) UNRELEASED; urgency=medium
 
   * ...
 
  -- $name &lt;$mail&gt;  Wed, 18 Jan 2017 18:28:23 +0100
</pre>
<p>and with:</p>
<ul> <li>$mail =&gt; &quot;! my_config email&quot;</li> <li>$name =&gt; &quot;! my_config fullname&quot;</li> <li>$pkg_name =&gt; &quot;! control source Source&quot;</li>
</ul> <h3>scan-copyright-patterns</h3>
<p>This parameter is used by &quot;cme update dpkg-copyright&quot;. This command scans all source files to get copyright and license information. By default, the decision whether to scan a file or not is left to licensecheck. You can override this behavior using this parameter.</p>
<p>See &quot;electing or ignoring files to scan&quot; in Dpkg::Copyright::Scanner for more details. <i> Optional. Type node of class Dpkg::Copyright::ScanPatterns . </i></p> <h3>fill-copyright-blanks - Provides missing copyright info for cme update</h3>
<p>This parameter is used by &quot;cme update dpkg-copyright command&quot;.</p>
<p>Sometimes, upstream coders are not perfect: some source files cannot be parsed correctly or some legal information is missing. A file without copyright and license information is skipped. On the other hand, a file with either copyright or license missing will be used. Unfortunately, this will prevent a correct grouping and merging of copyright entries. Instead of patching upstream source files to fill the blank, you can specify the missing information in a special file. <i> Optional. Type node of class Dpkg::Copyright::FillBlanks . </i></p> <h3>fix.scanned.copyright</h3>
<p>Instructions to alter or set specific copyright entries in &quot;debian/fix.scanned.copyright&quot; file. Each line of this file follows the syntax described in Config::Model::Loader to modify copyright information.</p>
<p>See &quot;Tweak copyright entries&quot; in Config::Model::Dpkg::Copyright for more details. <i> Optional. Type string. </i></p> <h3>copyright - copyright and license information</h3>
<p>copyright and license information of all files contained in this package. <i> Optional. Type node of class Dpkg::Copyright . </i></p> <h3>install</h3>
<p>List the files to install into each package and the directory they should be installed to.</p>
<p>Here's the mapping between the debian install files and the install key:</p>
<ul> <li>&quot;.&quot; -&gt; &quot;debian/install&quot;</li> <li>&quot;package&quot; -&gt; &quot;debian/package.install&quot;</li> <li>&quot;package/arch&quot; -&gt; &quot;debian/package.install.arch&quot;</li> <li>&quot;package.docs&quot; -&gt; &quot;debian/package.docs&quot;</li>
</ul>
<p><i> Optional. Type hash of node of class Dpkg::Install . </i></p> <h3>examples</h3>
<p>List of examples files (or directories) to install into &quot;/usr/share/doc/package/examples&quot;</p>
<p>First, use the package name as the key of the hash.</p>
<p>This hash has a &quot;content&quot; element, which is a list of values. Each value contains a line of &quot;debian/&lt;package&gt;.examples&quot;.</p>
<p>The syntax of these line is explained in <b><a href="/docs/linux/man/1-dh_installexamples/">dh_installexamples</a></b>(1). <i> Optional. Type hash of node of class Dpkg::Install . </i></p> <h3>not-installed</h3>
<p>List the files that are deliberately not installed in any binary package. Paths listed in this file are (only) ignored by the check done via --list-missing (or --fail-missing). However, it is not a method to exclude files from being installed. Please use --exclude for that.</p>
<p>Please keep in mind that dh_install will not expand wildcards in this file. <i> Optional. Type list of uniline. </i></p> <h3>source</h3>
<p><i> Optional. Type node of class Dpkg::Source . </i></p> <h3>lintian-overrides</h3>
<p>Contains the lintian overrides parameters from all lintian overrides files contained in &quot;debian/*lintian-overrides&quot;.</p>
<p>plain &quot;lintian-overrides&quot; file is contained in &quot;.&quot; element.</p>
<p>Other files are contained in basename element.</p>
<p>For instance, &quot;debian/foo.lintian-overrides&quot; is contained in &quot;foo&quot; element.</p>
<p>Likewise, override for source package is contained in &quot;source&quot; element.</p>
<p>For more detail, see lintian doc &lt;https://lintian.debian.org/manual/index.html#overrides&gt;</p>
<p>Unknown lintian tags trigger a warning.</p>
<p><i> Optional. Type hash of string. </i></p> <h3>clean - list of files to clean</h3>
<p>list of files to remove when dh_clean is run. Files names can include wild cards. For instance:</p>

<pre> build.log
 Makefile.in
 */Makefile.in
 */*/Makefile.in
</pre>
<p><i> Optional. Type list of uniline. </i></p> <h3>bugfiles</h3>
<p><i> Optional. Type hash of node of class Dpkg::BugFiles . </i></p> <h3>package-scripts</h3>
<p><i> Optional. Type hash of node of class Dpkg::PackageScripts . </i></p> <h3>patches - Debian patches applied to original sources</h3>
<p>Series of patches applied by Debian. Note that you cannot change the order of patches in the series. Use quilt for this task. Comments in series file are skipped and not shown in annotation. <i> Optional. Type hash of node of class Dpkg::Patch . </i></p> <h3>dirs - Extra directories</h3>
<p>This file specifies any directories which we need but which are not created by the normal installation procedure (make install DESTDIR=... invoked by dh_auto_install). This generally means there is a problem with the Makefile.</p>
<p>Files listed in an install file don't need their directories created first.</p>
<p>It is best to try to run the installation first and only use this if you run into trouble. There is no preceding slash on the directory names listed in the dirs file. <i> Optional. Type list of uniline. </i></p> <h3>docs</h3>
<p>This file specifies the file names of documentation files we can have <b><a href="/docs/linux/man/1-dh_installdocs/">dh_installdocs</a></b>(1) install into the temporary directory for us.</p>
<p>By default, it will include all existing files in the top-level source directory that are called BUGS, README*, TODO etc. <i> Optional. Type list of uniline. </i></p> <h3>watch</h3>
<p>watch file used by uscan to monitor upstream sources. <i> Optional. Type string. </i></p> <h3>tests</h3>
<p>Debian CI test suite specification. See README.package-tests.rst &lt;https://salsa.debian.org/ci-team/autopkgtest/blob/master/doc/README.package-tests.rst&gt; for more details. <i> Optional. Type warped_node of class Dpkg::Tests . </i></p> <h3>upstream-metadata - Upstream Metadata Specification</h3>
<p>The upstream metadata file is meant to contain machine-readable metadata about the upstream project, its community and processes.</p>
<p>Information in this file should not be specific to Debian, and be relevant for other distributions as well.</p>
<p><i> Optional. Type node of class Dpkg::Upstream::Metadata . </i></p> <h2>SEE ALSO</h2>
<ul> <li>cme</li> <li>Config::Model::models::Dpkg::BugFiles</li> <li>Config::Model::models::Dpkg::Control</li> <li>Config::Model::models::Dpkg::Copyright</li> <li>Config::Model::models::Dpkg::Copyright::FillBlanks</li> <li>Config::Model::models::Dpkg::Copyright::ScanPatterns</li> <li>Config::Model::models::Dpkg::Install</li> <li>Config::Model::models::Dpkg::Meta</li> <li>Config::Model::models::Dpkg::PackageScripts</li> <li>Config::Model::models::Dpkg::Patch</li> <li>Config::Model::models::Dpkg::Source</li> <li>Config::Model::models::Dpkg::Tests</li> <li>Config::Model::models::Dpkg::Upstream::Metadata</li>
</ul> <h2>AUTHOR</h2>
<dl> 
<dt>Dominique Dumont</dt> 

</dl> <h2>COPYRIGHT</h2>
<dl> 
<dt>2010-2015 Dominique Dumont</dt> 

</dl> <h2>LICENSE</h2>
<dl> 
<dt>LGPL2</dt> 

</dl>
