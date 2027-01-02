---
title: "rbenv-uninstall(1)"
name: "rbenv-uninstall"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rbenv-uninstall/"
description: "ruby-build – Download, compile, and install a version of Ruby"
---

<p>ruby-build – Download, compile, and install a version of Ruby</p> <h2>SYNOPSIS</h2>
<pre><code>ruby-build [-dvpk] &lt;definition&gt; &lt;prefix&gt; [-- &lt;configure-args&gt;...]
ruby-build {--list|--definitions}
ruby-build --resolve &lt;version&gt;
ruby-build --version</code></pre><h2>DESCRIPTION</h2>
<p>ruby-build downloads, compiles, and installs a Ruby version named by the <i>definition</i> argument into the location specified by <i>prefix</i>.</p>
<p>The <i>definition</i> argument can be a path to a file on disk, in which case it is sourced into ruby-build as a bash script.</p>
<p>Optionally, extra Ruby <i>configure-args</i> may be listed after &quot;--&quot; and will get forwarded to the ./configure invocation.</p>
<p>By default, all compile output is redirected to a log file at $TMPDIR/ruby-build.*.log. Activate the verbose mode to skip the log file and print everything to standard streams.</p> <h2>RUBY VERSIONS</h2>
<p>When listing &quot;latest&quot; Ruby versions, such as in --list output, ruby-build only knows of Ruby versions that are bundled with this project. That means that when a new Ruby version comes out, ruby-build will not know about it immediately; you will have to upgrade ruby-build before you can use it to install the new Ruby version.</p> <h2>RUBY IMPLEMENTATIONS</h2>
<p>ruby-build ships with definitions for the following Ruby implementations:</p>

<p>•CRuby, also known as &quot;MRI&quot;: denoted by version numbers in form of &quot;X.Y.Z&quot;. This is the main Ruby implementation that most people use.</p>

<p>•&quot;jruby&quot;: High-performance Ruby implementation with real threading built on top of the Java virtual machine (JVM).</p>

<p>•&quot;mruby&quot;: Lightweight Ruby for microcontrollers.</p>

<p>•&quot;picoruby&quot;: Alternative mruby implementation for one-chip microcontrollers.</p>

<p>•&quot;truffleruby&quot;: The Native standalone distribution of TruffleRuby, an implementation of Ruby on top of GraalVM’s Truffle framework.</p>

<p>•&quot;truffleruby+graalvm&quot;: The JVM standalone distribution of TruffleRuby.</p>
<p>The <i>definition</i> argument may optionally start with &quot;ruby-&quot;, in which case it resolves to a CRuby that matches the version number that follows. The <i>definition</i> argument may also be a name of one of the alternative Ruby implementations, in which case the latest version of that implementation will be installed.</p> <h2>OPTIONS</h2>
<p><b>-l, --list</b></p>
<p>List latest stable releases for each Ruby</p>
<p><b>--definitions</b></p>
<p>List all local definitions, including outdated ones</p>
<p><b>--resolve</b></p>
<p>Print the definition name of the latest stable Ruby version matching the <i>version</i> argument</p>
<p><b>--version</b></p>
<p>Show version of ruby-build</p>
<p><b>-d, --dir</b></p>
<p>Install the Ruby in the <i>prefix/definition</i> destination instead of directly in <i>prefix</i></p>
<p><b>-v, --verbose</b></p>
<p>Verbose mode: forward all build output to stdout/stderr</p>
<p><b>-p, --patch</b></p>
<p>Apply a patch from stdin before building</p>
<p><b>-k, --keep</b></p>
<p>Do not remove source tree after installation</p>
<p><b>-4, --ipv4</b></p>
<p>Resolve names to IPv4 addresses only</p>
<p><b>-6, --ipv6</b></p>
<p>Resolve names to IPv6 addresses only</p> <h2>EXAMPLES</h2>
<p>Install a Ruby version while tweaking some configuration options:</p>
 <pre>$ ruby-build 3.4.9 /path/to/destination -- --disable-install-doc --with-openssl-dir=/opt/openssl</pre> <p>Install a Ruby version to ~/.rubies/ruby-3.4.9:</p>
 <pre>$ ruby-build --dir ruby-3.4.9 ~/.rubies</pre> <p>Install the latest Ruby 3.x version to ~/.rubies/ruby-3.x.y:</p>
 <pre>$ ruby-build --dir ruby-3 ~/.rubies</pre> <p>Install a Ruby version to ~/.rbenv/versions/3.3.11:</p>
 <pre>$ ruby-build --dir 3.3.11 ~/.rbenv/versions</pre> <p>Usage as rbenv plugin, accomplishes the same as the previous example:</p>
 <pre>$ rbenv install 3.3.11</pre> <h2>ENVIRONMENT VARIABLES</h2>
