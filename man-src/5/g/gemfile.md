---
title: "gemfile(5)"
name: "gemfile"
section: "5"
letter: "g"
url: "/docs/linux/man/5-gemfile/"
description: "Gemfile – A format for describing gem dependencies for Ruby programs"
---

<p><b>Gemfile</b> - A format for describing gem dependencies for Ruby programs</p> <h2>SYNOPSIS</h2>
<p>A Gemfile describes the gem dependencies required to execute associated Ruby code.</p><p>Place the Gemfile in the root of the directory containing the associated code. For instance, in a Rails application, place the Gemfile in the same directory as the Rakefile.</p><h2>SYNTAX</h2>
<p>A <b>Gemfile</b> is evaluated as Ruby code, in a context which makes available a number of methods used to describe the gem requirements.</p> <h2>GLOBAL SOURCE</h2>
<p>At the top of the <b>Gemfile</b>, add a single line for the <b>RubyGems</b> source that contains the gems listed in the <b>Gemfile</b>.</p>
<dl> 
 
<dd> <pre>source &quot;https://rubygems.org&quot;</pre> </dd> 
 

</dl>
<p>You can add only one global source. In Bundler 1.13, adding multiple global sources was deprecated. The <b>source</b> <b>MUST</b> be a valid RubyGems repository.</p>
<p>To use more than one source of RubyGems, you should use <i></i><b>source</b> block.</p>
<p>A source is checked for gems following the heuristics described in <i>SOURCE PRIORITY</i>.</p>
<p><b>Note about a behavior of the feature deprecated in Bundler 1.13</b>: If a gem is found in more than one global source, Bundler will print a warning after installing the gem indicating which source was used, and listing the other sources where the gem is available. A specific source can be selected for gems that need to use a non-standard repository, suppressing this warning, by using the <i></i><b>:source</b> option or <b>source</b> block.</p> <h3>CREDENTIALS</h3>
<p>Some gem sources require a username and password. Use bundle config(1) <i>bundle-config.1.html</i> to set the username and password for any of the sources that need it. The command must be run once on each computer that will install the Gemfile, but this keeps the credentials from being stored in plain text in version control.</p>
<dl> 
 
<dd> <pre>bundle config gems.example.com user:password</pre> </dd> 
 

</dl>
<p>For some sources, like a company Gemfury account, it may be easier to include the credentials in the Gemfile as part of the source URL.</p>
<dl> 
 
<dd> <pre>source &quot;https://user:password@gems.example.com&quot;</pre> </dd> 
 

</dl>
<p>Credentials in the source URL will take precedence over credentials set using <b>config</b>.</p> <h2>RUBY</h2>
<p>If your application requires a specific Ruby version or engine, specify your requirements using the <b>ruby</b> method, with the following arguments. All parameters are <b>OPTIONAL</b> unless otherwise specified.</p> <h3>VERSION (required)</h3>
<p>The version of Ruby that your application requires. If your application requires an alternate Ruby engine, such as JRuby, TruffleRuby, etc., this should be the Ruby version that the engine is compatible with.</p>
<dl> 
 
<dd> <pre>ruby &quot;3.1.2&quot;</pre> </dd> 
 

</dl>
<p>If you wish to derive your Ruby version from a version file (ie .ruby-version), you can use the <b>file</b> option instead.</p>
<dl> 
 
<dd> <pre>ruby file: &quot;.ruby-version&quot;</pre> </dd> 
 

