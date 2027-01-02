---
title: "Test::MockFile::Plugin(3)"
name: "test-mockfile-plugin"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-mockfile-plugin/"
description: "Test::MockFile::Plugin – Plugin base class"
---

<p>Test::MockFile::Plugin – Plugin base class</p> <h2>SYNOPSIS</h2>
<pre><code>  package Test::MockFile::Plugin::YourCustomPlugin;
  use base 'Test::MockFile::Plugin';
  sub register {
    my ( $self ) = @_;
    # Code to setup your plugin here
    ...
  }</code></pre><h2>DESCRIPTION</h2>
<p>Test::MockFile::Plugin is an abstract base class for Test::MockFile plugins.</p> <h2>METHODS</h2> <h3>new( %opts )</h3>
<p>Constructor provided to all Plugin packages so they have a location to store their internal data.</p> <h3>register</h3>
<pre>  $plugin-&gt;register();
</pre>
<p>This method will be called by Test::MockFile::Plugins on imports.</p> <h2>SEE ALSO</h2>
<p>Test::MockFile</p>