<p><b>TMPDIR</b></p>
<p>The location to write temporary files on disk</p>
<p><b>RUBY_BUILD_BUILD_PATH</b> (default: a timestamped subdirectory of <i>TMPDIR</i>)</p>
<p>The build location for downloading source files to and compiling</p>
<p><b>RUBY_BUILD_CACHE_PATH</b> (default: &quot;~/.rbenv/cache&quot; if invoked as rbenv plugin)</p>
<p>Where to cache downloaded package files</p>
<p><b>RUBY_BUILD_HTTP_CLIENT</b> (default: first tool found in PATH)</p>
<p>One of &quot;aria2c&quot;, &quot;curl&quot;, or &quot;wget&quot; to use for downloading</p>
<p><b>RUBY_BUILD_ARIA2_OPTS</b></p>
<p>Additional options to pass to aria2c for downloading</p>
<p><b>RUBY_BUILD_CURL_OPTS</b></p>
<p>Additional options to pass to curl for downloading</p>
<p><b>RUBY_BUILD_WGET_OPTS</b></p>
<p>Additional options to pass to wget for downloading</p>
<p><b>RUBY_BUILD_MIRROR_URL</b> (default: a sponsored Amazon CloudFront mirror)</p>
<p>Custom mirror URL root to download packages from</p>
<p><b>RUBY_BUILD_MIRROR_PACKAGE_URL</b></p>
<p>Custom complete mirror URL</p>
<p><b>RUBY_BUILD_SKIP_MIRROR</b></p>
<p>Bypass the download mirror and fetch all package files from their original URLs</p>
<p><b>RUBY_BUILD_ROOT</b> (default: &quot;share/ruby-build&quot; within ruby-build install location)</p>
<p>Custom build definition directory</p>
<p><b>RUBY_BUILD_TARBALL_OVERRIDE</b></p>
<p>Override the URL to fetch the ruby tarball from, optionally followed by &quot;#&lt;checksum&gt;&quot;</p>
<p><b>RUBY_BUILD_DEFINITIONS</b></p>
<p>Paths to search for build definitions in addition to <i>RUBY_BUILD_ROOT</i></p>
<p><b>CC</b></p>
<p>Path to the C compiler</p>
<p><b>RUBY_CFLAGS</b></p>
<p>Additional CFLAGS options to use for Ruby compilation</p>
<p><b>CONFIGURE_OPTS</b></p>
<p>Additional &quot;./configure&quot; arguments</p>
<p><b>MAKE</b> (default: &quot;make&quot;)</p>
<p>Custom make command (e.g., &quot;gmake&quot;)</p>
<p><b>MAKE_OPTS</b>, <b>MAKEOPTS</b></p>
<p>Additional arguments for &quot;make&quot;</p>
<p><b>MAKE_INSTALL_OPTS</b></p>
<p>Additional arguments for &quot;make install&quot;</p>
<p><b>RUBY_CONFIGURE_OPTS</b></p>
<p>Additional &quot;./configure&quot; arguments that apply only to Ruby source</p>
<p><b>RUBY_MAKE_OPTS</b></p>
<p>Additional make arguments that apply only to Ruby source</p>
<p><b>RUBY_MAKE_INSTALL_OPTS</b></p>
<p>Additional &quot;make install&quot; arguments that apply only to Ruby source</p>
<p><b>NO_COLOR</b> (default: allow colors when connected to terminal)</p>
<p>Disable ANSI colors in output</p>
<p><b>CLICOLOR_FORCE</b></p>
<p>Use ANSI colors in output even when not connected to a terminal</p> <h2>NOTES</h2>
<p>•<i></i> &lt;https://github.com/rbenv/ruby-build#readme&gt;</p>

<p>•<i></i> &lt;https://github.com/rbenv/ruby-build/wiki&gt;</p>

<p>•<i></i> &lt;https://github.com/rbenv/ruby-build/discussions&gt;</p> <h2>AUTHOR</h2>
<p>Mislav Marohnić</p>
