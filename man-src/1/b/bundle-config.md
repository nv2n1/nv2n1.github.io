---
title: "bundle-config(1)"
name: "bundle-config"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bundle-config/"
description: "bundle-config – Set bundler configuration options"
---

<p><b>bundle-config</b> - Set bundler configuration options</p> <h2>SYNOPSIS</h2>
<pre><code>bundle config [list]
bundle config [get [--local|--global]] NAME
bundle config [set [--local|--global]] NAME VALUE
bundle config unset [--local|--global] NAME</code></pre><h2>DESCRIPTION</h2>
<p>This command allows you to interact with Bundler's configuration system.</p>
<p>Bundler loads configuration settings in this order:</p>
<dl> 
<dt>1.</dt> 
<dd>Local config (<b>&lt;project_root&gt;/.bundle/config</b> or <b>$BUNDLE_APP_CONFIG/config</b>)</dd> 
<dt>2.</dt> 
<dd>Environmental variables (<b>ENV</b>)</dd> 
<dt>3.</dt> 
<dd>Global config (<b>~/.bundle/config</b>)</dd> 
<dt>4.</dt> 
<dd>Bundler default config</dd> 
 

</dl>
<p>Executing <b>bundle</b> with the <b>BUNDLE_IGNORE_CONFIG</b> environment variable set will cause it to ignore all configuration.</p> <h2>SUB-COMMANDS</h2> <h3>list (default command)</h3>
<p>Executing <b>bundle config list</b> will print a list of all bundler configuration for the current bundle, and where that configuration was set.</p> <h3>get</h3>
<p>Executing <b>bundle config get &lt;name&gt;</b> will print the value of that configuration setting, and all locations where it was set.</p>
<p><b>OPTIONS</b></p>
<dl> 
<dt><b>--local</b></dt> 
<dd>Get configuration from configuration file for the local application, namely, <b>&lt;project_root&gt;/.bundle/config</b>, or <b>$BUNDLE_APP_CONFIG/config</b> if <b>BUNDLE_APP_CONFIG</b> is set.</dd> 
<dt><b>--global</b></dt> 
<dd>Get configuration from configuration file global to all bundles executed as the current user, namely, from <b>~/.bundle/config</b>.</dd>
</dl> <h3>set</h3>
<p>Executing <b>bundle config set &lt;name&gt; &lt;value&gt;</b> defaults to setting <b>local</b> configuration if executing from within a local application, otherwise it will set <b>global</b> configuration.</p>
<p><b>OPTIONS</b></p>
<dl> 
<dt><b>--local</b></dt> 
<dd>Executing <b>bundle config set --local &lt;name&gt; &lt;value&gt;</b> will set that configuration in the directory for the local application. The configuration will be stored in <b>&lt;project_root&gt;/.bundle/config</b>. If <b>BUNDLE_APP_CONFIG</b> is set, the configuration will be stored in <b>$BUNDLE_APP_CONFIG/config</b>.</dd> 
<dt><b>--global</b></dt> 
<dd>Executing <b>bundle config set --global &lt;name&gt; &lt;value&gt;</b> will set that configuration to the value specified for all bundles executed as the current user. The configuration will be stored in <b>~/.bundle/config</b>. If <i>name</i> already is set, <i>name</i> will be overridden and user will be warned.</dd>
</dl> <h3>unset</h3>
<p>Executing <b>bundle config unset &lt;name&gt;</b> will delete the configuration in both local and global sources.</p>
<p><b>OPTIONS</b></p>
<dl> 
<dt><b>--local</b></dt> 
<dd>Executing <b>bundle config unset --local &lt;name&gt;</b> will delete the configuration only from the local application.</dd> 
<dt><b>--global</b></dt> 
<dd>Executing <b>bundle config unset --global &lt;name&gt;</b> will delete the configuration only from the user configuration.</dd>
</dl> <h2>CONFIGURATION KEYS</h2>
<p>Configuration keys in bundler have two forms: the canonical form and the environment variable form.</p>
<p>For instance, passing the <b>--without</b> flag to bundle <a href="/docs/linux/man/1-install/">install</a>(1) <i>bundle-install.1.html</i> prevents Bundler from installing certain groups specified in the Gemfile(5). Bundler persists this value in <b>app/.bundle/config</b> so that calls to <b>Bundler.setup</b> do not try to find gems from the <b>Gemfile</b> that you didn't install. Additionally, subsequent calls to bundle <a href="/docs/linux/man/1-install/">install</a>(1) <i>bundle-install.1.html</i> remember this setting and skip those groups.</p>
<p>The canonical form of this configuration is <b>&quot;without&quot;</b>. To convert the canonical form to the environment variable form, capitalize it, and prepend <b>BUNDLE_</b>. The environment variable form of <b>&quot;without&quot;</b> is <b>BUNDLE_WITHOUT</b>.</p>
<p>Any periods in the configuration keys must be replaced with two underscores when setting it via environment variables. The configuration key <b>local.rack</b> becomes the environment variable <b>BUNDLE_LOCAL__RACK</b>.</p> <h2>LIST OF AVAILABLE KEYS</h2>
<p>The following is a list of all configuration keys and their purpose. You can learn more about their operation in bundle <a href="/docs/linux/man/1-install/">install</a>(1) <i>bundle-install.1.html</i>.</p>
<ul> <li><b>api_request_size</b> (<b>BUNDLE_API_REQUEST_SIZE</b>): Configure how many dependencies to fetch when resolving the specifications. This configuration is only used when fetchig specifications from RubyGems servers that didn't implement the Compact Index API. Defaults to 100.</li> <li><b>auto_install</b> (<b>BUNDLE_AUTO_INSTALL</b>): Automatically run <b>bundle install</b> when gems are missing.</li> <li><b>bin</b> (<b>BUNDLE_BIN</b>): If configured, <b>bundle binstubs</b> will install executables from gems in the bundle to the specified directory. Otherwise it will create them in a <b>bin</b> directory relative to the Gemfile directory. These executables run in Bundler's context. If used, you might add this directory to your environment's <b>PATH</b> variable. For instance, if the <b>rails</b> gem comes with a <b>rails</b> executable, <b>bundle binstubs</b> will create a <b>bin/rails</b> executable that ensures that all referred dependencies will be resolved using the bundled gems.</li> <li><b>cache_all</b> (<b>BUNDLE_CACHE_ALL</b>): Cache all gems, including path and git gems. This needs to be explicitly before bundler 4, but will be the default on bundler 4.</li> <li><b>cache_all_platforms</b> (<b>BUNDLE_CACHE_ALL_PLATFORMS</b>): Cache gems for all platforms.</li> <li><b>cache_path</b> (<b>BUNDLE_CACHE_PATH</b>): The directory that bundler will place cached gems in when running <b>bundle package</b>, and that bundler will look in when installing gems. Defaults to <b>vendor/cache</b>.</li> <li><b>clean</b> (<b>BUNDLE_CLEAN</b>): Whether Bundler should run <b>bundle clean</b> automatically after <b>bundle install</b>. Defaults to <b>true</b> in Bundler 4, as long as <b>path</b> is not explicitly configured.</li> <li><b>console</b> (<b>BUNDLE_CONSOLE</b>): The console that <b>bundle console</b> starts. Defaults to <b>irb</b>.</li> <li><b>cooldown</b> (<b>BUNDLE_COOLDOWN</b>): Number of days a published gem version must age before bundler will resolve to it. Defaults to unset (no cooldown). Pass <b>0</b> to disable cooldown for an individual run.</li>
</ul>
<dl> 
 
