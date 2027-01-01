---
title: "Lintian::Tutorial::WritingTests(3)"
name: "lintian-tutorial-writingtests"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lintian-tutorial-writingtests/"
description: "Lintian::Tutorial::WritingTests – Short tutorial on writing tests"
---

<p>Lintian::Tutorial::WritingTests -- Short tutorial on writing tests</p> <h2>SYNOPSIS</h2>
<p>Warning: This document may be out of date.</p><p>This document attempts to be a short / quick tutorial to the Lintian test suite from a test-writer's perspective. As such, it will only cover the standard type of tests (from the "tests" suite).</p><p>The guide will involve writing a test for the "deb/pkg-check" check, which was documented in the Lintian::Tutorial::WritingChecks tutorial.</p><p>For running tests, please see Lintian::Tutorial::TestSuite instead.</p><h2>DESCRIPTION</h2>
<p>The Lintian test suite is divided into several parts. These are:</p>
<ul> <li>scripts <p>Small (Perl) &quot;prove&quot; tests. These assert that code style, data files and/or self-contained code units (i.e. unit tests) work as intended. They are <b>not</b> used for testing Lintian tags.</p> </li> <li>tags <p>These tests all test for the presence of tags after building test packages using skeletons. For most cases, we recommend</p>  <pre> Skeleton: upload-non-native
    </pre> <p>suites are small test suites that test some particular tags for <i>.changes</i>, <i>.deb</i> or <i>.dsc</i> files. Typically, you will find the more exotic tags here, which require some special fiddling and cannot be built by a &quot;standard&quot; dh7 + dpkg build.</p> </li> <li>literal <p>These tests look to match the literal output of Lintian. These tests are useful as general false positives. They also catch Lintian messages unrelated to tags.</p> </li>
</ul>
<p>With this in mind, let us move on to the scope.</p> <h3>Scope of the tutorial</h3>
<p>WARNING: THE REMAINDER OF THIS TUTORIAL IS OUT OF DATE.</p>
<p>The &quot;tests&quot; suite alone is fairly complex on its own. To keep things simple, the tutorial will limit itself to creating a &quot;native&quot; package with no special requirements in the &quot;tests&quot; suite.</p>
<p>In particular, note that the tags <i>must not</i> be <i>pedantic</i> for this to work. If you followed the check writing tutorial and made the tags pedantic, please change them into &quot;I&quot;, &quot;W&quot; or &quot;E&quot; tags.</p>
<p>Once the basics are covered, you should be better equipped to deal with the other (&quot;tag testing&quot;) suites or using other features of the &quot;tests&quot; suite (e.g. pedantic tags).</p> <h3>The design of the Lintian test suite</h3>
<p>The basic design of the Lintian test suite can be summed up as <i>less is more</i>. The Debian build system is changing all the time (albeit, slowly) and sometimes it deprecates or breaks existing features.</p>
<p>With over 400 tests all featuring the same basic parts, the test suite features several tricks to keep up with the pace. It uses &quot;skeletons&quot; (template) directories to seed the package structures and template files to fill in the basic files (e.g. &quot;debian/control&quot; and &quot;debian/changelog&quot;).</p>
<p>This means that when a new standards-version comes along, debhelper deprecates a feature or (more likely) Lintian adds a new tag, the majority of the tests can quickly be adapted with only a minor effort.</p>
<p>Since pedantic tags tend to require additional effort to avoid, most Lintian tests do <b>not</b> run with pedantic tags enabled.</p> <h3>The basics of a &quot;native&quot; package in the &quot;tests&quot; suite</h3>
<p>For starters, you need 2 files and 1 directory, which will be placed in <i>t/tests/&lt;test-name&gt;</i>.</p>
<p><i>The desc file (mandatory)</i></p>
<p>This is the test description file. It is a deb822 file (i.e. same syntax as <i>debian/control</i>), which contains a number of fields.</p>
<p>Let's start with the following template:</p>

<pre> Testname: pkg-deb-check-general
 Version: 1.0
 Description: General test of the pkg/deb-check check
 Test-For:
  missing-multi-arch-field
  missing-pre-depends-on-multiarch-support
