---
title: "Test::Alien(3)"
name: "test-alien"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-alien/"
description: "Test::Alien – Testing tools for Alien modules"
---

<p>Test::Alien – Testing tools for Alien modules</p> <h2>VERSION</h2>
<p>version 2.84</p> <h2>SYNOPSIS</h2>
<p>Test commands that come with your Alien:</p><pre><code> use Test2::V0;
 use Test::Alien;
 use Alien::patch;
 
 alien_ok 'Alien::patch';
 run_ok([ 'patch', '--version' ])
   -&gt;success
   # we only accept the version written
   # by Larry ...
   -&gt;out_like(qr{Larry Wall});
 
 done_testing;</code></pre><p>Test that your library works with "XS":</p><pre><code> use Test2::V0;
 use Test::Alien;
 use Alien::Editline;
 
 alien_ok 'Alien::Editline';
 my $xs = do { local $/; &lt;DATA&gt; };
 xs_ok $xs, with_subtest {
   my($module) = @_;
   ok $module-&gt;version;
 };
 
 done_testing;
 
 __DATA__
 
 #include "EXTERN.h"
 #include "perl.h"
 #include "XSUB.h"
 #include &lt;editline/readline.h&gt;
 
 const char *
 version(const char *class)
 {
   return rl_library_version;
 }
 
 MODULE = TA_MODULE PACKAGE = TA_MODULE
 
 const char *version(class);
     const char *class;</code></pre><p>Test that your library works with FFI::Platypus:</p><pre><code> use Test2::V0;
 use Test::Alien;
 use Alien::LibYAML;
 
 alien_ok 'Alien::LibYAML';
 ffi_ok { symbols =&gt; ['yaml_get_version'] }, with_subtest {
   my($ffi) = @_;
   my $get_version = $ffi-&gt;function(yaml_get_version =&gt; ['int*','int*','int*'] =&gt; 'void');
   $get_version-&gt;call(\my $major, \my $minor, \my $patch);
   like $major, qr{[0-9]+};
   like $minor, qr{[0-9]+};
   like $patch, qr{[0-9]+};
 };
 
 done_testing;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides tools for testing Alien modules. It has hooks to work easily with Alien::Base based modules, but can also be used via the synthetic interface to test non Alien::Base based Alien modules. It has very modest prerequisites.</p>
<p>Prior to this module the best way to test a Alien module was via Test::CChecker. The main downside to that module is that it is heavily influenced by and uses ExtUtils::CChecker, which is a tool for checking at install time various things about your compiler. It was also written before Alien::Base became as stable as it is today. In particular, Test::CChecker does its testing by creating an executable and running it. Unfortunately Perl uses extensions by creating dynamic libraries and linking them into the Perl process, which is different in subtle and error prone ways. This module attempts to test the libraries in the way that they will actually be used, via either &quot;XS&quot; or FFI::Platypus. It also provides a mechanism for testing binaries that are provided by the various Alien modules (for example Alien::gmake and Alien::patch).</p>
<p>Alien modules can actually be usable without a compiler, or without FFI::Platypus (for example, if the library is provided by the system, and you are using FFI::Platypus, or if you are building from source and you are using &quot;XS&quot;), so tests with missing prerequisites are automatically skipped. For example, &quot;xs_ok&quot; will automatically skip itself if a compiler is not found, and &quot;ffi_ok&quot; will automatically skip itself if FFI::Platypus is not installed.</p> <h2>FUNCTIONS</h2> <h3>alien_ok</h3>
<pre> alien_ok $alien, $message;
 alien_ok $alien;
</pre>
<p>Load the given Alien instance or class. Checks that the instance or class conforms to the same interface as Alien::Base. Will be used by subsequent tests. The $alien module only needs to provide these methods in order to conform to the Alien::Base interface:</p>
<dl> 
<dt>cflags</dt> 
<dd>String containing the compiler flags</dd> 
<dt>libs</dt> 
<dd>String containing the linker and library flags</dd> 
<dt>dynamic_libs</dt> 
<dd>List of dynamic libraries. Returns empty list if the Alien module does not provide this.</dd> 
<dt>bin_dir</dt> 
<dd>Directory containing tool binaries. Returns empty list if the Alien module does not provide this.</dd>
</dl>
<p>If your Alien module does not conform to this interface then you can create a synthetic Alien module using the &quot;synthetic&quot; function.</p> <h3>synthetic</h3>
<pre> my $alien = synthetic \%config;
</pre>
<p>Create a synthetic Alien module which can be passed into &quot;alien_ok&quot;. &quot;\%config&quot; can contain these keys (all of which are optional):</p>
<dl> 
<dt>cflags</dt> 
<dd>String containing the compiler flags.</dd> 
<dt>cflags_static</dt> 
<dd>String containing the static compiler flags (optional).</dd> 
<dt>libs</dt> 
<dd>String containing the linker and library flags.</dd> 
<dt>libs_static</dt> 
<dd>String containing the static linker flags (optional).</dd> 
<dt>dynamic_libs</dt> 
<dd>List reference containing the dynamic libraries.</dd> 
<dt>bin_dir</dt> 
<dd>Tool binary directory.</dd> 
<dt>runtime_prop</dt> 
<dd>Runtime properties.</dd>
</dl>
<p>See Test::Alien::Synthetic for more details.</p> <h3>run_ok</h3>
<pre> my $run = run_ok $command;
 my $run = run_ok $command, $message;
