---
title: "Test::MockFile::Plugins(3)"
name: "test-mockfile-plugins"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-mockfile-plugins/"
description: "Test::MockFile::Plugins – Plugin loader"
---

<p>Test::MockFile::Plugins – Plugin loader</p> <h2>SYNOPSIS</h2>
<pre><code>  use Test::MockFile::Plugins;
  unshift @Test::MockFile::Plugins::NAMESPACES, q[Your::NameSpace];
  Test::MockFile::Plugins::load_plugins( 'YourPlugin' );</code></pre><h2>DESCRIPTION</h2>
<p>Test::MockFile::Plugins is responsible for loading plugins.</p>
<p>BETA WARNING: This is a preliminary plugins implementation. It might change in the future.</p> <h2>METHODS</h2> <h3>load_plugin( $plugin_name )</h3>
<pre>  Test::MockFile::Plugins::load_plugin( 'YourPlugin' );
</pre> <h2>SEE ALSO</h2>
<p>Test::MockFile, Test::MockFile::Plugin</p>
