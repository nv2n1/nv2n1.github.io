---
title: "dh_ruby(1)"
name: "dh_ruby"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_ruby/"
description: "dh_ruby – debhelper build system for Ruby software"
---

<p>dh_ruby – debhelper build system for Ruby software</p> <h2>SYNOPSIS</h2>
<pre><code>dh_ruby [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_ruby</b> is a Debhelper build system for Ruby software. It will automatically build and install files contained in Ruby packages, trying to work as close to Rubygems as possible but respecting Debian standards for Ruby packages.</p>
<p>dh_ruby can automatically run your tests against all supported Ruby versions, see the &quot;FILES&quot; section below.</p>
<p>See dh_ruby --help for details.</p> <h2>SOURCE PACKAGE LAYOUT</h2>
<p><b>dh_ruby</b> supports two different source package styles: single-binary source packages, and multi-binary source packages.</p> <h3>Single-binary layout</h3>
<p>The default layout is the <b>single-binary</b> layout. This is the layout used by most Ruby packages upstream, i.e. Ruby code in <i>lib</i>/, executable programs in <i>bin</i>/, etc. Packages imported from Rubygems using <b>gem2deb(1)</b> will have this layout.</p>
<p>When using this layout, <b>dh_ruby</b> will install files (Ruby code, executables, gemspecs) to the <i>first binary package</i> listed in <i>debian/control</i>.</p> <h3>Multi-binary layout</h3>
<p><b>gem2deb</b> version <i>0.4.0</i> introduced support for the <b>multi-binary</b> layout. This layout should be used when you have a set of different Ruby packages maintained upstream in a single VCS, and you decide that you also want to maintain a single source package in Debian having the different components as separate binary packages.</p>
<p>In this layout, the source package contains the separate components in subdirectories where each of them will use the standard Ruby layout (<i>lib</i>/, <i>bin</i>/, etc).</p>
<p>This layout does not support creating separate binary packages from the same root directory. For those cases, see the documentation on <i>DH_RUBY_USE_DH_AUTO_INSTALL_DESTDIR</i> below.</p>
<p>To indicate that you want to use a multi-binary layout, we have to 1) list your multiple binary packages in <i>debian/control</i> as usual, and add an extra-field called <i>X-DhRuby-Root</i> to each binary package stanza, indicating which directory has to be used as the root for that binary package.</p>
<p>An example:</p>

<pre>    Source: mymultibinarypackage
    [...]
    
    Package: ruby-foo
    X-DhRuby-Root: path/to/foo
    [...]
    
    Package: ruby-bar
    X-DhRuby-Root: path/to/bar
</pre>
<p>The corresponding source package should be layed out like this:</p>

<pre>    foo/
      foo.gemspec
      lib/
        foo.rb
      bin/foo
    bar/
      bar.gemspec
      lib/
        bar.rb
      bin/
        bar
</pre>
<p>Important notes about multi-binary packages and the usage of <i>X-DhRuby-Root</i>:</p>
<ul> <li>If your package uses the multi-binary layout, it must include `<i>gem2deb</i> (&gt;= 0.4.0~)` in <i>Build-Depends</i>. <p><b>Version 0.4.0 had a bug in the support for native extensions</b> in multi-binary packages, so if your package uses the multi-binary feature and at least one of the sub-components has native extensions, you must use `<i>gem2deb</i> (&gt;= 0.4.1~)` in <i>Build-Depends</i> instead.</p> </li> <li>The path indicated in <i>X-DhRuby-Root</i>, as you have probably guessed by now, must be relative to the root of the source package.</li> <li>If any binary package declares a <i>X-DhRuby-Root</i> field, all other binary packages that don't have one will be ignored by <b>dh_ruby</b>.</li>
</ul> <h2>OPTIONS</h2>
<dl> 
<dt><b>--clean</b>, <b>--configure</b>, <b>--build</b>, <b>--test</b>, <b>--install</b></dt> 
<dd>Commands called by debhelper at various steps of the build process.</dd> 
<dt><b>--print-supported</b></dt> 
<dd>Prints the supported Ruby versions.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Displays <b>dh_ruby</b> usage information.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Displays <b>dh_ruby</b> version information.</dd> 
<dt><b>--gem-install</b></dt> 
<dd>This option indicates that the build should use the <b>gem</b> command to install the files, instead of the homegrown installer. Native packages will be installed to <i>/usr/lib/$ARCH/rubygems-integration/$RUBY_VERSION</i>, while pure Ruby packages will be installed to <i>/usr/share/rubygems-integration/all</i>. <p>There is an internal include list of directories from the source package that need to be installed, but we can't possibly know all possibilities: if a package needs to install a directory that is not automatically installed, use <i>DH_RUBY_GEM_INSTALL_INCLUDE</i>. If you want to exclude a directory from being installed, use <i>DH_RUBY_GEM_INSTALL_EXCLUDE</i>. Note that for using those variables, you need to build depend on gem2deb (&gt;= 1.6~).</p> </dd>
</dl> <h2>COMPATIBILITY LEVELS</h2>
<p>dh_ruby reuses the <b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7) compatibility levels for introducing behavior changes that might be backwards-incompatible.</p>
<dl> 
<dt>v14</dt> 
<dd>This level is still open for development; use with caution. <p>Changes from v13 are:</p> <p>Packages are built and tested when executing the <b>build</b> target of <i>debian/rules</i>. The build is done as part of <b>dh_auto_build</b>, and the tests are run as part of <b>dh_auto_test</b>. The installation into debian/ is performed during the <b>install</b> target, i.e. during <b>dh_auto_install</b>. This means that you can intercept the build between these steps using targets such <b>execute_after_dh_auto_build</b>, <b>override_dh_auto_build</b>, <b>override_dh_auto_test</b>, <b>execute_before_dh_auto_install</b> etc.</p> </dd> 
<dt>v13</dt> 
<dd>This is the recommended mode of operation. <p>This was the current compatibility level at the point where this mechanism was introduced. So even packages with compatibility levels lower than 13 use this mode.</p> <p>In this this compatibility level, dh_ruby exhibits its classic behavior. In particular, packages are built, installed and tested during the <b>dh_auto_install</b> phase of the build process, i.e. when dpkg-buildpackage is invoking the <b>install</b> target of <i>debian/rules</i>.</p> </dd>
</dl> <h2>SUBSTITUTION VARIABLES</h2>
<dl> 
<dt><i>${ruby:Depends}</i></dt> 
<dd>${ruby:Depends} will expand to the runtime dependencies of the package. This is determined by taking the runtime dependencies from the Rubygems metadata, and then mapping them to Debian package names. <p>The relevant packages must be installed during the package build for the mapping to be successful (normally they should be hardcoded in the Build-Depends: field).</p> </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><i>DH_RUBY</i></dt> 
<dd>Use this variable to pass command line parameters to dh_ruby. For example in debian/rules:  <pre>    export DH_RUBY = --gem-install
    </pre> </dd> 
