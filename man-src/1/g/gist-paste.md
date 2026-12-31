---

title: "gist-paste(1)"
name: "gist-paste"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gist-paste/"
description: "gist-paste – upload code to https://gist.github.com"
---

<p><b>gist-paste</b> - upload code to https://gist.github.com</p> <h2>Synopsis</h2>
<pre><code>The gist gem provides a gist-paste command that you can use from your terminal to upload content to https://gist.github.com/.</code></pre><h2>Installation</h2>
<dl> 
<dt>•</dt> 
<dd>If you have ruby installed:</dd>
<dd>gem install gist</dd></dl>
<dl> 
<dt>•</dt> 
<dd>If you´re using Bundler:</dd>
<dd>source :rubygems gem ´gist´</dd></dl>
<dl> 
<dt>•</dt> 
<dd>For OS X, gist lives in Homebrew</dd>
<dd>brew install gist</dd></dl>
<dl> 
<dt>•</dt> 
<dd>For FreeBSD, gist lives in ports</dd>
<dd>pkg install gist</dd></dl>
<dl> 
<dt>•</dt> 
<dd>For Ubuntu/Debian</dd>
<dd>apt install gist</dd></dl>
<p>Note: Debian renames the binary to <b>gist-paste</b> to avoid a name conflict.</p> <h2>Command</h2>
<dl> 
<dt>•</dt> 
<dd>To upload the contents of <b>a.rb</b> just:</dd>
<dd>gist-paste a.rb</dd></dl>
<dl> 
<dt>•</dt> 
<dd>Upload multiple files:</dd>
<dd>gist-paste a b c gist *.rb</dd></dl>
<dl> 
<dt>•</dt> 
<dd>By default it reads from STDIN, and you can set a filename with <b>-f</b>.</dd>
<dd>gist-paste -f test.rb &lt;a.rb</dd></dl>
<dl> 
<dt>•</dt> 
<dd>Alternatively, you can just paste from the clipboard:</dd>
<dd>gist-paste -P</dd></dl>
<dl> 
<dt>•</dt> 
<dd>Use <b>-p</b> to make the gist private:</dd>
<dd>gist-paste -p a.rb</dd></dl>
<dl> 
<dt>•</dt> 
<dd>Use <b>-d</b> to add a description:</dd>
<dd>gist-paste -d &quot;Random rbx bug&quot; a.rb</dd></dl>
<dl> 
<dt>•</dt> 
<dd>You can update existing gists with <b>-u</b>:</dd>
<dd>gist-paste -u GIST_ID FILE_NAME gist -u 42f2c239d2eb57299408 test.txt</dd></dl>
<dl> 
<dt>•</dt> 
<dd>If you´d like to copy the resulting URL to your clipboard, use <b>-c</b>.</dd>
<dd>gist-paste -c &lt;a.rb</dd></dl>
<dl> 
<dt>•</dt> 
<dd>If you´d like to copy the resulting embeddable URL to your clipboard, use <b>-e</b>.</dd>
<dd>gist-paste -e &lt;a.rb</dd></dl>
<dl> 
<dt>•</dt> 
<dd>And you can just ask <b>gist-paste</b> to open a browser window directly with <b>-o</b>.</dd>
<dd>gist-paste -o &lt;a.rb</dd></dl>
<dl> 
<dt>•</dt> 
<dd>To list (public gists or all gists for authed user) gists for user</dd>
<dd>gist-paste -l : all gists for authed user</dd> 
 
<dd>gist-paste -l defunkt : list defunkt´s public gists</dd></dl>
<p>To read a gist and print it to STDOUT</p>
<dl> 
 
<dd> <pre>gist-paste -r GIST_ID
gist-paste -r 374130</pre> </dd> 
 

</dl>
<dl> 
<dt>•</dt> 
<dd>See <b>gist-paste --help</b> for more detail.</dd>
</dl> <h2>Login</h2>
<p>Before you use <b>gist-paste</b> for the first time you will need to log in. There are two supported login flows:</p>
<dl> 
<dt>1.</dt> 
<dd>The Github device-code Oauth flow. This is the default for authenticating to github.com, and can be enabled for Github Enterprise by creating an Oauth app, and exporting the environment variable <b>GIST_CLIENT_ID</b> with the client id of the Oauth app.</dd> 
<dt>2.</dt> 
<dd>The (deprecated) username and password token exchange flow. This is the default for GitHub Enterprise, and can be used to log into github.com by exporting the environment variable <b>GIST_USE_USERNAME_AND_PASSWORD</b>.</dd> 
 

</dl> <h3>The device-code flow</h3>
<p>This flow allows you to obtain a token by logging into GitHub in the browser and typing a verification code. This is the preferred mechanism.</p>
<dl> 
 
<dd> <pre>gist-paste --login
Requesting login parameters...
Please sign in at https://github.com/login/device
  and enter code: XXXX-XXXX
Success! https://github.com/settings/connections/applications/4f7ec0d4eab38e74384e</pre> </dd> 
 

</dl>
<p>The returned access_token is stored in <b>~/.gist</b> and used for all future gisting. If you need to you can revoke access from https://github.com/settings/connections/applications/4f7ec0d4eab38e74384e.</p> <h3>The username-password flow</h3>
<p>This flow asks for your GitHub username and password (and 2FA code), and exchanges them for a token with the &quot;gist&quot; permission (your username and password are not stored). This mechanism is deprecated by GitHub, but may still work with GitHub Enterprise.</p>
<dl> 
 