</pre>
<p>This defines the name of the test, its sequence number (i.e. how early it should be run), the version of the <i>generated</i> package, a description and the tags you intend to test for.</p>
<p>In case you were wondering why &quot;invalid-multi-arch-field&quot; is not listed, then it is because dpkg will not allow us to use an invalid Multi-Arch value. Therefore, that particular tag would have to be tested in the &quot;debs&quot; suite instead.</p>
<p>Note that the value of the Testname field (as Source field), Version field and Description field (as the synopsis) <i>will</i> be used in the package. As such, they must obey the normal requirements for these purposes.</p>
<p>Please keep the following conventions in mind:</p>
<ul> <li>The Testname should be &quot;&lt;check-name&gt;-&lt;test-name&gt;&quot; <p>Note that regular Lintian checks do <i>not</i> have a &quot;/&quot;, so the naming convention works slightly better there.</p> </li> <li>The Version should always be &quot;1.0&quot; unless the test requires anything else. <p>For non-native packages, the default would be &quot;1.0-1&quot;.</p> </li>
</ul>
<p><i>The &quot;tags&quot; file (mandatory, but may be empty)</i></p>
<p>This file contains the <i>sorted</i> &quot;expected&quot; output of lintian. Assuming all of the tags are &quot;I&quot; tags, the file should look something like:</p>

<pre> I: pkg-deb-check-general-missing-ma: missing-multi-arch-field
 I: pkg-deb-check-general-missing-pred: missing-pre-depends-on-multiarch-support
</pre>
<p><i>The &quot;debian/&quot; directory (optional, but usually needed)</i></p>
<p>The unpacked debian package in its full glory. Note that this means that the (e.g.) <i>debian/rules</i> file would be <i>t/tests/&lt;test-name&gt;/debian/debian/rules</i> (note the double &quot;debian/&quot;).</p>
<p>The directory is seeded from <i>t/templates/tests/&lt;skeleton&gt;/</i>, where <i>skeleton</i> is the value of the &quot;Skeleton&quot; field from the &quot;desc&quot; file.</p>
<p>For this test, you only need a specialized control file. This file could look something like:</p>

<pre> Source: {$source}
 Priority: extra
 Section: {$section}
 Maintainer: {$author}
 Standards-Version: {$standards_version}
 Build-Depends: {$build_depends}
 
 Package: {$source}-missing-ma
 Architecture: {$architecture}
 Depends: $\{shlibs:Depends\}, $\{misc:Depends\}
 Description: {$description} (invalid)
  This is a test package designed to exercise some feature or tag of
  Lintian.  It is part of the Lintian test suite and may do very odd
  things.  It should not be installed like a regular package.  It may
  be an empty package.
  .
  Missing M-A field.
 
 Package: {$source}-missing-pred
 Architecture: any
 Depends: $\{shlibs:Depends\}, $\{misc:Depends\}
 Multi-arch: same
 Description: {$description} (pre-depends)
  This is a test package designed to exercise some feature or tag of
  Lintian.  It is part of the Lintian test suite and may do very odd
  things.  It should not be installed like a regular package.  It may
  be an empty package.
  .
  Missing Pre-Depends.
</pre>
<p><i>Running the test</i></p>
<p>At this point, the test is in fact ready to be executed. It can be run by using:</p>

<pre> $ debian/rules runtests onlyrun=pkg-deb-check-general
 OR
 $ private/runtests --dump-logs t debian/test-out pkg-deb-check-general
