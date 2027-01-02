---
title: "bundle-platform(1)"
name: "bundle-platform"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bundle-platform/"
description: "bundle-platform – Displays platform compatibility information"
---

<p><b>bundle-platform</b> - Displays platform compatibility information</p> <h2>SYNOPSIS</h2>
<pre><code>bundle platform [--ruby]</code></pre><h2>DESCRIPTION</h2>
<p><b>platform</b> displays information from your Gemfile, Gemfile.lock, and Ruby VM about your platform.</p>
<p>For instance, using this Gemfile(5):</p>
<dl> 
 
<dd> <pre>source &quot;https://rubygems.org&quot;
ruby &quot;3.1.2&quot;
gem &quot;rack&quot;</pre> </dd> 
 

</dl>
<p>If you run <b>bundle platform</b> on Ruby 3.1.2, it displays the following output:</p>
<dl> 
 
<dd> <pre>Your platform is: x86_64-linux
Your app has gems that work on these platforms:
* arm64-darwin-21
* ruby
* x64-mingw-ucrt
* x86_64-linux
Your Gemfile specifies a Ruby version requirement:
* ruby 3.1.2
Your current platform satisfies the Ruby version requirement.</pre> </dd> 
 

</dl>
<p><b>platform</b> lists all the platforms in your <b>Gemfile.lock</b> as well as the <b>ruby</b> directive if applicable from your Gemfile(5). It also lets you know if the <b>ruby</b> directive requirement has been met. If <b>ruby</b> directive doesn't match the running Ruby VM, it tells you what part does not.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--ruby</b></dt> 
<dd>It will display the ruby directive information, so you don't have to parse it from the Gemfile(5).</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>bundle-lock(1) <i>bundle-lock.1.html</i></dd>
</dl>
