---
title: "gem2deb-test-runner(1)"
name: "gem2deb-test-runner"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gem2deb-test-runner/"
description: "gem2deb-test-runner – runs test suite contained in Debian Ruby packages"
---

<p>gem2deb-test-runner – runs test suite contained in Debian Ruby packages</p> <h2>SYNOPSIS</h2>
<pre><code>gem2deb-test-runner [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>gem2deb-test-runner</b> runs the tests shipped inside a source Debian Ruby package. The way the tests are run is configured in one of the three files: <i>debian/ruby-test-files.yaml</i>, <i>debian/ruby-tests.rake</i>, <i>debian/ruby-tests.rb</i>. See the <b>FILES</b> section in <b>dh_ruby</b>(1) for details.</p>
<p>If called without argument in the root of the source package after the package is built and installed under debian/<i>package_name</i>, then the tests will be run using the files of the package installed under debian/<i>package_name</i>. This call is part of the <b>dh_ruby</b>(1) sequence when building a Ruby package with gem2deb.</p>
<p>If the option <b>--autopkgtest</b> is used, the package needs to be installed on the system. <b>gem2deb-test-runner</b> will not try to load files under debian/ and will move away temporarily the lib/ and ext/ directory to ensure the test suite is run against the installed package. This is used in the context of automatic as-installed package testing, through the autopkgtest framework.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--autopkgtest</b></dt> 
<dd>Run the tests against the installed package for automatic as-installed package testing. Useful in conjunction with <b>adt-run</b>(1).</dd> 
<dt><b>-c</b>, <b>--check-dependencies</b></dt> 
<dd>Before running the tests, checks whether all dependencies of the package, as declared in the Rubygems metadata, are present. Makes the program exit with a non-zero status code (i.e. fails) if they aren't.</dd> 
<dt><b>-b</b>, <b>--check-bundler</b></dt> 
<dd>Check that the package can be correctly loaded by bundler. This tests that the package can be loaded properly by bundler with the following two types of Gemfiles. One lists the package as a top-level dependency:  <pre>  gem &quot;foo&quot;
    </pre> <p>This will be tested by calling `<b>ruby -rbundler/setup</b>`.</p> <p>The other type includes the package in a group:</p>  <pre>  group :test do
    gem &quot;foo&quot;
  end
    </pre> <p>That will be tested by calling `<b>ruby -rbundler -e 'Bundler.require(:test)'</b>`.</p> </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>GEM2DEB_TEST_RUNNER</dt> 
<dd>Used to pass options to gem2deb-test-runner via the environment. For example, to make gem2deb-test-runner check dependencies during package build, you can add the following to <i>debian/rules</i>:</dd>
</dl> 
<p>export GEM2DEB_TEST_RUNNER = --check-dependencies</p>  <h2>EXIT STATUS</h2>
<ul> <li>0 if tests pass.</li> <li>1 if tests fail.</li> <li>77 if <b>--autopkgtest</b> was passed and <b>gem2deb-test-runner</b> cannot determine how to run the test suite.</li>
</ul> <h2>SEE ALSO</h2>
<p><b>dh_ruby</b>(1), <b>gem2deb</b>(1)</p>
