---
title: "Dist::Zilla::Plugin::Run(3)"
name: "dist-zilla-plugin-run"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-run/"
description: "Dist::Zilla::Plugin::Run – Run external commands and code at specific phases of Dist::Zilla"
---

<p>Dist::Zilla::Plugin::Run – Run external commands and code at specific phases of Dist::Zilla</p> <h2>VERSION</h2>
<p>version 0.050</p> <h2>SYNOPSIS</h2>
<pre><code>  [Run::AfterBuild]
  run = script/do_this.pl --dir %d --version %v
  run = script/do_that.pl
  eval = unlink scratch.dat
  [Run::BeforeBuild]
  fatal_errors = 0
  run = script/do_this.pl --version %v
  run = script/do_that_crashy_thing.pl
  eval = if ($ENV{SOMETHING}) {
  eval =   $_[0]-&gt;log('some message')
  eval = }
  [Run::BeforeArchive]
  run = script/myapp_before1.pl %d %v
  run = script/myapp_before2.pl %n %v
  run_no_trial = script/no_execution_on_trial.pl %n %v
  [Run::BeforeRelease]
  run = script/myapp_before1.pl %a
  run = script/myapp_before2.pl %n %v
  run_no_trial = script/no_execution_on_trial.pl %n %v
  [Run::Release]
  run = script/myapp_deploy1.pl %a
  run = deployer.pl --dir %d --tgz %a --name %n --version %v
  run_no_trial = script/no_execution_on_trial.pl --dir %d --tgz %a --name %n --version %v
  [Run::AfterRelease]
  run = script/myapp_after.pl --archive %a --dir %d --version %v
  ; %p can be used as the path separator if you have contributors on a different OS
  run = script%pmyapp_after.pl --archive %a --dir %d --version %v
  [Run::AfterRelease / MyAppAfter]
  run = script/myapp_after.pl --archive %a --dir %d --version %v
  [Run::Test]
  run = script/tester.pl --name %n --version %v some_file.ext
  run_if_release = ./Build install
  run_if_release = make install
  [Run::AfterMint]
  run = some command %d
  eval = unlink scratch.dat
  eval = print "I just minted %n for you. Have a nice day!\n";</code></pre><h2>DESCRIPTION</h2>
<p>Run arbitrary commands and code at various Dist::Zilla phases.</p> <h2>PARAMETERS</h2> <h3>run</h3>
<p>Run the specific command at the specific Dist::Zilla phase given by the plugin. For example, &quot;[Run::Release]&quot; runs during the release phase.</p> <h3>run_if_trial</h3>
<p>Only run the given command if this is a <i>trial</i> build or release.</p> <h3>run_no_trial</h3>
<p>Only run the given command if this isn't a <i>trial</i> build or release.</p> <h3>run_if_release</h3>
<p>Only run the given command if this is a release.</p> <h3>run_no_release</h3>
<p>Only run a given command if this isn't a release.</p> <h3>eval</h3>
<p>Treats the input as a list of lines of Perl code; the code is evaluated at the specific Dist::Zilla phase given by the plugin. The code is executed in its own &quot;eval&quot; scope, within a subroutine body; @_ contains the instance of the plugin executing the code. (Remember that &quot;shift&quot; in an &quot;eval&quot; actually operates on @ARGV, not @_, so to access the plugin instance, use $_[0].)</p> <h3>censor_commands</h3>
<p>Normally, &quot;run*&quot; commands are included in distribution metadata when used with the [MetaConfig] plugin. To bypass this, set &quot;censor_commands = 1&quot;. Additionally, this command is set to true automatically when a URL with embedded password is present.</p>
<p>Defaults to false.</p> <h3>fatal_errors</h3>
<p>When true, if the &quot;run&quot; command returns a non-zero exit status or the &quot;eval&quot; command dies, the build will fail. Defaults to true.</p> <h3>quiet</h3>
<p>When true, diagnostic messages are not printed (except in &quot;--verbose&quot; mode).</p>
<p>Defaults to false.</p> <h2>EXECUTION ORDER</h2>
<p>All commands for a given option name are executed together, in the order in which they are documented above. Within commands of the same option name, order is preserved (from the order provided in <i>dist.ini</i>).</p> <h2>ENVIRONMENT</h2>
<p>For executed commands, &quot;open3&quot; in IPC::Open3 is used -- there is no subshell. Consequently environment variables may or may not be available depending on the individual architecture used. For Perl strings that are evaluated, they are done in the dzil process, so all current global variables and other state is available for use.</p>
<p>The current working directory is undefined, and may vary depending on the version of Dist::Zilla being used. If the state of the filesystem is important, explicitly change directories first, or base your relative paths off of the build root (available as %d, see below).</p> <h2>CONVERSIONS</h2>
<p>The following conversions/format specifiers are defined for passing as arguments to the specified commands and eval strings (though not all values are available at all phases).</p>
<ul> <li>%a the archive of the release (only available to all *Release phases), as documented to be passed to BeforeRelease, Release, AfterRelease plugins</li> <li>%o the directory in which the distribution source originated</li> <li>%d the directory in which the distribution was built (or minted) (not available in &quot;BeforeBuild&quot;)</li> <li>%n the distribution name</li> <li>%p path separator ('/' on Unix, '\\' on Win32... useful for cross-platform <i>dist.ini</i> files)</li> <li>%v the distribution version, if available (depending on the phase, the &quot;VersionProvider&quot; plugin may not be able to return a version)</li> <li>%t &quot;-TRIAL&quot; if the release is a trial release, otherwise the empty string</li> <li>%x full path to the current perl interpreter (like $^X but from Config)</li>
</ul>
<p>Additionally %s is retained for backward compatibility (for those plugins that existed when it was documented). Each occurrence is replaced by a different value (like the regular &quot;sprintf&quot; function). Individual plugins define their own values for the positional replacement of %s.</p>
<p><b>NOTE</b>: when using filenames (e.g. %d, %n and %x), be mindful that these paths could contain special characters or whitespace, so if they are to be used in a shell command, take care to use quotes or escapes!</p> <h2>DANGER! SECURITY RISK!</h2>
<p>The very nature of these plugins is to execute code. Be mindful that your code may run on someone else's machine and don't be a jerk!</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Dist-Zilla-Plugin-Run&gt; (or bug-Dist-Zilla-Plugin-Run@rt.cpan.org &lt;mailto:bug-Dist-Zilla-Plugin-Run@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://dzil.org/#mailing-list&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#distzilla&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#distzilla&gt;.</p> <h2>AUTHOR</h2>
<p>Torsten Raudssus &lt;torsten@raudss.us&gt; &lt;https://raudss.us/&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Randy Stauner &lt;rwstauner@cpan.org&gt;</li> <li>Nickolay Platonov &lt;nplatonov@cpan.org&gt;</li> <li>Olivier Mengué &lt;dolmen@cpan.org&gt;</li> <li>Al Newkirk &lt;github@alnewkirk.com&gt;</li> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>Graham Ollis &lt;plicease@cpan.org&gt;</li> <li>Tatsuhiko Miyagawa &lt;miyagawa@cpan.org&gt;</li> <li>Thomas Sibley &lt;tsibley@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2010 by Raudssus Social Software &lt;https://raudss.us/&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