</pre>
<p>Runs the given command, falling back on any &quot;Alien::Base#bin_dir&quot; methods provided by Alien modules specified with &quot;alien_ok&quot;.</p>
<p>$command can be either a string or an array reference.</p>
<p>Only fails if the command cannot be found, or if it is killed by a signal! Returns a Test::Alien::Run object, which you can use to test the exit status, output and standard error.</p>
<p>Always returns an instance of Test::Alien::Run, even if the command could not be found.</p> <h3>xs_ok</h3>
<pre> xs_ok $xs;
 xs_ok $xs, $message;
</pre>
<p>Compiles, links the given &quot;XS&quot; code and attaches to Perl.</p>
<p>If you use the special module name &quot;TA_MODULE&quot; in your &quot;XS&quot; code, it will be replaced by an automatically generated package name. This can be useful if you want to pass the same &quot;XS&quot; code to multiple calls to &quot;xs_ok&quot; without subsequent calls replacing previous ones.</p>
<p>$xs may be either a string containing the &quot;XS&quot; code, or a hash reference with these keys:</p>
<dl> 
<dt>xs</dt> 
<dd>The XS code. This is the only required element.</dd> 
<dt>pxs</dt> 
<dd>Extra ExtUtils::ParseXS arguments passed in as a hash reference.</dd> 
<dt>cbuilder_check</dt> 
<dd>The compile check that should be done prior to attempting to build. Should be one of &quot;have_compiler&quot; or &quot;have_cplusplus&quot;. Defaults to &quot;have_compiler&quot;.</dd> 
<dt>cbuilder_config</dt> 
<dd>Hash to override values normally provided by &quot;Config&quot;.</dd> 
<dt>cbuilder_compile</dt> 
<dd>Extra The ExtUtils::CBuilder arguments passed in as a hash reference.</dd> 
<dt>cbuilder_link</dt> 
<dd>Extra The ExtUtils::CBuilder arguments passed in as a hash reference.</dd> 
<dt>verbose</dt> 
<dd>Spew copious debug information via test note.</dd>
</dl>
<p>You can use the &quot;with_subtest&quot; keyword to conditionally run a subtest if the &quot;xs_ok&quot; call succeeds. If &quot;xs_ok&quot; does not work, then the subtest will automatically be skipped. Example:</p>

<pre> xs_ok $xs, with_subtest {
   # skipped if $xs fails for some reason
   my($module) = @_;
   is $module-&gt;foo, 1;
 };
</pre>
<p>The module name detected during the XS parsing phase will be passed in to the subtest. This is helpful when you are using a generated module name.</p>
<p>If you need to test XS C++ interfaces, see Test::Alien::CPP.</p>
<p>Caveats: &quot;xs_ok&quot; uses ExtUtils::ParseXS, which may call &quot;exit&quot; under certain error conditions. While this is not really good thing to happen in the middle of a test, it usually indicates a real failure condition, and it should return a failure condition so the test should still fail overall.</p>
<p>[version 2.53]</p>
<p>As of version 2.53, &quot;xs_ok&quot; will only remove temporary generated files if the test is successful by default. You can force either always or never removing the temporary generated files using the &quot;TEST_ALIEN_ALWAYS_KEEP&quot; environment variable (see &quot;ENVIRONMENT&quot; below).</p> <h3>ffi_ok</h3>
<pre> ffi_ok;
 ffi_ok \%opt;
 ffi_ok \%opt, $message;
</pre>
<p>Test that FFI::Platypus works.</p>
<p>&quot;\%opt&quot; is a hash reference with these keys (all optional):</p>
<dl> 
<dt>symbols</dt> 
<dd>List references of symbols that must be found for the test to succeed.</dd> 
<dt>ignore_not_found</dt> 
<dd>Ignores symbols that aren't found. This affects functions accessed via FFI::Platypus#attach and FFI::Platypus#function methods, and does not influence the &quot;symbols&quot; key above.</dd> 
<dt>lang</dt> 
<dd>Set the language. Used primarily for language specific native types.</dd> 
<dt>api</dt> 
<dd>Set the API. &quot;api = 1&quot; requires FFI::Platypus 0.99 or later. This option was added with Test::Alien version 1.90, so your use line should include this version as a safeguard to make sure it works:  <pre> use Test::Alien 1.90;
 ...
 ffi_ok ...;
    </pre> </dd>