<dd>The effective cooldown for any given gem is resolved from three layers, highest precedence first:</dd> 
<dt>1.</dt> 
<dd>CLI flag <b>--cooldown N</b> on <b>install</b>, <b>update</b>, <b>add</b>, and <b>outdated</b>.</dd> 
<dt>2.</dt> 
<dd>This setting (<b>bundle config set cooldown N</b> or <b>BUNDLE_COOLDOWN=N</b>).</dd> 
<dt>3.</dt> 
<dd>The per-source <b>cooldown:</b> keyword in the Gemfile, such as <b>source &quot;https://rubygems.org&quot;, cooldown: 7</b>.</dd> 
 
 
 
<dd>The CLI flag and this setting apply uniformly to every source, including ones declared with their own <b>cooldown:</b> value. To keep a private registry permanently exempt while still cooling down public gems, declare <b>source &quot;https://internal&quot;, cooldown: 0</b> in the Gemfile; remember that <b>--cooldown N</b> on the command line will still override it for that single run.</dd> 
 
<dd>Cooldown filtering depends on the gem server providing a per-version <b>created_at</b> timestamp in the v2 compact-index format. Versions without that metadata - older gem servers, historical entries that predate the v2 cutover on <b>rubygems.org</b>, or private registries that still emit the v1 format - are treated as outside the cooldown window and remain resolvable. If you rely on cooldown for supply-chain protection, confirm that the gem server emits <b>created_at</b> in its <b>/info/&lt;gem&gt;</b> responses.</dd>
</dl>
<ul> <li><b>default_cli_command</b> (<b>BUNDLE_DEFAULT_CLI_COMMAND</b>): The command that running <b>bundle</b> without arguments should run. Defaults to <b>cli_help</b> since Bundler 4, but can also be <b>install</b> which was the previous default.</li> <li><b>deployment</b> (<b>BUNDLE_DEPLOYMENT</b>): Equivalent to setting <b>frozen</b> to <b>true</b> and <b>path</b> to <b>vendor/bundle</b>.</li> <li><b>disable_checksum_validation</b> (<b>BUNDLE_DISABLE_CHECKSUM_VALIDATION</b>): Allow installing gems even if they do not match the checksum provided by RubyGems.</li> <li><b>disable_exec_load</b> (<b>BUNDLE_DISABLE_EXEC_LOAD</b>): Stop Bundler from using <b>load</b> to launch an executable in-process in <b>bundle exec</b>.</li> <li><b>disable_local_branch_check</b> (<b>BUNDLE_DISABLE_LOCAL_BRANCH_CHECK</b>): Allow Bundler to use a local git override without a branch specified in the Gemfile.</li> <li><b>disable_local_revision_check</b> (<b>BUNDLE_DISABLE_LOCAL_REVISION_CHECK</b>): Allow Bundler to use a local git override without checking if the revision present in the lockfile is present in the repository.</li> <li><b>disable_shared_gems</b> (<b>BUNDLE_DISABLE_SHARED_GEMS</b>): Stop Bundler from accessing gems installed to RubyGems' normal location.</li> <li><b>disable_version_check</b> (<b>BUNDLE_DISABLE_VERSION_CHECK</b>): Stop Bundler from checking if a newer Bundler version is available on rubygems.org.</li> <li><b>force_ruby_platform</b> (<b>BUNDLE_FORCE_RUBY_PLATFORM</b>): Ignore the current machine's platform and install only <b>ruby</b> platform gems. As a result, gems with native extensions will be compiled from source.</li> <li><b>frozen</b> (<b>BUNDLE_FROZEN</b>): Disallow any automatic changes to <b>Gemfile.lock</b>. Bundler commands will be blocked unless the lockfile can be installed exactly as written. Usually this will happen when changing the <b>Gemfile</b> manually and forgetting to update the lockfile through <b>bundle lock</b> or <b>bundle install</b>.</li> <li><b>gem.github_username</b> (<b>BUNDLE_GEM__GITHUB_USERNAME</b>): Sets a GitHub username or organization to be used in the <b>README</b> and <b>.gemspec</b> files when you create a new gem via <b>bundle gem</b> command. It can be overridden by passing an explicit <b>--github-username</b> flag to <b>bundle gem</b>.</li> <li><b>gem.push_key</b> (<b>BUNDLE_GEM__PUSH_KEY</b>): Sets the <b>--key</b> parameter for <b>gem push</b> when using the <b>rake release</b> command with a private gemstash server.</li> <li><b>gemfile</b> (<b>BUNDLE_GEMFILE</b>): The name of the file that bundler should use as the <b>Gemfile</b>. This location of this file also sets the root of the project, which is used to resolve relative paths in the <b>Gemfile</b>, among other things. By default, bundler will search up from the current working directory until it finds a <b>Gemfile</b>.</li> <li><b>global_gem_cache</b> (<b>BUNDLE_GLOBAL_GEM_CACHE</b>): Whether Bundler should cache all gems and compiled extensions globally, rather than locally to the configured installation path.</li> <li><b>ignore_funding_requests</b> (<b>BUNDLE_IGNORE_FUNDING_REQUESTS</b>): When set, no funding requests will be printed.</li> <li><b>ignore_messages</b> (<b>BUNDLE_IGNORE_MESSAGES</b>): When set, no post install messages will be printed. To silence a single gem, use dot notation like <b>ignore_messages.httparty true</b>.</li> <li><b>init_gems_rb</b> (<b>BUNDLE_INIT_GEMS_RB</b>): Generate a <b>gems.rb</b> instead of a <b>Gemfile</b> when running <b>bundle init</b>.</li> <li><b>jobs</b> (<b>BUNDLE_JOBS</b>): The number of gems Bundler can download and install in parallel. Defaults to the number of available processors.</li> <li><b>lockfile</b> (<b>BUNDLE_LOCKFILE</b>): The path to the lockfile that bundler should use. By default, Bundler adds <b>.lock</b> to the end of the <b>gemfile</b> entry. Can be set to <b>false</b> in the Gemfile to disable lockfile creation entirely (see gemfile(5)).</li> <li><b>lockfile_checksums</b> (<b>BUNDLE_LOCKFILE_CHECKSUMS</b>): Whether Bundler should include a checksums section in new lockfiles, to protect from compromised gem sources. Defaults to true. Bundler's own checksum is only included when its <b>.gem</b> file is cached, which may not be the case when Bundler is installed as a default gem.</li> <li><b>no_install</b> (<b>BUNDLE_NO_INSTALL</b>): Whether <b>bundle package</b> should skip installing gems.</li> <li><b>no_prune</b> (<b>BUNDLE_NO_PRUNE</b>): Whether Bundler should leave outdated gems unpruned when caching.</li> <li><b>only</b> (<b>BUNDLE_ONLY</b>): A space-separated list of groups to install only gems of the specified groups. Please check carefully if you want to install also gems without a group, because they get put inside <b>default</b> group. For example <b>only test:default</b> will install all gems specified in test group and without one.</li> <li><b>path</b> (<b>BUNDLE_PATH</b>): The location on disk where all gems in your bundle will be located regardless of <b>$GEM_HOME</b> or <b>$GEM_PATH</b> values. Bundle gems not found in this location will be installed by <b>bundle install</b>. When not set, Bundler install by default to a <b>.bundle</b> directory relative to repository root in Bundler 4, and to the default system path (<b>Gem.dir</b>) before Bundler 4. That means that before Bundler 4, Bundler shares this location with Rubygems, and <b>gem install ...</b> will have gems installed in the same location and therefore, gems installed without <b>path</b> set will show up by calling <b>gem list</b>. This will not be the case in Bundler 4.</li> <li><b>path.system</b> (<b>BUNDLE_PATH__SYSTEM</b>): Whether Bundler will install gems into the default system path (<b>Gem.dir</b>).</li> <li><b>plugins</b> (<b>BUNDLE_PLUGINS</b>): Enable Bundler's experimental plugin system.</li> <li><b>prefer_patch</b> (<b>BUNDLE_PREFER_PATCH</b>): Prefer updating only to next patch version during updates. Makes <b>bundle update</b> calls equivalent to <b>bundler update --patch</b>.</li> <li><b>redirect</b> (<b>BUNDLE_REDIRECT</b>): The number of redirects allowed for network requests. Defaults to <b>5</b>.</li> <li><b>retry</b> (<b>BUNDLE_RETRY</b>): The number of times to retry failed network requests. Defaults to <b>3</b>.</li> <li><b>shebang</b> (<b>BUNDLE_SHEBANG</b>): The program name that should be invoked for generated binstubs. Defaults to the ruby install name used to generate the binstub.</li> <li><b>silence_deprecations</b> (<b>BUNDLE_SILENCE_DEPRECATIONS</b>): Whether Bundler should silence deprecation warnings for behavior that will be changed in the next major version.</li> <li><b>silence_root_warning</b> (<b>BUNDLE_SILENCE_ROOT_WARNING</b>): Silence the warning Bundler prints when installing gems as root.</li> <li><b>simulate_version</b> (<b>BUNDLE_SIMULATE_VERSION</b>): The virtual version Bundler should use for activating feature flags. Can be used to simulate all the new functionality that will be enabled in a future major version.</li> <li><b>ssl_ca_cert</b> (<b>BUNDLE_SSL_CA_CERT</b>): Path to a designated CA certificate file or folder containing multiple certificates for trusted CAs in PEM format.</li> <li><b>ssl_client_cert</b> (<b>BUNDLE_SSL_CLIENT_CERT</b>): Path to a designated file containing a X.509 client certificate and key in PEM format.</li> <li><b>ssl_verify_mode</b> (<b>BUNDLE_SSL_VERIFY_MODE</b>): The SSL verification mode Bundler uses when making HTTPS requests. Defaults to verify peer.</li> <li><b>system_bindir</b> (<b>BUNDLE_SYSTEM_BINDIR</b>): The location where RubyGems installs binstubs. Defaults to <b>Gem.bindir</b>.</li> <li><b>timeout</b> (<b>BUNDLE_TIMEOUT</b>): The seconds allowed before timing out for network requests. Defaults to <b>10</b>.</li> <li><b>update_requires_all_flag</b> (<b>BUNDLE_UPDATE_REQUIRES_ALL_FLAG</b>): Require passing <b>--all</b> to <b>bundle update</b> when everything should be updated, and disallow passing no options to <b>bundle update</b>.</li> <li><b>user_agent</b> (<b>BUNDLE_USER_AGENT</b>): The custom user agent fragment Bundler includes in API requests.</li> <li><b>verbose</b> (<b>BUNDLE_VERBOSE</b>): Whether Bundler should print verbose output. Defaults to <b>false</b>, unless the <b>--verbose</b> CLI flag is used.</li> <li><b>version</b> (<b>BUNDLE_VERSION</b>): The version of Bundler to use when running under Bundler environment. Defaults to <b>lockfile</b>. You can also specify <b>system</b> or <b>x.y.z</b>. <b>lockfile</b> will use the Bundler version specified in the <b>Gemfile.lock</b>, <b>system</b> will use the system version of Bundler, and <b>x.y.z</b> will use the specified version of Bundler.</li> <li><b>with</b> (<b>BUNDLE_WITH</b>): A space-separated or <b>:</b>-separated list of groups whose gems bundler should install.</li> <li><b>without</b> (<b>BUNDLE_WITHOUT</b>): A space-separated or <b>:</b>-separated list of groups whose gems bundler should not install.</li>
</ul>
<dl> 
 