</dl>
<p>The version file should conform to any of the following formats:</p>
<ul> <li><b>3.1.2</b> (.ruby-version)</li> <li><b>ruby 3.1.2</b> (.tool-versions, read: https://asdf-vm.com/manage/configuration.html#tool-versions)</li>
</ul>
<dl> 
 

</dl> <h3>ENGINE</h3>
<p>Each application <i>may</i> specify a Ruby engine. If an engine is specified, an engine version <i>must</i> also be specified.</p>
<p>What exactly is an Engine?</p>
<ul> <li>A Ruby engine is an implementation of the Ruby language.</li> <li>For background: the reference or original implementation of the Ruby programming language is called Matz's Ruby Interpreter <i>https://en.wikipedia.org/wiki/Ruby_MRI</i>, or MRI for short. This is named after Ruby creator Yukihiro Matsumoto, also known as Matz. MRI is also known as CRuby, because it is written in C. MRI is the most widely used Ruby engine.</li> <li>Other implementations <i>https://www.ruby-lang.org/en/about/</i> of Ruby exist. Some of the more well-known implementations include JRuby <i>https://www.jruby.org/</i> and TruffleRuby <i>https://www.graalvm.org/ruby/</i>. Rubinius is an alternative implementation of Ruby written in Ruby. JRuby is an implementation of Ruby on the JVM, short for Java Virtual Machine. TruffleRuby is a Ruby implementation on the GraalVM, a language toolkit built on the JVM.</li>
</ul>
<dl> 
 

</dl> <h3>ENGINE VERSION</h3>
<p>Each application <i>may</i> specify a Ruby engine version. If an engine version is specified, an engine <i>must</i> also be specified. If the engine is &quot;ruby&quot; the engine version specified <i>must</i> match the Ruby version.</p>
<dl> 
 
<dd> <pre>ruby &quot;2.6.8&quot;, engine: &quot;jruby&quot;, engine_version: &quot;9.3.8.0&quot;</pre> </dd> 
 

</dl> <h3>PATCHLEVEL</h3>
<p>Each application <i>may</i> specify a Ruby patchlevel. Specifying the patchlevel has been meaningless since Ruby 2.1.0 was released as the patchlevel is now uniquely determined by a combination of major, minor, and teeny version numbers.</p>
<p>This option was implemented in Bundler 1.4.0 for Ruby 2.0 or earlier.</p>
<dl> 
 
<dd> <pre>ruby &quot;3.1.2&quot;, patchlevel: &quot;20&quot;</pre> </dd> 
 

</dl> <h2>GEMS</h2>
<p>Specify gem requirements using the <b>gem</b> method, with the following arguments. All parameters are <b>OPTIONAL</b> unless otherwise specified.</p> <h3>NAME (required)</h3>
<p>For each gem requirement, list a single <i>gem</i> line.</p>
<dl> 
 
<dd> <pre>gem &quot;nokogiri&quot;</pre> </dd> 
 

</dl> <h3>VERSION</h3>
<p>Each <i>gem</i> <b>MAY</b> have one or more version specifiers.</p>
<dl> 
 
<dd> <pre>gem &quot;nokogiri&quot;, &quot;&gt;= 1.4.2&quot;
gem &quot;RedCloth&quot;, &quot;&gt;= 4.1.0&quot;, &quot;&lt; 4.2.0&quot;</pre> </dd> 
 

</dl>
<p>Most version specifiers, like <b>&gt;= 1.0</b>, are self-explanatory. The pessimistic specifier <b>~&gt;</b> constrains both a lower and an upper bound: <b>~&gt; 2.0.3</b> is identical to <b>&gt;= 2.0.3</b> and <b>&lt; 2.1</b>, and <b>~&gt; 2.1</b> is identical to <b>&gt;= 2.1</b> and <b>&lt; 3.0</b>. A pessimistic specifier with a prerelease component, like <b>~&gt; 2.2.beta</b>, will match prerelease versions like <b>2.2.beta.12</b>. <b>~&gt; 0</b> is identical to <b>&gt;= 0.0</b> and <b>&lt; 1.0</b>.</p> <h3>REQUIRE AS</h3>
<p>Each <i>gem</i> <b>MAY</b> specify files that should be used when autorequiring via <b>Bundler.require</b>. You may pass an array with multiple files or <b>true</b> if the file you want <b>required</b> has the same name as <i>gem</i> or <b>false</b> to prevent any file from being autorequired.</p>
<dl> 
 
<dd> <pre>gem &quot;redis&quot;, require: [&quot;redis/connection/hiredis&quot;, &quot;redis&quot;]
gem &quot;webmock&quot;, require: false
gem &quot;byebug&quot;, require: true</pre> </dd> 
 

</dl>
<p>The argument defaults to the name of the gem. For example, these are identical:</p>
<dl> 
 
<dd> <pre>gem &quot;nokogiri&quot;
gem &quot;nokogiri&quot;, require: &quot;nokogiri&quot;
gem &quot;nokogiri&quot;, require: true</pre> </dd> 
 

</dl> <h3>GROUPS</h3>
<p>Each <i>gem</i> <b>MAY</b> specify membership in one or more groups. Any <i>gem</i> that does not specify membership in any group is placed in the <b>default</b> group.</p>
<dl> 
 
<dd> <pre>gem &quot;rspec&quot;, group: :test
gem &quot;wirble&quot;, groups: [:development, :test]</pre> </dd> 
 

</dl>
<p>The Bundler runtime allows its two main methods, <b>Bundler.setup</b> and <b>Bundler.require</b>, to limit their impact to particular groups.</p>
<dl> 
 
<dd> <pre># setup adds gems to Ruby's load path
Bundler.setup                    # defaults to all groups
require &quot;bundler/setup&quot;          # same as Bundler.setup
Bundler.setup(:default)          # only set up the _default_ group
Bundler.setup(:test)             # only set up the _test_ group (but `not` _default_)
Bundler.setup(:default, :test)   # set up the _default_ and _test_ groups, but no others
# require requires all of the gems in the specified groups
Bundler.require                  # defaults to the _default_ group
Bundler.require(:default)        # identical
Bundler.require(:default, :test) # requires the _default_ and _test_ groups
Bundler.require(:test)           # requires the _test_ group</pre> </dd> 
 

</dl>
<p>The Bundler CLI allows you to specify a list of groups whose gems <b>bundle install</b> should not install with the <b>without</b> configuration.</p>
<p>To specify multiple groups to ignore, specify a list of groups separated by spaces.</p>
<dl> 
 
<dd> <pre>bundle config set --local without test
bundle config set --local without development test</pre> </dd> 
 

</dl>
<p>Also, calling <b>Bundler.setup</b> with no parameters, or calling <b>require &quot;bundler/setup&quot;</b> will setup all groups except for the ones you excluded via <b>--without</b> (since they are not available).</p>
<p>Note that on <b>bundle install</b>, bundler downloads and evaluates all gems, in order to create a single canonical list of all of the required gems and their dependencies. This means that you cannot list different versions of the same gems in different groups. For more details, see Dependency management <i>https://guides.rubygems.org/dependency_management/</i>.</p> <h3>PLATFORMS</h3>
<p>If a gem should only be used in a particular platform or set of platforms, you can specify them. Platforms are essentially identical to groups, except that you do not need to use the <b>--without</b> install-time flag to exclude groups of gems for other platforms.</p>
<p>There are a number of <b>Gemfile</b> platforms:</p>
<dl> 
<dt><b>ruby</b></dt> 
<dd>C Ruby (MRI), Rubinius, or TruffleRuby, but not Windows</dd> 
<dt><b>mri</b></dt> 
<dd>C Ruby (MRI) only, but not Windows</dd> 
<dt><b>windows</b></dt> 
<dd>Windows C Ruby (MRI), including RubyInstaller 32-bit and 64-bit versions</dd> 
<dt><b>mswin</b></dt> 
<dd>Windows C Ruby (MRI), including RubyInstaller 32-bit versions</dd> 
<dt><b>mswin64</b></dt> 
<dd>Windows C Ruby (MRI), including RubyInstaller 64-bit versions</dd> 
<dt><b>rbx</b></dt> 
<dd>Rubinius</dd> 
<dt><b>jruby</b></dt> 
<dd>JRuby</dd> 
<dt><b>truffleruby</b></dt> 
<dd>TruffleRuby</dd>
</dl>
<p>On platforms <b>ruby</b>, <b>mri</b>, <b>mswin</b>, <b>mswin64</b>, and <b>windows</b>, you may additionally specify a version by appending the major and minor version numbers without a delimiter. For example, to specify that a gem should only be used on platform <b>ruby</b> version 3.1, use:</p>
<dl> 
 
<dd> <pre>ruby_31</pre> </dd> 
 

</dl>
<p>As with groups (above), you may specify one or more platforms:</p>
<dl> 
 
<dd> <pre>gem &quot;weakling&quot;,   platforms: :jruby
gem &quot;ruby-debug&quot;, platforms: :mri_31
gem &quot;nokogiri&quot;,   platforms: [:windows_31, :jruby]</pre> </dd> 
 

</dl>
<p>All operations involving groups (<b>bundle install</b> <i>bundle-install.1.html</i>, <b>Bundler.setup</b>, <b>Bundler.require</b>) behave exactly the same as if any groups not matching the current platform were explicitly excluded.</p>
<p>The following platform values are deprecated and should be replaced with <b>windows</b>:</p>
<dl> 
<dt>•</dt> 
<dd><b>mswin</b>, <b>mswin64</b>, <b>mingw32</b>, <b>x64_mingw</b></dd>
</dl>
<p>Note that, while unfortunately using the same terminology, the values of this option are different from the values that <b>bundle lock --add-platform</b> can take. The values of this option are more closer to &quot;Ruby Implementation&quot; while the values that <b>bundle lock --add-platform</b> understands are more related to OS and architecture of the different systems where your lockfile will be used.</p> <h3>FORCE_RUBY_PLATFORM</h3>
<p>If you always want the pure ruby variant of a gem to be chosen over platform specific variants, you can use the <b>force_ruby_platform</b> option:</p>
<dl> 
 
<dd> <pre>gem &quot;ffi&quot;, force_ruby_platform: true</pre> </dd> 
 

</dl>
<p>This can be handy (assuming the pure ruby variant works fine) when:</p>
<ul> <li>You're having issues with the platform specific variant.</li> <li>The platform specific variant does not yet support a newer ruby (and thus has a <b>required_ruby_version</b> upper bound), but you still want your Gemfile{.lock} files to resolve under that ruby.</li>
</ul>
<dl> 
 

</dl> <h3>SOURCE</h3>
<p>You can select an alternate RubyGems repository for a gem using the ':source' option.</p>
<dl> 
 
<dd> <pre>gem &quot;some_internal_gem&quot;, source: &quot;https://gems.example.com&quot;</pre> </dd> 
 

</dl>
<p>This forces the gem to be loaded from this source and ignores the global source declared at the top level of the file. If the gem does not exist in this source, it will not be installed.</p>
<p>Bundler will search for child dependencies of this gem by first looking in the source selected for the parent, but if they are not found there, it will fall back on the global source.</p>
<p><b>Note about a behavior of the feature deprecated in Bundler 1.13</b>: Selecting a specific source repository this way also suppresses the ambiguous gem warning described above in <i>GLOBAL SOURCE</i>.</p>
<p>Using the <b>:source</b> option for an individual gem will also make that source available as a possible global source for any other gems which do not specify explicit sources. Thus, when adding gems with explicit sources, it is recommended that you also ensure all other gems in the Gemfile are using explicit sources.</p> <h3>GIT</h3>
<p>If necessary, you can specify that a gem is located at a particular git repository using the <b>:git</b> parameter. The repository can be accessed via several protocols:</p>
<dl> 
<dt><b>HTTP(S)</b></dt> 
<dd>gem &quot;rails&quot;, git: &quot;https://github.com/rails/rails.git&quot;</dd> 
<dt><b>SSH</b></dt> 
<dd>gem &quot;rails&quot;, git: &quot;git@github.com:rails/rails.git&quot;</dd> 
<dt><b>git</b></dt> 
<dd>gem &quot;rails&quot;, git: &quot;git://github.com/rails/rails.git&quot;</dd>
</dl>
<p>If using SSH, the user that you use to run <b>bundle install</b> <b>MUST</b> have the appropriate keys available in their <b>$HOME/.ssh</b>.</p>
<p><b>NOTE</b>: <b>http://</b> and <b>git://</b> URLs should be avoided if at all possible. These protocols are unauthenticated, so a man-in-the-middle attacker can deliver malicious code and compromise your system. HTTPS and SSH are strongly preferred.</p>
<p>The <b>group</b>, <b>platforms</b>, and <b>require</b> options are available and behave exactly the same as they would for a normal gem.</p>
<p>A git repository <b>SHOULD</b> have at least one file, at the root of the directory containing the gem, with the extension <b>.gemspec</b>. This file <b>MUST</b> contain a valid gem specification, as expected by the <b>gem build</b> command.</p>
<p>If a git repository does not have a <b>.gemspec</b>, bundler will attempt to create one, but it will not contain any dependencies, executables, or C extension compilation instructions. As a result, it may fail to properly integrate into your application.</p>
<p>If a git repository does have a <b>.gemspec</b> for the gem you attached it to, a version specifier, if provided, means that the git repository is only valid if the <b>.gemspec</b> specifies a version matching the version specifier. If not, bundler will print a warning.</p>
<dl> 
 
<dd> <pre>gem &quot;rails&quot;, &quot;2.3.8&quot;, git: &quot;https://github.com/rails/rails.git&quot;
# bundle install will fail, because the .gemspec in the rails
# repository's master branch specifies version 3.0.0</pre> </dd> 
 

</dl>
<p>If a git repository does <b>not</b> have a <b>.gemspec</b> for the gem you attached it to, a version specifier <b>MUST</b> be provided. Bundler will use this version in the simple <b>.gemspec</b> it creates.</p>
<p>Git repositories support a number of additional options.</p>
<dl> 
<dt><b>branch</b>, <b>tag</b>, and <b>ref</b></dt> 
<dd>You <b>MUST</b> only specify at most one of these options. The default is <b>branch: &quot;master&quot;</b>. For example:</dd>
<dd>gem &quot;rails&quot;, git: &quot;https://github.com/rails/rails.git&quot;, branch: &quot;5-0-stable&quot;</dd> 
 
<dd>gem &quot;rails&quot;, git: &quot;https://github.com/rails/rails.git&quot;, tag: &quot;v5.0.0&quot;</dd> 
 
<dd>gem &quot;rails&quot;, git: &quot;https://github.com/rails/rails.git&quot;, ref: &quot;4aded&quot;</dd></dl>
<dl> 
<dt><b>submodules</b></dt> 
<dd>For reference, a git submodule <i>https://git-scm.com/book/en/v2/Git-Tools-Submodules</i> lets you have another git repository within a subfolder of your repository. Specify <b>submodules: true</b> to cause bundler to expand any submodules included in the git repository</dd>
</dl>
<p>If a git repository contains multiple <b>.gemspecs</b>, each <b>.gemspec</b> represents a gem located at the same place in the file system as the <b>.gemspec</b>.</p>
<dl> 
 
<dd> <pre>|~rails                   [git root]
| |-rails.gemspec         [rails gem located here]
|~actionpack
| |-actionpack.gemspec    [actionpack gem located here]
|~activesupport
| |-activesupport.gemspec [activesupport gem located here]
|...</pre> </dd> 
 

</dl>
<p>To install a gem located in a git repository, bundler changes to the directory containing the gemspec, runs <b>gem build name.gemspec</b> and then installs the resulting gem. The <b>gem build</b> command, which comes standard with Rubygems, evaluates the <b>.gemspec</b> in the context of the directory in which it is located.</p> <h3>GIT SOURCE</h3>
<p>A custom git source can be defined via the <b>git_source</b> method. Provide the source's name as an argument, and a block which receives a single argument and interpolates it into a string to return the full repo address:</p>
<dl> 
 
<dd> <pre>git_source(:stash){ |repo_name| &quot;https://stash.corp.acme.pl/#{repo_name}.git&quot; }
gem 'rails', stash: 'forks/rails'</pre> </dd> 
 

</dl>
<p>In addition, if you wish to choose a specific branch:</p>
<dl> 
 
<dd> <pre>gem &quot;rails&quot;, stash: &quot;forks/rails&quot;, branch: &quot;branch_name&quot;</pre> </dd> 
 

</dl> <h3>GITHUB</h3>
<p><b>NOTE</b>: This shorthand should be avoided until Bundler 2.0, since it currently expands to an insecure <b>git://</b> URL. This allows a man-in-the-middle attacker to compromise your system.</p>
<p>If the git repository you want to use is hosted on GitHub and is public, you can use the :github shorthand to specify the github username and repository name (without the trailing &quot;.git&quot;), separated by a slash. If both the username and repository name are the same, you can omit one.</p>
<dl> 
 
<dd> <pre>gem &quot;rails&quot;, github: &quot;rails/rails&quot;
gem &quot;rails&quot;, github: &quot;rails&quot;</pre> </dd> 
 

</dl>
<p>Are both equivalent to</p>
<dl> 
 
<dd> <pre>gem &quot;rails&quot;, git: &quot;https://github.com/rails/rails.git&quot;</pre> </dd> 
 

</dl>
<p>Since the <b>github</b> method is a specialization of <b>git_source</b>, it accepts a <b>:branch</b> named argument.</p>
<p>You can also directly pass a pull request URL:</p>
<dl> 
 
<dd> <pre>gem &quot;rails&quot;, github: &quot;https://github.com/rails/rails/pull/43753&quot;</pre> </dd> 
 

</dl>
<p>Which is equivalent to:</p>
<dl> 
 
<dd> <pre>gem &quot;rails&quot;, github: &quot;rails/rails&quot;, branch: &quot;refs/pull/43753/head&quot;</pre> </dd> 
 

</dl> <h3>GIST</h3>
<p>If the git repository you want to use is hosted as a GitHub Gist and is public, you can use the :gist shorthand to specify the gist identifier (without the trailing &quot;.git&quot;).</p>
<dl> 
 
<dd> <pre>gem &quot;the_hatch&quot;, gist: &quot;4815162342&quot;</pre> </dd> 
 

</dl>
<p>Is equivalent to:</p>
<dl> 
 
<dd> <pre>gem &quot;the_hatch&quot;, git: &quot;https://gist.github.com/4815162342.git&quot;</pre> </dd> 
 

</dl>
<p>Since the <b>gist</b> method is a specialization of <b>git_source</b>, it accepts a <b>:branch</b> named argument.</p> <h3>BITBUCKET</h3>
<p>If the git repository you want to use is hosted on Bitbucket and is public, you can use the :bitbucket shorthand to specify the bitbucket username and repository name (without the trailing &quot;.git&quot;), separated by a slash. If both the username and repository name are the same, you can omit one.</p>
<dl> 
 
<dd> <pre>gem &quot;rails&quot;, bitbucket: &quot;rails/rails&quot;
gem &quot;rails&quot;, bitbucket: &quot;rails&quot;</pre> </dd> 
 

</dl>
<p>Are both equivalent to</p>
<dl> 
 
<dd> <pre>gem &quot;rails&quot;, git: &quot;https://rails@bitbucket.org/rails/rails.git&quot;</pre> </dd> 
 

</dl>
<p>Since the <b>bitbucket</b> method is a specialization of <b>git_source</b>, it accepts a <b>:branch</b> named argument.</p> <h3>PATH</h3>
<p>You can specify that a gem is located in a particular location on the file system. Relative paths are resolved relative to the directory containing the <b>Gemfile</b>.</p>
<p>Similar to the semantics of the <b>:git</b> option, the <b>:path</b> option requires that the directory in question either contains a <b>.gemspec</b> for the gem, or that you specify an explicit version that bundler should use.</p>
<p>Unlike <b>:git</b>, bundler does not compile C extensions for gems specified as paths.</p>
<dl> 
 
<dd> <pre>gem &quot;rails&quot;, path: &quot;vendor/rails&quot;</pre> </dd> 
 

</dl>
<p>If you would like to use multiple local gems directly from the filesystem, you can set a global <b>path</b> option to the path containing the gem's files. This will automatically load gemspec files from subdirectories.</p>
<dl> 
 
<dd> <pre>path 'components' do
  gem 'admin_ui'
  gem 'public_ui'
end</pre> </dd> 
 

</dl> <h2>BLOCK FORM OF SOURCE, GIT, PATH, GROUP and PLATFORMS</h2>
<p>The <b>:source</b>, <b>:git</b>, <b>:path</b>, <b>:group</b>, and <b>:platforms</b> options may be applied to a group of gems by using block form.</p>
<dl> 
 
<dd> <pre>source &quot;https://gems.example.com&quot; do
  gem &quot;some_internal_gem&quot;
  gem &quot;another_internal_gem&quot;
end
git &quot;https://github.com/rails/rails.git&quot; do
  gem &quot;activesupport&quot;
  gem &quot;actionpack&quot;
end
platforms :ruby do
  gem &quot;ruby-debug&quot;
  gem &quot;sqlite3&quot;
end
group :development, optional: true do
  gem &quot;wirble&quot;
  gem &quot;faker&quot;
end</pre> </dd> 
 

</dl>
<p>In the case of the group block form the :optional option can be given to prevent a group from being installed unless listed in the <b>--with</b> option given to the <b>bundle install</b> command.</p>
<p>In the case of the <b>git</b> block form, the <b>:ref</b>, <b>:branch</b>, <b>:tag</b>, and <b>:submodules</b> options may be passed to the <b>git</b> method, and all gems in the block will inherit those options.</p>
<p>The presence of a <b>source</b> block in a Gemfile also makes that source available as a possible global source for any other gems which do not specify explicit sources. Thus, when defining source blocks, it is recommended that you also ensure all other gems in the Gemfile are using explicit sources, either via source blocks or <b>:source</b> directives on individual gems.</p> <h2>INSTALL_IF</h2>
<p>The <b>install_if</b> method allows gems to be installed based on a proc or lambda. This is especially useful for optional gems that can only be used if certain software is installed or some other conditions are met.</p>
<dl> 
 
<dd> <pre>install_if -&gt; { RUBY_PLATFORM =~ /darwin/ } do
  gem &quot;pasteboard&quot;
end</pre> </dd> 
 

</dl> <h2>GEMSPEC</h2>
<p>The <b>.gemspec</b> <i>https://guides.rubygems.org/specification-reference/</i> file is where you provide metadata about your gem to Rubygems. Some required Gemspec attributes include the name, description, and homepage of your gem. This is also where you specify the dependencies your gem needs to run.</p>
<p>If you wish to use Bundler to help install dependencies for a gem while it is being developed, use the <b>gemspec</b> method to pull in the dependencies listed in the <b>.gemspec</b> file.</p>
<p>The <b>gemspec</b> method adds any runtime dependencies as gem requirements in the default group. It also adds development dependencies as gem requirements in the <b>development</b> group. Finally, it adds a gem requirement on your project (<b>path: '.'</b>). In conjunction with <b>Bundler.setup</b>, this allows you to require project files in your test code as you would if the project were installed as a gem; you need not manipulate the load path manually or require project files via relative paths.</p>
<p>The <b>gemspec</b> method supports optional <b>:path</b>, <b>:glob</b>, <b>:name</b>, and <b>:development_group</b> options, which control where bundler looks for the <b>.gemspec</b>, the glob it uses to look for the gemspec (defaults to: <b>{,*,*/*}.gemspec</b>), what named <b>.gemspec</b> it uses (if more than one is present), and which group development dependencies are included in.</p>
<p>When a <b>gemspec</b> dependency encounters version conflicts during resolution, the local version under development will always be selected -- even if there are remote versions that better match other requirements for the <b>gemspec</b> gem.</p> <h2>EVAL_GEMFILE</h2>
<p>A Gemfile <b>MAY</b> be split across multiple files. The <b>eval_gemfile</b> method reads the contents of another file as if they appeared in the current Gemfile. A relative path is resolved against the directory of the file containing the call.</p>
<dl> 
 
<dd> <pre>eval_gemfile &quot;another.gemfile&quot;</pre> </dd> 
 

</dl>
<p>This can be useful to run tests against multiple combinations of dependencies, or to load per-developer gems from an untracked gemfile.</p> <h2>SOURCE PRIORITY</h2>
<p>When attempting to locate a gem to satisfy a gem requirement, bundler uses the following priority order:</p>
<dl> 
<dt>1.</dt> 
<dd>The source explicitly attached to the gem (using <b>:source</b>, <b>:path</b>, or <b>:git</b>)</dd> 
<dt>2.</dt> 
<dd>For implicit gems (dependencies of explicit gems), any source, git, or path repository declared on the parent. This results in bundler prioritizing the ActiveSupport gem from the Rails git repository over ones from <b>rubygems.org</b></dd> 
<dt>3.</dt> 
<dd>If neither of the above conditions are met, the global source will be used. If multiple global sources are specified, they will be prioritized from last to first, but this is deprecated since Bundler 1.13, so Bundler prints a warning and will abort with an error in the future.</dd> 
 

</dl> <h2>LOCKFILE</h2>
<p>By default, Bundler will create a lockfile by adding <b>.lock</b> to the end of the Gemfile name. To change this, use the <b>lockfile</b> method:</p>
<dl> 
 
<dd> <pre>lockfile &quot;/path/to/lockfile.lock&quot;</pre> </dd> 
 

</dl>
<p>This is useful when you want to use different lockfiles per ruby version or platform.</p>
<p>To avoid writing a lock file, use <b>false</b> as the argument:</p>
<dl> 
 
<dd> <pre>lockfile false</pre> </dd> 
 

</dl>
<p>This is useful for library development and other situations where the code is expected to work with a range of dependency versions.</p> <h3>LOCKFILE PRECEDENCE</h3>
<p>When determining path to the lockfile or whether to create a lockfile, the following precedence is used:</p>
<dl> 
<dt>1.</dt> 
<dd>The <b>bundle install</b> <b>--no-lock</b> option (which disables lockfile creation).</dd> 
<dt>2.</dt> 
<dd>The <b>bundle install</b> <b>--lockfile</b> option.</dd> 
<dt>3.</dt> 
<dd>The <b>BUNDLE_LOCKFILE</b> environment variable.</dd> 
<dt>4.</dt> 
<dd>The <b>lockfile</b> method in the Gemfile.</dd> 
<dt>5.</dt> 
<dd>The default behavior of adding <b>.lock</b> to the end of the Gemfile name.</dd> 
 

</dl>
