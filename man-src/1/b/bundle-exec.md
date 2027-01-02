---
title: "bundle-exec(1)"
name: "bundle-exec"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bundle-exec/"
description: "bundle-exec – Execute a command in the context of the bundle"
---

<p><b>bundle-exec</b> - Execute a command in the context of the bundle</p> <h2>SYNOPSIS</h2>
<pre><code>bundle exec [--gemfile=GEMFILE] command</code></pre><h2>DESCRIPTION</h2>
<p>This command executes the command, making all gems specified in the [<b>Gemfile(5)</b>][Gemfile(5)] available to <b>require</b> in Ruby programs.</p>
<p>Essentially, if you would normally have run something like <b>rspec spec/my_spec.rb</b>, and you want to use the gems specified in the [<b>Gemfile(5)</b>][Gemfile(5)] and installed via bundle <a href="/docs/linux/man/1-install/">install</a>(1) <i>bundle-install.1.html</i>, you should run <b>bundle exec rspec spec/my_spec.rb</b>.</p>
<p>Note that <b>bundle exec</b> does not require that an executable is available on your shell's <b>$PATH</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--gemfile=GEMFILE</b></dt> 
<dd>Use the specified gemfile instead of [<b>Gemfile(5)</b>][Gemfile(5)].</dd>
</dl> <h2>BUNDLE INSTALL --BINSTUBS</h2>
<p>If you use the <b>--binstubs</b> flag in bundle <a href="/docs/linux/man/1-install/">install</a>(1) <i>bundle-install.1.html</i>, Bundler will automatically create a directory (which defaults to <b>app_root/bin</b>) containing all of the executables available from gems in the bundle.</p>
<p>After using <b>--binstubs</b>, <b>bin/rspec spec/my_spec.rb</b> is identical to <b>bundle exec rspec spec/my_spec.rb</b>.</p> <h2>ENVIRONMENT MODIFICATIONS</h2>
<p><b>bundle exec</b> makes a number of changes to the shell environment, then executes the command you specify in full.</p>
<ul> <li>make sure that it's still possible to shell out to <b>bundle</b> from inside a command invoked by <b>bundle exec</b> (using <b>$BUNDLE_BIN_PATH</b>)</li> <li>put the directory containing executables (like <b>rails</b>, <b>rspec</b>, <b>rackup</b>) for your bundle on <b>$PATH</b></li> <li>make sure that if bundler is invoked in the subshell, it uses the same <b>Gemfile</b> (by setting <b>BUNDLE_GEMFILE</b>)</li> <li>add <b>-rbundler/setup</b> to <b>$RUBYOPT</b>, which makes sure that Ruby programs invoked in the subshell can see the gems in the bundle</li>
</ul>
<dl> 
 

</dl>
<p>It also modifies Rubygems:</p>
<ul> <li>disallow loading additional gems not in the bundle</li> <li>modify the <b>gem</b> method to be a no-op if a gem matching the requirements is in the bundle, and to raise a <b>Gem::LoadError</b> if it's not</li> <li>Define <b>Gem.refresh</b> to be a no-op, since the source index is always frozen when using bundler, and to prevent gems from the system leaking into the environment</li> <li>Override <b>Gem.bin_path</b> to use the gems in the bundle, making system executables work</li> <li>Add all gems in the bundle into Gem.loaded_specs</li>
</ul>
<dl> 
 

</dl>
<p>Finally, <b>bundle exec</b> also implicitly modifies <b>Gemfile.lock</b> if the lockfile and the Gemfile do not match. Bundler needs the Gemfile to determine things such as a gem's groups, <b>autorequire</b>, and platforms, etc., and that information isn't stored in the lockfile. The Gemfile and lockfile must be synced in order to <b>bundle exec</b> successfully, so <b>bundle exec</b> updates the lockfile beforehand.</p> <h3>Loading</h3>
<p>By default, when attempting to <b>bundle exec</b> to a file with a ruby shebang, Bundler will <b>Kernel.load</b> that file instead of using <b>Kernel.exec</b>. For the vast majority of cases, this is a performance improvement. In a rare few cases, this could cause some subtle side-effects (such as dependence on the exact contents of <b>$0</b> or <b>__FILE__</b>) and the optimization can be disabled by enabling the <b>disable_exec_load</b> setting.</p> <h3>Shelling out</h3>
<p>Any Ruby code that opens a subshell (like <b>system</b>, backticks, or <b>%x{}</b>) will automatically use the current Bundler environment. If you need to shell out to a Ruby command that is not part of your current bundle, use the <b>with_unbundled_env</b> method with a block. Any subshells created inside the block will be given the environment present before Bundler was activated. For example, Homebrew commands run Ruby, but don't work inside a bundle:</p>
<dl> 
 
<dd> <pre>Bundler.with_unbundled_env do
  `brew install wget`
end</pre> </dd> 
 

</dl>
<p>Using <b>with_unbundled_env</b> is also necessary if you are shelling out to a different bundle. Any Bundler commands run in a subshell will inherit the current Gemfile, so commands that need to run in the context of a different bundle also need to use <b>with_unbundled_env</b>.</p>
<dl> 
 
<dd> <pre>Bundler.with_unbundled_env do
  Dir.chdir &quot;/other/bundler/project&quot; do
    `bundle exec ./script`
  end
end</pre> </dd> 
 

</dl>
<p>Bundler provides convenience helpers that wrap <b>system</b> and <b>exec</b>, and they can be used like this:</p>
<dl> 
 
<dd> <pre>Bundler.unbundled_system('brew install wget')
Bundler.unbundled_exec('brew install wget')</pre> </dd> 
 

</dl> <h2>RUBYGEMS PLUGINS</h2>
<p>At present, the Rubygems plugin system requires all files named <b>rubygems_plugin.rb</b> on the load path of <i>any</i> installed gem when any Ruby code requires <b>rubygems.rb</b>. This includes executables installed into the system, like <b>rails</b>, <b>rackup</b>, and <b>rspec</b>.</p>
<p>Since Rubygems plugins can contain arbitrary Ruby code, they commonly end up activating themselves or their dependencies.</p>
<p>For instance, the <b>gemcutter 0.5</b> gem depended on <b>json_pure</b>. If you had that version of gemcutter installed (even if you <i>also</i> had a newer version without this problem), Rubygems would activate <b>gemcutter 0.5</b> and <b>json_pure &lt;latest&gt;</b>.</p>
<p>If your Gemfile(5) also contained <b>json_pure</b> (or a gem with a dependency on <b>json_pure</b>), the latest version on your system might conflict with the version in your Gemfile(5), or the snapshot version in your <b>Gemfile.lock</b>.</p>
<p>If this happens, bundler will say:</p>
<dl> 
 
<dd> <pre>You have already activated json_pure 1.4.6 but your Gemfile
requires json_pure 1.4.3. Consider using bundle exec.</pre> </dd> 
 

</dl>
<p>In this situation, you almost certainly want to remove the underlying gem with the problematic gem plugin. In general, the authors of these plugins (in this case, the <b>gemcutter</b> gem) have released newer versions that are more careful in their plugins.</p>
<p>You can find a list of all the gems containing gem plugins by running</p>
<dl> 
 
<dd> <pre>ruby -e &quot;puts Gem.find_files('rubygems_plugin.rb')&quot;</pre> </dd> 
 

</dl>
<p>At the very least, you should remove all but the newest version of each gem plugin, and also remove all gem plugins that you aren't using (<b>gem uninstall gem_name</b>).</p>