<dd> <pre>gist-paste --login
Obtaining OAuth2 access_token from GitHub.
GitHub username: ConradIrwin
GitHub password:
2-factor auth code:
Success! https://github.com/settings/tokens</pre> </dd> 
 

</dl>
<p>This token is stored in <b>~/.gist</b> and used for all future gisting. If you need to you can revoke it from https://github.com/settings/tokens, or just delete the file.</p>
<p>If you have a complicated authorization requirement you can manually create a token file by pasting a GitHub token with <b>gist</b> scope (and maybe the <b>user:email</b> for GitHub Enterprise) into a file called <b>~/.gist</b>. You can create one from https://github.com/settings/tokens</p>
<p>This file should contain only the token (~40 hex characters), and to make it easier to edit, can optionally have a final newline (<b>\n</b> or <b>\r\n</b>).</p>
<p>For example, one way to create this file would be to run:</p>
<dl> 
 
<dd> <pre>(umask 0077 &amp;&amp; echo MY_SECRET_TOKEN &gt; ~/.gist)</pre> </dd> 
 

</dl>
<p>The <b>umask</b> ensures that the file is only accessible from your user account.</p> <h3>GitHub Enterprise</h3>
<p>If you´d like <b>gist-paste</b> to use your locally installed GitHub Enterprise <i>https://enterprise.github.com/</i>, you need to export the <b>GITHUB_URL</b> environment variable (usually done in your <b>~/.bashrc</b>).</p>
<dl> 
 
<dd> <pre>export GITHUB_URL=http://github.internal.example.com/</pre> </dd> 
 

</dl>
<p>Once you´ve done this and restarted your terminal (or run <b>source ~/.bashrc</b>), gist-paste will automatically use GitHub Enterprise instead of the public github.com</p>
<p>Your token for GitHub Enterprise will be stored in <b>.gist.&lt;protocol&gt;.&lt;server.name&gt;[.&lt;port&gt;]</b> (e.g. <b>~/.gist.http.github.internal.example.com</b> for the GITHUB_URL example above) instead of <b>~/.gist</b>.</p>
<p>If you have multiple servers or use Enterprise and public GitHub often, you can work around this by creating scripts that set the env var and then run <b>gist-paste</b>. Keep in mind that to use the public GitHub you must unset the env var. Just setting it to the public URL will not work. Use <b>unset GITHUB_URL</b></p> <h3>Token file format</h3>
<p>If you cannot use passwords, as most Enterprise installations do, you can generate the token via the web interface and then simply save the string in the correct file. Avoid line breaks or you might see: <b>$ gist-paste -l Error: Bad credentials</b></p>
<dl> 
<dt>You can also use Gist as a library from inside your ruby code:</dt> 

<dd>Gist.gist(&quot;Look.at(:my =&gt; ´awesome´).code&quot;)</dd></dl>
<p>If you need more advanced features you can also pass:</p>
<ul> <li><b>:access_token</b> to authenticate using OAuth2 (default is `File.read(&quot;~/.gist&quot;)).</li> <li><b>:filename</b> to change the syntax highlighting (default is <b>a.rb</b>).</li> <li><b>:public</b> if you want your gist to have a guessable url.</li> <li><b>:description</b> to add a description to your gist.</li> <li><b>:update</b> to update an existing gist (can be a URL or an id).</li> <li><b>:copy</b> to copy the resulting URL to the clipboard (default is false).</li> <li><b>:open</b> to open the resulting URL in a browser (default is false).</li>
</ul>
<dl> 
 

</dl>
<p>NOTE: The access_token must have the <b>gist</b> scope and may also require the <b>user:email</b> scope.</p>
<dl> 
<dt>•</dt> 
<dd>If you want to upload multiple files in the same gist, you can:</dd>
<dd>Gist.multi_gist(&quot;a.rb&quot; =&gt; &quot;Foo.bar&quot;, &quot;a.py&quot; =&gt; &quot;Foo.bar&quot;)</dd></dl>
<dl> 
<dt>•</dt> 
<dd>If you´d rather use gist-paste´s builtin access_token, then you can force the user to obtain one by calling:</dd>
<dd>Gist.login!</dd></dl>
<dl> 
<dt>•</dt> 
<dd>This will take them through the process of obtaining an OAuth2 token, and storing it in <b>~/.gist</b>, where it can later be read by <b>Gist.gist</b></dd>
</dl> <h2>Configuration</h2>
<dl> 
<dt>•</dt> 
<dd>If you´d like <b>-o</b> or <b>-c</b> to be the default when you use the gist-paste executable, add an alias to your <b>~/.bashrc</b> (or equivalent). For example:</dd>
<dd>alias gist=´gist -c´</dd></dl>
<dl> 
<dt>•</dt> 
<dd>If you´d prefer gist-paste to open a different browser, then you can export the BROWSER environment variable:</dd>
<dd>export BROWSER=google-chrome</dd></dl>
<p>If clipboard or browser integration don´t work on your platform, please file a bug or (more ideally) a pull request.</p>
<p>If you need to use an HTTP proxy to access the internet, export the <b>HTTP_PROXY</b> or <b>http_proxy</b> environment variable and gist-paste will use it.</p> <h2>Meta-fu</h2>
<p>Thanks to @defunkt and @indirect for writing and maintaining versions 1 through 3. Thanks to @rking and @ConradIrwin for maintaining version 4.</p>
<p>Licensed under the MIT license. Bug-reports, and pull requests are welcome.</p>