</dl> <h2>BUILD OPTIONS</h2>
<p>You can use <b>bundle config</b> to give Bundler the flags to pass to the gem installer every time bundler tries to install a particular gem.</p>
<p>A very common example, the <b>mysql</b> gem, requires Snow Leopard users to pass configuration flags to <b>gem install</b> to specify where to find the <b>mysql_config</b> executable.</p>
<dl> 
 
<dd> <pre>gem install mysql -- --with-mysql-config=/usr/local/mysql/bin/mysql_config</pre> </dd> 
 

</dl>
<p>Since the specific location of that executable can change from machine to machine, you can specify these flags on a per-machine basis.</p>
<dl> 
 
<dd> <pre>bundle config set --global build.mysql --with-mysql-config=/usr/local/mysql/bin/mysql_config</pre> </dd> 
 

</dl>
<p>After running this command, every time bundler needs to install the <b>mysql</b> gem, it will pass along the flags you specified.</p> <h2>LOCAL GIT REPOS</h2>
<p>Bundler also allows you to work against a git repository locally instead of using the remote version. This can be achieved by setting up a local override:</p>
<dl> 
 
<dd> <pre>bundle config set --local local.GEM_NAME /path/to/local/git/repository</pre> </dd> 
 

</dl>
<p>Important: This feature only works for gems that are specified with a git source in your Gemfile. It does not work for gems installed from RubyGems or other sources. The gem must be defined with <b>git:</b> option pointing to a remote repository.</p>
<p>For example, if your Gemfile contains:</p>
<dl> 
 