<dt><i>DH_RUBY_IGNORE_TESTS</i></dt> 
<dd>This is a space-separated list of tests that dh_ruby will ignore during package build. The available test names are the names of all supported Ruby versions (you can list them with `dh_ruby --print-supported`). <p>If set to &quot;all&quot;, all tests will be ignored during the package build.</p> </dd> 
<dt><i>DH_RUBY_USE_DH_AUTO_INSTALL_DESTDIR</i></dt> 
<dd>If this variable is defined (to anything), dh_ruby will respect the directory informed by <b><a href="/docs/linux/man/1-dh_auto_install/">dh_auto_install</a></b>(1), usually <i>debian/tmp</i>. By default, gem2deb will install files to debian/<i>package</i>, where <i>package</i> is the first binary package listed in debian/control. <p>This is useful for multi-binary source packages that don't conform to the supported layout (i.e. separate subdirectories each with <i>lib</i>/, <i>bin</i>/ etc). Using this, all files will be installed to <i>debian/tmp</i>, and you can them distribute them into separate binary packages by using <i>debian/$package.install</i> files or explicit shell calls in <i>debian/rules</i>.</p> <p>Mixing <i>DH_RUBY_USE_DH_AUTO_INSTALL_DESTDIR</i> and multi-binary layout (using `X-DhRuby-Root:`) is NOT SUPPORTED.</p> </dd> 
<dt><i>DH_RUBY_GEMSPEC</i></dt> 
<dd>Determines which file contain the gem specification with package metadata. By default, dh_ruby will read metadata from a .gemspec file in the root of source package directory. You can use this variable to override that if you want to provide custom metadata for the Debian package. <p>In the case there are more than one .gemspec in the source package root, you will <i>need</i> to use DH_RUBY_GEMSPEC to instruct dh_ruby about which one to use.</p> </dd> 
<dt><i>DH_RUBY_GEM_INSTALL_INCLUDE</i>.</dt> 
<dd>When using --gem-install, this variable adds <b>files</b> to the list of files that need to be installed. Entries must be separated by spaces, and can be either exact filenames, of glob expressions (e.g. <i>*.txt</i>, <i>foo/*</i>). <p>Directories cannot be added directly, only files. If you want to include an entire directory, say <i>foo</i>, use a glob expression like <i>foo/*</i>.</p> <p>Note that by default all top-level files are automatically excluded, except <i>VERSION*</i> which is used by some packages. If you need a top-level file to be installed, you need to explicit list it as included.</p> </dd> 
<dt><i>DH_RUBY_GEM_INSTALL_EXCLUDE</i>.</dt> 
<dd>When using --gem-install, this variable adds files to the list of files that SHOULD NOT be installed. Entries must be separated by spaces, and must be either specific filenames, or glob expressions (e.g. <i>*.txt</i>). <p>Directories cannot be excluded directly. To exclude an entire directory, use a glob expression such as <i>foo/*</i>.</p> </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>debian/<i>ruby-test-files.yaml</i>, debian/<i>ruby-tests.rake</i>, debian/<i>ruby-tests.rb</i></dt> 
<dd>Theses files can be used to explicitly tell dh_ruby how to run the tests in your package. When running the tests, dh_ruby will automatically set RUBYLIB to include the appropriate directories where the package files were installed in your package to make sure the tests use them instead of the files in the source directory. <p><b>Your package can only contain at most one of these files.</b></p> <p>debian/<i>ruby-test-files.yaml</i> must contain a YAML document with a list of test files to be run. If the package metadata contains an explicit list of test files, <b>gem2deb</b>(1) will automatically generate this file for you. Example from ruby-mime-types:</p>  <pre>  --- 
  - test/test_mime_type.rb
  - test/test_mime_types.rb
    </pre> <p>debian/<i>ruby-tests.rake</i> can be used to run the tests with <b><a href="/docs/linux/man/1-rake/">rake</a></b>(1). You can use anything you would use in a regular Rakefile, but you must define a default task. gem2deb includes a utility test task that makes it easier for you by creating a default task automatically. Example:</p>  <pre>  require 'gem2deb/rake/testtask'
  Gem2Deb::Rake::TestTask.new do |t|
    t.test_files = FileList['test/*_test.rb']
  end
    </pre> <p>You can also use the equivalent RSpec task:</p>  <pre>  require 'gem2deb/rake/spectask'
  Gem2Deb::Rake::RSpecTask.new do |spec|
    spec.pattern = './spec/**/*_spec.rb'
  end
    </pre> <p>If debian/<i>ruby-tests.rb</i> exists, it will be run with each supported Ruby version, and must finish with a exit status of <i>0</i>, otherwise dh_ruby assumes the tests failed. A simple example:</p>  <pre>  require 'test/unit'
  require 'mypackage' # if 'mypackage.rb' or 'mypackage.so' was not installed properly, this will fail
  class MyPackageTest &lt; Test::Unit::TestCase
    def test_features
      assert_equal 4, MyPackage.sum(2,2)
    end
  end
    </pre> </dd> 
<dt>debian/tests/assets (directory)</dt> 
<dd>For Rails assets packages (ruby-rails-assets-*), the presence of this directory will cause the Rails assets smoke test to be run. During the test run, this directory will be copied into under app/ in a freshly created rails application, and `bundle exec rake assets:precompile` will be called. <p><b>debian/tests/assets</b> should contain example usage of the given package, e.g.:</p> </dd>
</dl> <dl> 
<dt><b>debian/tests/assets/javascripts/application.js</b></dt> 
 
<dt><b>debian/tests/assets/stylesheets/application.scss</b></dt> 

</dl> <p>In the above example, those files will be copied at the following location in the test Rails app:</p>
<dl> 
<dt><b>app/assets/javascripts/application.js</b></dt> 
 
<dt><b>app/assets/stylesheets/application.scss</b></dt> 

</dl> <p><b>Note</b>: any dependencies needed to run this smoke test must be specified explicitly as package build dependencies.</p> <dl> 
<dt>debian/<i>dh_ruby.mk</i></dt> 
<dd>If this file is present, dh_ruby will call <b>make</b> passing it as the makefile during the build, in the <i>clean</i>, <i>build</i>, and <i>install</i> steps, like this:</dd>
</dl> <dl> 
<dt>clean: <b>make -f debian/dh_ruby.mk clean</b></dt> 
 
<dt>build: <b>make -f debian/dh_ruby.mk</b></dt> 
 
<dt>install: <b>make -f debian/dh_ruby.mk install</b></dt> 

</dl> <p>If you want the upstream Makefile to be used, just make <i>debian/dh_ruby.mk</i> a symlink to <i>../Makefile</i>.</p> <dl> 
<dt>debian/<i>dh_ruby.rake</i></dt> 
<dd>If this file is present, dh_ruby will call <b>rake</b> passing it as the rakefile during the build, in the <i>clean</i>, <i>build</i>, and <i>install</i> steps, like this:</dd>
</dl> <dl> 
<dt>clean: <b>rake -f debian/dh_ruby.rake clean</b></dt> 
 
<dt>build: <b>rake -f debian/dh_ruby.rake</b></dt> 
 
<dt>install: <b>rake -f debian/dh_ruby.rake install</b></dt> 

</dl> <p>If you want the upstream Rakefile to be used, just make <i>debian/dh_ruby.rake</i> a symlink to <i>../Rakefile</i>.</p> <dl> 
<dt>debian/<i>gemspec</i></dt> 
<dd>If this file exists, it will be used as the package gemspec, regardless of <i>metadata.yml</i> and any <i>*.gemspec</i> that exists in the upstream source. Using this is only advised on single-binary source packages, and the behavior of this feature is undefined for multi-binary source packages (see <b>SOURCE PACKAGE</b> <b>LAYOUT</b> above). <p>If debian/<i>gemspec</i> is a symlink, it will first be expanded, and then the symlink target will be used as a gemspec.</p> <p>Hint: for packages with multiple gemspec, you can have debian/<i>gemspec</i> as a symlink pointing to the one you want to use.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gem2deb</b>(1)</p> <h2>COPYRIGHT AND AUTHORS</h2>
<p>Copyright (c) 2011, Lucas Nussbaum &lt;lucas@debian.org&gt;</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