</pre>
<p>However, it will not emit the correct tags unless pkg/deb-check is part of the debian/main lintian profile. If your check is a part of a different profile, add the &quot;Profile: &lt;name&gt;&quot; field to the &quot;desc&quot; file.</p>
<p>With this, the tutorial is over. Below you will find some more resources that may be useful to your future test writing work.</p> <h2>REFERENCES / APPENDIX</h2> <h3>A step-by-step guide of how a test case works</h3>
<p>Basically, the tag-testing test cases all involve building a package and running lintian on the result. The &quot;tests&quot; suite does a full build with dpkg-buildpackage, the other suites &quot;hand-craft&quot; only the type of artifacts they are named after (e.g. &quot;source&quot; produces only source packages).</p>
<p><i>A test in the &quot;tests&quot; suite</i></p>
<p>The basic process of a lintian test in the &quot;tests&quot; suite.</p>
<dl> 
<dt>1.</dt> 
<dd>Copy the &quot;upstream&quot; skeleton dir into the build dir (non-native only)</dd> 
<dt>2.</dt> 
<dd>Copy the &quot;upstream&quot; dir from the test into the build dir (if present, non-native only)</dd> 
<dt>3.</dt> 
<dd>Run the &quot;pre_upstream&quot; hook (if present, non-native only)</dd> 
<dt>4.</dt> 
<dd>Assemble the upstream tarball (non-native only)</dd> 
<dt>5.</dt> 
<dd>Copy the &quot;debian&quot; skeleton dir into the build dir</dd> 
<dt>6.</dt> 
<dd>Copy the &quot;debian&quot; directory from the test into the build dir (if present)</dd> 
<dt>7.</dt> 
<dd>Create debian/control and debian/changelog from &quot;<i>&lt;file&gt;</i>.in&quot; if they do not exist.</dd> 
<dt>8.</dt> 
<dd>Create an empty watch file (if missing, non-native only)</dd> 
<dt>9.</dt> 
<dd>Run the &quot;pre_build&quot; hook (if present)</dd> 
<dt>10.</dt> 
<dd>Run dpkg-buildpackage</dd> 
<dt>11.</dt> 
<dd>Run lintian on the build result</dd> 
<dt>12.</dt> 
<dd>Run the &quot;post_test&quot; hook (if present)</dd> 
<dt>13.</dt> 
<dd>Run the &quot;test_calibration&quot; hook (if present), which may produce a new &quot;expected output file&quot;.</dd> 
<dt>14.</dt> 
<dd>Compare the result with the expected output.</dd>
</dl>
<p>Note that the majority of the steps are conditional on native/non-native packages or presence of hooks.</p>
<p><i>A test in the &quot;debs&quot; and the &quot;source&quot; suite</i></p>
<p>The &quot;debs&quot; and the &quot;source&quot; suite share the same basic steps, which are:</p>
<dl> 
<dt>1.</dt> 
<dd>Copy the skeleton dir into the build dir</dd> 
<dt>2.</dt> 
<dd>Copy the test directory files into the build dir</dd> 
<dt>3.</dt> 
<dd>Create changelog, control, and (debs-only) Makefile from &quot;<i>&lt;file&gt;</i>.in&quot; if they do not exist.</dd> 
<dt>4.</dt> 
<dd>Run make in the build dir</dd> 
<dt>5.</dt> 
<dd>Run lintian on the produced artifact (there must be exactly one)</dd> 
<dt>6.</dt> 
<dd>Compare the result with the expected output.</dd>
</dl>
<p><i>A test in the &quot;changes&quot; suite</i></p>
<p>The changes test is fairly simple as there is not much building. The steps are as the following:</p>
<dl> 
<dt>1.</dt> 
<dd>Find or compute the test artifact as the following:</dd>
</dl> <ul> <li>If <i>&lt;test-dir&gt;/&lt;test-name&gt;.changes</i> exists, it is used as the artifact.</li> <li>Otherwise, copy <i>&lt;test-dir&gt;/&lt;test-name&gt;.changes.in</i> into the build dir and use it as a template to create <i>&lt;build-dir&gt;/&lt;test-name&gt;.changes</i>. The result is then used as the artifact to test.</li>
</ul> 
<dl> 
<dt>2.</dt> 
<dd>Run lintian run on the artifact</dd> 
<dt>3.</dt> 
<dd>Compare the result with the expected output</dd>
</dl> <h3>The full layout of a test in the &quot;tests&quot; suite</h3>
<p>Each test in the &quot;tests&quot; suite is placed in <i>t/tests/&lt;check&gt;-&lt;name&gt;</i>. In these you will find some of the following files:</p>
<ul> <li>desc (mandatory) <p>This is the test description file. It is a deb822 file (i.e. same syntax as <i>debian/control</i>), which contains a number of fields.</p> </li> <li>tags (mandatory, but may be empty) <p>This file contains the &quot;expected&quot; output of lintian.</p> <p>This is generally sorted, though a few tests rely on the order of the output. This can be controlled via the &quot;Sort&quot; field in the &quot;desc&quot; file.</p> </li> <li>debian/ (optional, but usually what you need) <p>The unpacked debian package. For &quot;native&quot; package tests, this is <i>also</i> the &quot;upstream&quot; part. For &quot;non-native&quot; package tests, this can be used to override files in the &quot;upstream&quot; part (rarely needed).</p> <p>The actual packaging files (e.g. <i>debian/rules</i>) would be in</p>  <pre> I&lt;&lt; t/tests/&lt;test-name&gt;/debian/debian/rules &gt;&gt;
    </pre> <p>Note the double &quot;debian&quot;.</p> <p>This part is seeded from <i>t/templates/tests/&lt;skeleton&gt;/</i>, where <i>skeleton</i> is the value of the &quot;Skeleton&quot; field from the &quot;desc&quot; file.</p> </li> <li>upstream/ (optional, rarely needed) <p>This directory is the used to create the &quot;upstream&quot; tarball for &quot;non-native&quot; package tests. Since most tags are emitted for both &quot;native&quot; and &quot;non-native&quot; tests, it is simpler (and slightly faster) to use &quot;native&quot; packages for most tests.</p> <p>The files here should also be present with the same contents in the debian directory unless you're intentionally creating a diff. However, as normal with a Debian package, you can omit files entirely from the debian directory and the deletions will be ignored by dpkg-buildpackage.</p> <p>The directory will be seeded from <i>t/templates/tests/&lt;skeleton&gt;.upstream/</i>, where <i>skeleton</i> is the value of the &quot;Skeleton&quot; field from the &quot;desc&quot; file.</p> </li> <li>post_test (optional, rarely needed) <p>This script (if present) is a sed script that can be used to &quot;massage&quot; the output of lintian before comparing it with the &quot;expected output&quot;.</p> <p>The most common use for this script is to remove the architecture name, multi-arch path, drop hardening tags or exact standards-version number from tags output. Here are some examples files used:</p>  <pre>  # Remove the exact standards version, so the tags file will not need
  # to be updated with every new standards-version
  s/\(current is ([0-9]+\.)+[0-9]\)/(current is CURRENT)/
  # Drop all hardening tags (they can differ between architectures)
  /: hardening-.*/ d
  # Massage e.g. usr/lib/i386-linux-gnu/pkgconfig into a generic path
  s, usr/lib/[^/]+/pkgconfig/, usr/lib/ARCH/pkgconfig/,
    </pre> <p>It may be useful for other cases where the output of Lintian may change on different systems.</p> </li> <li>pre_build / pre_upstream (optional, special case usage) <p>If present and executable, these scripts can be used to mess with the package directory and (what will become) the upstream tarball.</p> <p>Their common use case is to create files in the tarballs that cannot (or preferably should not) be included in the revision control system. Common cases include &quot;binary&quot;, &quot;minimized&quot; files or files with &quot;weird&quot; names such as backslashes or non UTF-8 characters.</p> <p>Both scripts receive a directory as first argument, which is the directory they should work on. For:</p> </li>
