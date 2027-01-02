---
title: "Wx::build::MakeMaker(3)"
name: "wx-build-makemaker"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wx-build-makemaker/"
description: "Wx::build::MakeMaker – ExtUtils::MakeMaker specialisation for wxPerl modules"
---

<p>Wx::build::MakeMaker – ExtUtils::MakeMaker specialisation for wxPerl modules</p> <h2>SYNOPSIS</h2>
<pre><code>use Wx::build::MakeMaker;
wxWriteMakefile( NAME =&gt; 'My::Module',
VERSION_FROM =&gt; 'Module.pm' );</code></pre><h2>FUNCTIONS</h2> <h3>wxWriteMakefile</h3>
<pre>  wxWriteMakefile( arameter =&gt; value, ... );
</pre>
<p>This functions is meant to be used exactly as ExtUtils::MakeMaker::WriteMakefile (see). It accepts all WriteMakefile's parameters, plus:</p>
<ul> <li>WX_CORE_LIB  <pre>  WX_CORE_LIB =&gt; 'xrc core base'
    </pre> <p>link libraries from wxWidgets' core or contrib directory. If not spedified, defaults to 'html core net base' for compatibility.</p> </li> <li>WX_LIB  <pre>  WX_LIB =&gt; '-lxrc'
    </pre> <p>Link additional libraries from wxWidgets' contrib directory.</p> </li> <li>REQUIRE_WX  <pre>  REQUIRE_WX =&gt; 2.003002  # wxWidgets 2.3.2
    </pre> <p>Do not build this module if wxWidgets' version is lower than the version specified.</p> </li> <li>NO_WX_PLATFORMS  <pre>  NO_WX_PLATFORMS =&gt; [ 'x11', 'msw' ]
    </pre> <p>Do not build this module on the specified platform(s).</p> </li> <li>ON_WX_PLATFORMs  <pre>  ON_WX_PLATFORMS =&gt; [ 'gtk' ]
    </pre> <p>only build this module on the specified platform(s).</p> </li>
</ul> <h2>PRIVATE FUNCTIONS</h2>
<p>These functions are here for reference, do not use them.</p> <h3>is_core</h3>
<pre>  if( is_core ) { ... }
</pre>
<p>True if it is building the wxPerl core (Wx.dll), false otherwise.</p> <h3>is_wxPerl_tree</h3>
<pre>  if( is_wxPerl_tree ) { ... }
</pre>
<p>True if it is building any part of wxPerl, false otherwise.</p> <h3>set_hook_package</h3>
<pre>  Wx::build::MakeMaker::set_hook_package( 'package_name' );
</pre>
<p>Package to be hooked into the MakeMaker inheritance chain.</p> <h2>METHODS</h2> <h3>get_api_directory</h3>
<pre>  my $dir = $cfg-&gt;get_api_directory;
</pre> <h3>get_arch_directory</h3>
<pre>  my $dir = $cfg-&gt;get_arch_directory;
</pre>