<dd> <pre>gem &quot;rack&quot;, git: &quot;https://github.com/rack/rack.git&quot;, branch: &quot;main&quot;</pre> </dd> 
 

</dl>
<p>Then you can use a local Rack repository by running:</p>
<dl> 
 
<dd> <pre>bundle config set --local local.rack ~/Work/git/rack</pre> </dd> 
 

</dl>
<p>Now instead of checking out the remote git repository, the local override will be used. Similar to a path source, every time the local git repository change, changes will be automatically picked up by Bundler. This means a commit in the local git repo will update the revision in the <b>Gemfile.lock</b> to the local git repo revision. This requires the same attention as git submodules. Before pushing to the remote, you need to ensure the local override was pushed, otherwise you may point to a commit that only exists in your local machine. You'll also need to CGI escape your usernames and passwords as well.</p>
<p>Bundler does many checks to ensure a developer won't work with invalid references. Particularly, we force a developer to specify a branch in the <b>Gemfile</b> in order to use this feature. If the branch specified in the <b>Gemfile</b> and the current branch in the local git repository do not match, Bundler will abort. This ensures that a developer is always working against the correct branches, and prevents accidental locking to a different branch.</p>
<p>Finally, Bundler also ensures that the current revision in the <b>Gemfile.lock</b> exists in the local git repository. By doing this, Bundler forces you to fetch the latest changes in the remotes.</p>
<p>If you need to temporarily use a local version of a gem that is normally installed from RubyGems (not from git), use a path source instead:</p>
<dl> 
 