</dl>
<p>As with &quot;xs_ok&quot; above, you can use the &quot;with_subtest&quot; keyword to specify a subtest to be run if &quot;ffi_ok&quot; succeeds (it will skip otherwise). The FFI::Platypus instance is passed into the subtest as the first argument. For example:</p>

<pre> ffi_ok with_subtest {
   my($ffi) = @_;
   is $ffi-&gt;function(foo =&gt; [] =&gt; 'void')-&gt;call, 42;
 };
</pre> <h3>helper_ok</h3>
<pre> helper_ok $name;
 helper_ok $name, $message;
</pre>
<p>Tests that the given helper has been defined.</p> <h3>plugin_ok</h3>
<p>[version 2.52]</p>

<pre> plugin_ok $plugin_name, $message;
 plugin_ok [$plugin_name, @args], $message;
</pre>
<p>This applies an Alien::Build::Plugin to the interpolator used by &quot;helper_ok&quot;, &quot;interpolate_template_is&quot; and &quot;interpolate_run_ok&quot; so that you can test with any helpers that plugin provides. Useful, for example for getting &quot;%{configure}&quot; from Alien::Build::Plugin::Build::Autoconf.</p> <h3>interpolate_template_is</h3>
<pre> interpolate_template_is $template, $string;
 interpolate_template_is $template, $string, $message;
 interpolate_template_is $template, $regex;
 interpolate_template_is $template, $regex, $message;
</pre>
<p>Tests that the given template when evaluated with the appropriate helpers will match either the given string or regular expression.</p> <h3>interpolate_run_ok</h3>
<p>[version 2.52]</p>

<pre> my $run = interpolate_run_ok $command;
 my $run = interpolate_run_ok $command, $message;
</pre>
<p>This is the same as &quot;run_ok&quot; except it runs the command through the interpolator first.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>&quot;TEST_ALIEN_ALWAYS_KEEP&quot;</dt> 
<dd>If this is defined then it will override the built in logic that decides if the temporary files generated by &quot;xs_ok&quot; should be kept when the test file terminates. If set to true the generated files will always be kept. If set to false, then they will always be removed.</dd> 
<dt>&quot;TEST_ALIEN_ALIENS_MISSING&quot;</dt> 
<dd>By default, this module will warn you if some tools are used without first invoking &quot;alien_ok&quot;. This is usually a mistake, but if you really do want to use one of these tools with no aliens loaded, you can set this environment variable to false.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>Alien</dt> 
 
<dt>Alien::Base</dt> 
 
<dt>Alien::Build</dt> 
 
<dt>alienfile</dt> 
 
<dt>Test2</dt> 
 
<dt>Test::Alien::Run</dt> 
 
<dt>Test::Alien::CanCompile</dt> 
 
<dt>Test::Alien::CanPlatypus</dt> 
 
<dt>Test::Alien::Synthetic</dt> 
 
<dt>Test::Alien::CPP</dt> 

</dl> <h2>AUTHOR</h2>
<p>Author: Graham Ollis &lt;plicease@cpan.org&gt;</p>
<p>Contributors:</p>
<p>Diab Jerius (DJERIUS)</p>
<p>Roy Storey (KIWIROY)</p>
<p>Ilya Pavlov</p>
<p>David Mertens (run4flat)</p>
<p>Mark Nunberg (mordy, mnunberg)</p>
<p>Christian Walde (Mithaldu)</p>
<p>Brian Wightman (MidLifeXis)</p>
<p>Zaki Mughal (zmughal)</p>
<p>mohawk (mohawk2, ETJ)</p>
<p>Vikas N Kumar (vikasnkumar)</p>
<p>Flavio Poletti (polettix)</p>
<p>Salvador Fandiño (salva)</p>
<p>Gianni Ceccarelli (dakkar)</p>
<p>Pavel Shaydo (zwon, trinitum)</p>
<p>Kang-min Liu (劉康民, gugod)</p>
<p>Nicholas Shipp (nshp)</p>
<p>Juan Julián Merelo Guervós (JJ)</p>
<p>Joel Berger (JBERGER)</p>
<p>Petr Písař (ppisar)</p>
<p>Lance Wicks (LANCEW)</p>
<p>Ahmad Fatoum (a3f, ATHREEF)</p>
<p>José Joaquín Atria (JJATRIA)</p>
<p>Duke Leto (LETO)</p>
<p>Shoichi Kaji (SKAJI)</p>
<p>Shawn Laffan (SLAFFAN)</p>
<p>Paul Evans (leonerd, PEVANS)</p>
<p>Håkon Hægland (hakonhagland, HAKONH)</p>
<p>nick nauwelaerts (INPHOBIA)</p>
<p>Florian Weimer</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011-2022 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
