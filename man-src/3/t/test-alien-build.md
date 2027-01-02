---
title: "Test::Alien::Build(3)"
name: "test-alien-build"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-alien-build/"
description: "Test::Alien::Build – Tools for testing Alien::Build + alienfile"
---

<p>Test::Alien::Build – Tools for testing Alien::Build + alienfile</p> <h2>VERSION</h2>
<p>version 2.84</p> <h2>SYNOPSIS</h2>
<pre><code> use Test2::V0;
 use Test::Alien::Build;
 
 # returns an instance of Alien::Build.
 my $build = alienfile_ok q{
   use alienfile;
 
   plugin 'My::Plugin' =&gt; (
     foo =&gt; 1,
     bar =&gt; 'string',
     ...
   );
 };
 
 alien_build_ok 'builds okay.';
 
 done_testing;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides some tools for testing Alien::Build and alienfile. Outside of Alien::Build core development, It is probably most useful for Alien::Build::Plugin developers.</p>
<p>This module also unsets a number of Alien::Build specific environment variables, in order to make tests reproducible even when overrides are set in different environments. So if you want to test those variables in various states you should explicitly set them in your test script. These variables are unset if they defined: &quot;ALIEN_BUILD_PRELOAD&quot; &quot;ALIEN_BUILD_POSTLOAD&quot; &quot;ALIEN_INSTALL_TYPE&quot;.</p> <h2>FUNCTIONS</h2> <h3>alienfile</h3>
<pre> my $build = alienfile;
 my $build = alienfile q{ use alienfile ... };
 my $build = alienfile filename =&gt; 'alienfile';
</pre>
<p>Create a Alien::Build instance from the given alienfile. The first two forms are abbreviations.</p>

<pre> my $build = alienfile;
 # is the same as
 my $build = alienfile filename =&gt; 'alienfile';
</pre>
<p>and</p>

<pre> my $build = alienfile q{ use alienfile ... };
 # is the same as
 my $build = alienfile source =&gt; q{ use alienfile ... };
</pre>
<p>Except for the second abbreviated form sets the line number before feeding the source into Alien::Build so that you will get diagnostics with the correct line numbers.</p>
<dl> 
<dt>source</dt> 
<dd>The source for the alienfile as a string. You must specify one of &quot;source&quot; or &quot;filename&quot;.</dd> 
<dt>filename</dt> 
<dd>The filename for the alienfile. You must specify one of &quot;source&quot; or &quot;filename&quot;.</dd> 
<dt>root</dt> 
<dd>The build root.</dd> 
<dt>stage</dt> 
<dd>The staging area for the build.</dd> 
<dt>prefix</dt> 
<dd>The install prefix for the build.</dd>
</dl> <h3>alienfile_ok</h3>
<pre> my $build = alienfile_ok;
 my $build = alienfile_ok q{ use alienfile ... };
 my $build = alienfile_ok filename =&gt; 'alienfile';
 my $build = alienfile_ok $build;
</pre>
<p>Same as &quot;alienfile&quot; above, except that it runs as a test, and will not throw an exception on failure (it will return undef instead).</p>
<p>[version 1.49]</p>
<p>As of version 1.49 you can also pass in an already formed instance of Alien::Build. This allows you to do something like this:</p>

<pre> subtest 'a subtest' =&gt; sub {
   my $build = alienfile q{ use alienfile; ... };
   alienfile_skip_if_missing_prereqs; # skip if alienfile prereqs are missing
   alienfile_ok $build;  # delayed pass/fail for the compile of alienfile
 };
</pre> <h3>alienfile_skip_if_missing_prereqs</h3>
<pre> alienfile_skip_if_missing_prereqs;
 alienfile_skip_if_missing_prereqs $phase;
</pre>
<p>Skips the test or subtest if the prereqs for the alienfile are missing. If $phase is not given, then either &quot;share&quot; or &quot;system&quot; will be detected.</p> <h3>alien_install_type_is</h3>
<pre> alien_install_type_is $type;
 alien_install_type_is $type, $name;
</pre>
<p>Simple test to see if the install type is what you expect. $type should be one of &quot;system&quot; or &quot;share&quot;.</p> <h3>alien_download_ok</h3>
<pre> my $file = alien_download_ok;
 my $file = alien_download_ok $name;
</pre>
<p>Makes a download attempt and test that a file or directory results. Returns the file or directory if successful. Returns &quot;undef&quot; otherwise.</p> <h3>alien_extract_ok</h3>
<pre> my $dir = alien_extract_ok;
 my $dir = alien_extract_ok $archive;
 my $dir = alien_extract_ok $archive, $name;
 my $dir = alien_extract_ok undef, $name;
</pre>
<p>Makes an extraction attempt and test that a directory results. Returns the directory if successful. Returns &quot;undef&quot; otherwise.</p> <h3>alien_build_ok</h3>
<pre> my $alien = alien_build_ok;
 my $alien = alien_build_ok $name;
 my $alien = alien_build_ok { class =&gt; $class };
 my $alien = alien_build_ok { class =&gt; $class }, $name;
</pre>
<p>Runs the download and build stages. Passes if the build succeeds. Returns an instance of Alien::Base which can be passed into &quot;alien_ok&quot; from Test::Alien. Returns &quot;undef&quot; if the test fails.</p>
<p>Options</p>
<dl> 
<dt>class</dt> 
<dd>The base class to use for your alien. This is Alien::Base by default. Should be a subclass of Alien::Base, or at least adhere to its API.</dd>
</dl> <h3>alien_build_clean</h3>
<pre> alien_build_clean;
</pre>
<p>Removes all files with the current build, except for the runtime prefix. This helps test that the final install won't depend on the build files.</p> <h3>alien_clean_install</h3>
<pre> alien_clean_install;
</pre>
<p>Runs &quot;$build-&gt;clean_install&quot;, and verifies it did not crash.</p> <h3>alien_checkpoint_ok</h3>
<pre> alien_checkpoint_ok;
 alien_checkpoint_ok $test_name;
</pre>
<p>Test the checkpoint of a build.</p> <h3>alien_resume_ok</h3>
<pre> alien_resume_ok;
 alien_resume_ok $test_name;
</pre>
<p>Test a resume a checkpointed build.</p> <h3>alien_rc</h3>
<pre> alien_rc $code;
</pre>
<p>Creates &quot;rc.pl&quot; file in a temp directory and sets ALIEN_BUILD_RC. Useful for testing plugins that should be called from &quot;~/.alienbuild/rc.pl&quot;. Note that because of the nature of how the &quot;~/.alienbuild/rc.pl&quot; file works, you can only use this once!</p> <h3>alien_subtest</h3>
<pre> alien_subtest $test_name =&gt; sub {
   ...
 };
</pre>
<p>Clear the build object and clear the build object before and after the subtest.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Alien</dt> 
 
<dt>alienfile</dt> 
 
<dt>Alien::Build</dt> 
 
<dt>Test::Alien</dt> 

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