<dd> <pre>gem &quot;rack&quot;, path: &quot;~/Work/git/rack&quot;</pre> </dd> 
 

</dl> <h2>MIRRORS OF GEM SOURCES</h2>
<p>Bundler supports overriding gem sources with mirrors. This allows you to configure rubygems.org as the gem source in your Gemfile while still using your mirror to fetch gems.</p>
<dl> 
 
<dd> <pre>bundle config set --global mirror.SOURCE_URL MIRROR_URL</pre> </dd> 
 

</dl>
<p>For example, to use a mirror of https://rubygems.org hosted at https://example.org:</p>
<dl> 
 
<dd> <pre>bundle config set --global mirror.https://rubygems.org https://example.org</pre> </dd> 
 

</dl>
<p>Each mirror also provides a fallback timeout setting. If the mirror does not respond within the fallback timeout, Bundler will try to use the original server instead of the mirror.</p>
<dl> 
 
<dd> <pre>bundle config set --global mirror.SOURCE_URL.fallback_timeout TIMEOUT</pre> </dd> 
 

</dl>
<p>For example, to fall back to rubygems.org after 3 seconds:</p>
<dl> 
 
<dd> <pre>bundle config set --global mirror.https://rubygems.org.fallback_timeout 3</pre> </dd> 
 

