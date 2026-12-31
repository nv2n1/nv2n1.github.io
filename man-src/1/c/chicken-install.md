---

title: "chicken-install(1)"
name: "chicken-install"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chicken-install/"
description: "chicken-install – download and install extension libraries for CHICKEN Scheme"
---

<p><code>chicken-install</code> – download and install extension libraries for CHICKEN Scheme</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>chicken-install</code></td> <td>[<var>OPTION ...</var>] [<var>NAME[:VERSION] ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>chicken-install</code> downloads, compiles and installs a prepackaged extension library from sources. If no extension name is given on the command line, then any existing <i>egg</i> descriptions in the current directory will be executed in unspecified order.</p>
<p>The program accepts following arguments:</p>
<dl> 
<dt><code>-h</code>, <code>-help</code></dt> 
<dd>Show usage and exit.</dd> 
<dt><code>-version</code></dt> 
<dd>Show version and exit.</dd> 
<dt><code>-v</code>, <code>-verbose</code></dt> 
<dd>Print extra information during installation.</dd> 
<dt><code>-force</code></dt> 
<dd>Install without confirmation, even if versions don't match.</dd> 
<dt><code>-k</code>, <code>-keep</code></dt> 
<dd>Keep temporary files.</dd> 
<dt><code>-s</code>, <code>-sudo</code></dt> 
<dd>Use an external program to elevate privileges for filesystem operations. The program defaults to <a href="/docs/linux/man/8-sudo/">sudo</a>(8) but can be overridden with the <code>SUDO</code> environment variable.</dd> 
<dt><code>-r</code>, <code>-retrieve</code></dt> 
<dd>Just retrieve the egg, don't install it (giving <code>-r</code> more than once implies <code>-recursive</code>).</dd> 
<dt><code>-recursive</code></dt> 
<dd>If <code>-retrieve</code> is given, also fetch dependencies recursively.</dd> 
<dt><code>-dry-run</code></dt> 
<dd>Do not build or install, just print the locations of the generated build &amp; install scripts.</dd> 
<dt><code>-list-versions</code></dt> 
<dd>List available versions for the given eggs.</dd> 
<dt><code>-purge</code></dt> 
<dd>Remove cached files for given eggs (or purge cache completely).</dd> 
<dt><code>-host</code></dt> 
<dd>When cross-compiling, only compile extensions for host.</dd> 
<dt><code>-target</code></dt> 
<dd>When cross-compiling, only compile extensions for target.</dd> 
<dt><code>-test</code></dt> 
<dd>Run included test cases, if available.</dd> 
<dt><code>-n</code>, <code>-no-install</code></dt> 
<dd>Do not install the egg, just build it.</dd> 
<dt><code>-no-install-dependencies</code></dt> 
<dd>Do not install dependencies. Note that this option may result in build failures due to missing extension libraries.</dd> 
<dt><code>-u</code>, <code>-update-db</code></dt> 
<dd>Update export database.</dd> 
<dt><code>-repository</code></dt> 
<dd>Print path used for egg installation.</dd> 
<dt><code>-override</code> <var>filename</var></dt> 
<dd>Override versions for installed eggs with information from <var>filename</var>.</dd> 
<dt><code>-from-list</code> <var>filename</var></dt> 
<dd>Install eggs listed in <var>filename</var>, which has the same format as <a href="/docs/linux/man/1-chicken-status/">chicken-status</a>(1)'s <code>-list</code> output. This option may be given multiple times.</dd> 
<dt><code>-cached</code></dt> 
<dd>Only install eggs from cache, do not download.</dd> 
<dt><code>-feature</code>, <code>-D</code> <var>name</var></dt> 
<dd>Register feature <var>name</var>, usable as a condition in cond-expand clauses.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>Following environment variables change the behaviour of <code>chicken-install</code>:</p>
<dl> 
<dt><code>CHICKEN_EGG_CACHE</code></dt> 
<dd>Location where eggs are retrieved and built.</dd> 
<dt><code>CHICKEN_INSTALL_REPOSITORY</code></dt> 
<dd>The path where extension libraries are installed. Defaults to the package library path selected during configuration (usually /var/lib/chicken/&lt;binary-version&gt;).</dd> 
<dt><code>SUDO</code></dt> 
<dd>The command to execute when using <code>-s</code> flag in command. If not provided, defaults to <a href="/docs/linux/man/8-sudo/">sudo</a>(8).</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>$XDG_CONFIG_HOME/chicken/setup.defaults</dt> 
<dd>User specific setup.defaults file. ( <code>$XDG_CONFIG_HOME</code> defaults to $HOME/.config )</dd> 
<dt>$prefix/share/chicken/setup.default</dt> 
<dd>System-wide setup.defaults file.</dd> 
<dt>$XDG_CACHE_HOME/chicken-install/</dt> 
<dd>Default directory for cached eggs. ( <code>$XDG_CACHE_HOME</code> defaults to $HOME/.cache )</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>chicken-install</code> utility exits 0 on success, 2 if the user aborted an operation, 3 if it was invoked with no explicitly given egg names and no *.egg files could be found in the current directory, and &gt;0 if any other error occurs.</p> <h2>EXAMPLES</h2>
<p>Install ‘regex’ egg as root user:</p>

<p><code># chicken-install regex</code></p>
<p>Install an egg as an normal user but using <a href="/docs/linux/man/8-sudo/">sudo</a>(8):</p>

<p><code>$ chicken-install -s regex</code></p>
<p>Install an egg as an normal user but elevating privileges with different program, such as OpenBSD doas(1):</p>

<p><code>$ SUDO=/usr/bin/doas chicken-install -s regex</code></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-chicken/">chicken</a>(1), <a href="/docs/linux/man/1-chicken-status/">chicken-status</a>(1), <a href="/docs/linux/man/1-chicken-uninstall/">chicken-uninstall</a>(1), <a href="/docs/linux/man/1-csc/">csc</a>(1)</p>
<p>More information can be found in the <a href="http://wiki.call-cc.org/manual/index">CHICKEN User's Manual</a>.</p> <h2>AUTHORS</h2>
<p>The CHICKEN Team</p> <h2>BUGS</h2>
<p>Submit bug reports by e-mail to <a href="mailto:chicken-janitors@nongnu.org">chicken-janitors@nongnu.org</a></p>
