---
title: "Dist::Zilla::Config::Slicer(3)"
name: "dist-zilla-config-slicer"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-config-slicer/"
description: "Dist::Zilla::Config::Slicer – Config::MVP::Slicer customized for Dist::Zilla"
---

<p>Dist::Zilla::Config::Slicer – Config::MVP::Slicer customized for Dist::Zilla</p> <h2>VERSION</h2>
<p>version 0.202</p> <h2>SYNOPSIS</h2>
<pre><code>  my $slicer = Dist::Zilla::Config::Slicer-&gt;new({
    config =&gt; $section-&gt;{payload},
  });
  $slicer-&gt;merge($plugin);</code></pre><h2>DESCRIPTION</h2>
<p>This is a subclass of Config::MVP::Slicer that overrides the default match_package to expand packages according to Dist::Zilla's rules.</p> <h2>SEE ALSO</h2>
<ul> <li>Config::MVP::Slicer</li> <li>Dist::Zilla::Role::PluginBundle::Config::Slicer <p>A role to consume in your own &quot;PluginBundle&quot; to automatically enable config slicing.</p> </li> <li>Dist::Zilla::PluginBundle::ConfigSlicer <p>A &quot;PluginBundle&quot; that combines @Filter with Dist::Zilla::Role::PluginBundle::Config::Slicer so you can override the configuration for a bundle that doesn't have config slicing built in.</p> </li>
</ul> <h2>SUPPORT</h2> <h3>Perldoc</h3>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>  perldoc Dist::Zilla::Config::Slicer
</pre> <h3>Websites</h3>
<p>The following websites have more information about this module, and may be of help to you. As always, in addition to those websites please use your favorite search engine to discover more resources.</p>
<dl> 
<dt>•</dt> 
<dd>MetaCPAN <p>A modern, open-source CPAN search engine, useful to view POD in HTML format.</p> <p>&lt;http://metacpan.org/release/Dist-Zilla-Config-Slicer&gt;</p> </dd>
</dl> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests by email to &quot;bug-dist-zilla-config-slicer at rt.cpan.org&quot;, or through the web interface at &lt;https://rt.cpan.org/Public/Bug/Report.html?Queue=Dist-Zilla-Config-Slicer&gt;. You will be automatically notified of any progress on the request by the system.</p> <h3>Source Code</h3>
<p>&lt;https://github.com/rwstauner/Dist-Zilla-Config-Slicer&gt;</p>

<pre>  git clone https://github.com/rwstauner/Dist-Zilla-Config-Slicer.git
</pre> <h2>AUTHOR</h2>
<p>Randy Stauner &lt;rwstauner@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Randy Stauner.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
