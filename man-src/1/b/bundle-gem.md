---
title: "bundle-gem(1)"
name: "bundle-gem"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bundle-gem/"
description: "bundle-gem – Generate a project skeleton for creating a rubygem"
---

<p><b>bundle-gem</b> - Generate a project skeleton for creating a rubygem</p> <h2>SYNOPSIS</h2>
<pre><code>bundle gem GEM_NAME OPTIONS</code></pre><h2>DESCRIPTION</h2>
<p>Generates a directory named <b>GEM_NAME</b> with a <b>Rakefile</b>, <b>GEM_NAME.gemspec</b>, and other supporting files and directories that can be used to develop a rubygem with that name.</p>
<p>Run <b>rake -T</b> in the resulting project for a list of Rake tasks that can be used to test and publish the gem to rubygems.org.</p>
<p>The generated project skeleton can be customized with OPTIONS, as explained below. Note that these options can also be specified via Bundler's global configuration file using the following names:</p>
<ul> <li><b>gem.coc</b></li> <li><b>gem.mit</b></li> <li><b>gem.test</b></li>
</ul>
<dl> 
 

</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--exe</b>, <b>--bin</b>, <b>-b</b></dt> 
<dd>Specify that Bundler should create a binary executable (as <b>exe/GEM_NAME</b>) in the generated rubygem project. This binary will also be added to the <b>GEM_NAME.gemspec</b> manifest. This behavior is disabled by default.</dd> 
<dt><b>--no-exe</b></dt> 
<dd>Do not create a binary (overrides <b>--exe</b> specified in the global config).</dd> 
<dt><b>--coc</b></dt> 
<dd>Add a <b>CODE_OF_CONDUCT.md</b> file to the root of the generated project. If this option is unspecified, an interactive prompt will be displayed and the answer will be saved in Bundler's global config for future <b>bundle gem</b> use.</dd> 
<dt><b>--no-coc</b></dt> 
<dd>Do not create a <b>CODE_OF_CONDUCT.md</b> (overrides <b>--coc</b> specified in the global config).</dd> 
<dt><b>--changelog</b></dt> 
<dd>Add a <b>CHANGELOG.md</b> file to the root of the generated project. If this option is unspecified, an interactive prompt will be displayed and the answer will be saved in Bundler's global config for future <b>bundle gem</b> use. Update the default with <b>bundle config set --global gem.changelog &lt;true|false&gt;</b>.</dd> 
<dt><b>--no-changelog</b></dt> 
<dd>Do not create a <b>CHANGELOG.md</b> (overrides <b>--changelog</b> specified in the global config).</dd> 
<dt><b>--ext=c</b>, <b>--ext=go</b>, <b>--ext=rust</b></dt> 
<dd>Add boilerplate for C, Go (currently go-gem-wrapper <i>https://github.com/ruby-go-gem/go-gem-wrapper</i> based) or Rust (currently magnus <i>https://docs.rs/magnus</i> based) extension code to the generated project. This behavior is disabled by default.</dd> 
<dt><b>--no-ext</b></dt> 
<dd>Do not add extension code (overrides <b>--ext</b> specified in the global config).</dd> 
<dt><b>--git</b></dt> 
<dd>Initialize a git repo inside your library.</dd> 
<dt><b>--github-username=GITHUB_USERNAME</b></dt> 
<dd>Fill in GitHub username on README so that you don't have to do it manually. Set a default with <b>bundle config set --global gem.github_username &lt;your_username&gt;</b>.</dd> 
<dt><b>--mit</b></dt> 
<dd>Add an MIT license to a <b>LICENSE.txt</b> file in the root of the generated project. Your name from the global git config is used for the copyright statement. If this option is unspecified, an interactive prompt will be displayed and the answer will be saved in Bundler's global config for future <b>bundle gem</b> use.</dd> 
<dt><b>--no-mit</b></dt> 
<dd>Do not create a <b>LICENSE.txt</b> (overrides <b>--mit</b> specified in the global config).</dd> 
<dt><b>-t</b>, <b>--test=minitest</b>, <b>--test=rspec</b>, <b>--test=test-unit</b></dt> 
<dd>Specify the test framework that Bundler should use when generating the project. Acceptable values are <b>minitest</b>, <b>rspec</b> and <b>test-unit</b>. The <b>GEM_NAME.gemspec</b> will be configured and a skeleton test/spec directory will be created based on this option. Given no option is specified:</dd>
<dd>When Bundler is configured to generate tests, this defaults to Bundler's global config setting <b>gem.test</b>.</dd> 
 
<dd>When Bundler is configured to not generate tests, an interactive prompt will be displayed and the answer will be used for the current rubygem project.</dd> 
 
<dd>When Bundler is unconfigured, an interactive prompt will be displayed and the answer will be saved in Bundler's global config for future <b>bundle gem</b> use.</dd></dl>
<dl> 
<dt><b>--no-test</b></dt> 
<dd>Do not use a test framework (overrides <b>--test</b> specified in the global config).</dd> 
<dt><b>--ci</b>, <b>--ci=circle</b>, <b>--ci=github</b>, <b>--ci=gitlab</b></dt> 
<dd>Specify the continuous integration service that Bundler should use when generating the project. Acceptable values are <b>github</b>, <b>gitlab</b> and <b>circle</b>. A configuration file will be generated in the project directory. Given no option is specified:</dd>
<dd>When Bundler is configured to generate CI files, this defaults to Bundler's global config setting <b>gem.ci</b>.</dd> 
 
<dd>When Bundler is configured to not generate CI files, an interactive prompt will be displayed and the answer will be used for the current rubygem project.</dd> 
 
<dd>When Bundler is unconfigured, an interactive prompt will be displayed and the answer will be saved in Bundler's global config for future <b>bundle gem</b> use.</dd></dl>
<dl> 
<dt><b>--no-ci</b></dt> 
<dd>Do not use a continuous integration service (overrides <b>--ci</b> specified in the global config).</dd> 
<dt><b>--linter</b>, <b>--linter=rubocop</b>, <b>--linter=standard</b></dt> 
<dd>Specify the linter and code formatter that Bundler should add to the project's development dependencies. Acceptable values are <b>rubocop</b> and <b>standard</b>. A configuration file will be generated in the project directory. Given no option is specified:</dd>
<dd>When Bundler is configured to add a linter, this defaults to Bundler's global config setting <b>gem.linter</b>.</dd> 
 
<dd>When Bundler is configured not to add a linter, an interactive prompt will be displayed and the answer will be used for the current rubygem project.</dd> 
 
<dd>When Bundler is unconfigured, an interactive prompt will be displayed and the answer will be saved in Bundler's global config for future <b>bundle gem</b> use.</dd></dl>
<dl> 
<dt><b>--no-linter</b></dt> 
<dd>Do not add a linter (overrides <b>--linter</b> specified in the global config).</dd> 
<dt><b>--edit=EDIT</b>, <b>-e=EDIT</b></dt> 
<dd>Open the resulting GEM_NAME.gemspec in EDIT, or the default editor if not specified. The default is <b>$BUNDLER_EDITOR</b>, <b>$VISUAL</b>, or <b>$EDITOR</b>.</dd> 
<dt><b>--bundle</b></dt> 
<dd>Run <b>bundle install</b> after creating the gem.</dd> 
<dt><b>--no-bundle</b></dt> 
<dd>Do not run <b>bundle install</b> after creating the gem.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>bundle config(1) <i>bundle-config.1.html</i></dd>
</dl>
