---
title: "App::Packager(3)"
name: "app-packager"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-packager/"
description: "App::Packager – Abstraction for Packagers"
---

<p>App::Packager – Abstraction for Packagers</p> <h2>SYNOPSIS</h2>
<p>App::Packager provides an abstract interface to a number of common packagers, trying to catch as much common behaviour as possible.</p><p>The main purpose is to have uniform access to application specific resources.</p><p>Supported packagers are PAR::Packer, Cava::Packager and unpackaged. In the latter case, resources are looked up in @PATH, and the name of the application package must be passed to the first "use" of App::Packager.</p><p>For example:</p><pre><code>    use App::Packager qw(:name My::App);
    print "My packager is: ", App::Packager::Packager(), "\n";
    print getresource("README.txt");</code></pre><h2>EXPORT</h2>
<p>By default, function &quot;getresource&quot; is exported. It can be exported under a different name by providing an alternative name as follows:</p>

<pre>    use App::Packager( ':rsc' =&gt; '...alternative name...' );
</pre> <h2>FUNCTIONS</h2> <h3>App::Packager::Packager</h3>
<p>Returns the name of the actual packager, or &quot;App Packager&quot; if unpackaged.</p> <h3>App::Packager::Version</h3>
<p>Returns the version of the packager.</p> <h3>App::Packager::IsPackaged</h3>
<p>Returns true if the application was packaged.</p>
<p>Note that it is usually easier, and safer, to use $App::Packager::PACKAGED for testing since that will work even if App::Packager is not available.</p> <h2>App::Packager::GetResourcePath</h2>
<p>Returns the path name of the application resources directory.</p> <h2>App::Packager::GetResource($rsc)</h2>
<p>Returns the file name of the application resource.</p> <h2>App::Packager::GetUserFile($rsc)</h2>
<p>Returns the file name of the user specific resource.</p> <h2>AUTHOR</h2>
<p>Johan Vromans, &quot;&lt;JV at CPAN dot org&gt;&quot;</p> <h2>SUPPORT</h2>
<p>Development of this module takes place on GitHub: &lt;https://github.com/sciurius/perl-App-Packager&gt;.</p>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc App::Packager
</pre>
<p>Please report any bugs or feature requests using the issue tracker on GitHub.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>This module was inspired by Mark Dootson's Cava packager.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2017,2018 Johan Vromans, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 253:</dt> 
<dd>=back without =over</dd>
</dl>