</ul> <ul> <li>pre_upstream <p>The script will be run before the upstream tarball is compiled. The first argument is the directory that will be included in the upstream tarball.</p> </li> <li>pre_build <p>The script will be run before dpkg-buildpackage is invoked. The first argument is the directory of the unpacked debian source package.</p> </li>
</ul> 
<dl> 
<dt>-</dt> 
<dd>test_calibration (optional, special case usage) <p>If present and executable, this script will be invoked <b>after</b> lintian <i>and</i> post_test (if present) have been run. The script can then modify the expected output <i>and</i> the actual output.</p> <p>This is useful for those extremely rare cases where post_test is insufficient to handle the requirements. So far, this has only been needed for the hardening checks, where the output differs between architectures.</p> <p>The script will be passed 3 arguments:</p> </dd>
</dl> <ul> <li>Path to the &quot;expected output&quot; file (read-only) <p>This is the &quot;tags&quot; file from the test suite and <b>must not</b> be modified.</p> </li> <li>Path to the &quot;actual output&quot; file (read-write) <p>This is the file as lintian and post_test created it.</p> </li> <li>Path to the &quot;calibrated expected output&quot; (create+write) <p>This file does not exist and should be created by the script, if it wishes to change the &quot;expected output&quot;. If this file exists when the script terminates, this file will be used instead of the original &quot;expected output&quot; file.</p> </li>
</ul>  <h2>SEE ALSO</h2>
<p>The READMEs in the suites: <i>t/tests/README</i>, <i>t/changes/README</i>, <i>t/debs/README</i> and <i>t/source/README</i>.</p>
<p>Lintian::Tutorial::WritingChecks, Lintian::Tutorial::TestSuite</p>
