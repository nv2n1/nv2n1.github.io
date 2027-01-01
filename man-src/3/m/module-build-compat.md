---
title: "Module::Build::Compat(3)"
name: "module-build-compat"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-build-compat/"
description: "Module::Build::Compat – Compatibility with ExtUtils::MakeMaker"
---

<p>Module::Build::Compat – Compatibility with ExtUtils::MakeMaker</p> <h2>SYNOPSIS</h2>
<pre><code>  # In a Build.PL :
  use Module::Build;
  my $build = Module::Build-&gt;new
    ( module_name =&gt; 'Foo::Bar',
      license     =&gt; 'perl',
      create_makefile_pl =&gt; 'traditional' );
  ...</code></pre><h2>DESCRIPTION</h2>
<p>Because &quot;ExtUtils::MakeMaker&quot; has been the standard way to distribute modules for a long time, many tools (CPAN.pm, or your system administrator) may expect to find a working <i>Makefile.PL</i> in every distribution they download from CPAN. If you want to throw them a bone, you can use &quot;Module::Build::Compat&quot; to automatically generate a <i>Makefile.PL</i> for you, in one of several different styles.</p>
<p>&quot;Module::Build::Compat&quot; also provides some code that helps out the <i>Makefile.PL</i> at runtime.</p> <h2>WARNING</h2>
<p>Note that &quot;Module::Build::Compat&quot; more often causes installation issues than solves them, and each of the three <i>Makefile.PL</i> generation styles has unique compatibility or functionality issues that are unlikely to be fixed. Thus, the use of this module and &quot;create_makefile_pl&quot; is discouraged.</p> <h2>METHODS</h2>
<dl> 
<dt>create_makefile_pl($style, $build)</dt> 
<dd>Creates a <i>Makefile.PL</i> in the current directory in one of several styles, based on the supplied &quot;Module::Build&quot; object $build. This is typically controlled by passing the desired style as the &quot;create_makefile_pl&quot; parameter to &quot;Module::Build&quot;'s new() method; the <i>Makefile.PL</i> will then be automatically created during the &quot;distdir&quot; action. <p>The currently supported styles are:</p> </dd>
</dl> <dl> 
<dt>traditional</dt> 
<dd>A <i>Makefile.PL</i> will be created in the &quot;traditional&quot; style, i.e. it will use &quot;ExtUtils::MakeMaker&quot; and won't rely on &quot;Module::Build&quot; at all. In order to create the <i>Makefile.PL</i>, we'll include the &quot;requires&quot; and &quot;build_requires&quot; dependencies as the &quot;PREREQ_PM&quot; parameter. <p>You don't want to use this style if during the &quot;perl Build.PL&quot; stage you ask the user questions, or do some auto-sensing about the user's environment, or if you subclass &quot;Module::Build&quot; to do some customization, because the vanilla <i>Makefile.PL</i> won't do any of that. Many standard &quot;Module::Build&quot; features such as &quot;test_requires&quot; are also not supported.</p> </dd> 
<dt>small</dt> 
<dd>A small <i>Makefile.PL</i> will be created that passes all functionality through to the <i>Build.PL</i> script in the same directory. The user must already have &quot;Module::Build&quot; installed in order to use this, or else they'll get a module-not-found error. <p>This style attempts (with varying success) to translate the <i>Makefile.PL</i> protocol to <i>Build.PL</i>, and is unnecessary on any modern toolchain that recognizes &quot;configure_requires&quot; metadata described below, as <i>Build.PL</i> will be run by default in this case. See &lt;https://rt.cpan.org/Public/Bug/Display.html?id=75936&gt; for an example of the issues it may cause.</p> </dd> 
<dt>passthrough (DEPRECATED)</dt> 
<dd>This is just like the &quot;small&quot; option above, but if &quot;Module::Build&quot; is not already installed on the user's system, the script will offer to use &quot;CPAN.pm&quot; to download it and install it before continuing with the build. <p>This option has been deprecated and may be removed in a future version of Module::Build. Modern CPAN.pm and CPANPLUS will recognize the &quot;configure_requires&quot; metadata property and install Module::Build before running Build.PL if Module::Build is listed and Module::Build now adds itself to configure_requires by default.</p> <p>Perl 5.10.1 includes &quot;configure_requires&quot; support. In the future, when &quot;configure_requires&quot; support is deemed sufficiently widespread, the &quot;passthrough&quot; style will be removed.</p> </dd>
</dl> 
<dl> 
<dt>run_build_pl(args =&gt; \@ARGV)</dt> 
<dd>This method runs the <i>Build.PL</i> script, passing it any arguments the user may have supplied to the &quot;perl Makefile.PL&quot; command. Because &quot;ExtUtils::MakeMaker&quot; and &quot;Module::Build&quot; accept different arguments, this method also performs some translation between the two. <p>run_build_pl() accepts the following named parameters:</p> </dd>
</dl> <dl> 
<dt>args</dt> 
<dd>The &quot;args&quot; parameter specifies the parameters that would usually appear on the command line of the &quot;perl Makefile.PL&quot; command - typically you'll just pass a reference to @ARGV.</dd> 
<dt>script</dt> 
<dd>This is the filename of the script to run - it defaults to &quot;Build.PL&quot;.</dd>
</dl> 
<dl> 
<dt><b>write_makefile()</b></dt> 
<dd>This method writes a 'dummy' <i>Makefile</i> that will pass all commands through to the corresponding &quot;Module::Build&quot; actions. <p>write_makefile() accepts the following named parameters:</p> </dd>
</dl> <dl> 
<dt>makefile</dt> 
<dd>The name of the file to write - defaults to the string &quot;Makefile&quot;.</dd>
</dl>  <h2>SCENARIOS</h2>
<p>So, some common scenarios are:</p>
<dl> 
<dt>1.</dt> 
<dd>Just include a <i>Build.PL</i> script (without a <i>Makefile.PL</i> script), and give installation directions in a <i>README</i> or <i>INSTALL</i> document explaining how to install the module. In particular, explain that the user must install &quot;Module::Build&quot; before installing your module. <p>Note that if you do this, you may make things easier for yourself, but harder for people with older versions of CPAN or CPANPLUS on their system, because those tools generally only understand the <i>Makefile.PL</i>/&quot;ExtUtils::MakeMaker&quot; way of doing things.</p> </dd> 
<dt>2.</dt> 
<dd>Include a <i>Build.PL</i> script and a &quot;traditional&quot; <i>Makefile.PL</i>, created either manually or with create_makefile_pl(). Users won't ever have to install &quot;Module::Build&quot; if they use the <i>Makefile.PL</i>, but they won't get to take advantage of &quot;Module::Build&quot;'s extra features either. <p>For good measure, of course, test both the <i>Makefile.PL</i> and the <i>Build.PL</i> before shipping.</p> </dd> 
<dt>3.</dt> 
<dd>Include a <i>Build.PL</i> script and a &quot;pass-through&quot; <i>Makefile.PL</i> built using &quot;Module::Build::Compat&quot;. This will mean that people can continue to use the &quot;old&quot; installation commands, and they may never notice that it's actually doing something else behind the scenes. It will also mean that your installation process is compatible with older versions of tools like CPAN and CPANPLUS.</dd>
</dl> <h2>AUTHOR</h2>
<p>Ken Williams &lt;kwilliams@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001-2006 Ken Williams. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Module::Build(3), ExtUtils::MakeMaker(3)</p>