</dl>
<p>The default fallback timeout is 0.1 seconds, but the setting can currently only accept whole seconds (for example, 1, 15, or 30).</p> <h2>CREDENTIALS FOR GEM SOURCES</h2>
<p>Bundler allows you to configure credentials for any gem source, which allows you to avoid putting secrets into your Gemfile.</p>
<dl> 
 
<dd> <pre>bundle config set --global SOURCE_HOSTNAME USERNAME:PASSWORD</pre> </dd> 
 

</dl>
<p>For example, to save the credentials of user <b>claudette</b> for the gem source at <b>gems.longerous.com</b>, you would run:</p>
<dl> 
 
<dd> <pre>bundle config set --global gems.longerous.com claudette:s00pers3krit</pre> </dd> 
 

</dl>
<p>Or you can set the credentials as an environment variable like this:</p>
<dl> 
 
<dd> <pre>export BUNDLE_GEMS__LONGEROUS__COM=&quot;claudette:s00pers3krit&quot;</pre> </dd> 
 

</dl>
<p>For gems with a git source with HTTP(S) URL you can specify credentials like so:</p>
<dl> 
 
<dd> <pre>bundle config set --global https://github.com/ruby/rubygems.git username:password</pre> </dd> 
 

</dl>
<p>Or you can set the credentials as an environment variable like so:</p>
<dl> 
 
<dd> <pre>export BUNDLE_GITHUB__COM=username:password</pre> </dd> 
 

</dl>
<p>This is especially useful for private repositories on hosts such as GitHub, where you can use personal OAuth tokens:</p>
<dl> 
 
<dd> <pre>export BUNDLE_GITHUB__COM=abcd0123generatedtoken:x-oauth-basic</pre> </dd> 
 

</dl>
<p>Note that any configured credentials will be redacted by informative commands such as <b>bundle config list</b> or <b>bundle config get</b>, unless you use the <b>--parseable</b> flag. This is to avoid unintentionally leaking credentials when copy-pasting bundler output.</p>
<p>Also note that to guarantee a sane mapping between valid environment variable names and valid host names, bundler makes the following transformations:</p>
<ul> <li>Any <b>-</b> characters in a host name are mapped to a triple underscore (<b>___</b>) in the corresponding environment variable.</li> <li>Any <b>.</b> characters in a host name are mapped to a double underscore (<b>__</b>) in the corresponding environment variable.</li>
</ul>
<dl> 
 

</dl>
<p>This means that if you have a gem server named <b>my.gem-host.com</b>, you'll need to use the <b>BUNDLE_MY__GEM___HOST__COM</b> variable to configure credentials for it through ENV.</p> <h2>CONFIGURE BUNDLER DIRECTORIES</h2>
<p>Bundler's home, cache and plugin directories and config file can be configured through environment variables. The default location for Bundler's home directory is <b>~/.bundle</b>, which all directories inherit from by default. The following outlines the available environment variables and their default values</p>
<dl> 
 
<dd> <pre>BUNDLE_USER_HOME : $HOME/.bundle
BUNDLE_USER_CACHE : $BUNDLE_USER_HOME/cache
BUNDLE_USER_CONFIG : $BUNDLE_USER_HOME/config
BUNDLE_USER_PLUGIN : $BUNDLE_USER_HOME/plugin</pre> </dd> 
 

</dl>
