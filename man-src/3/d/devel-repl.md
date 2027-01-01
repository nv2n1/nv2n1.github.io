---
title: "Devel::REPL(3)"
name: "devel-repl"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-repl/"
description: "Devel::REPL – A modern perl interactive shell"
---

<p>Devel::REPL – A modern perl interactive shell</p> <h2>VERSION</h2>
<p>version 1.003029</p> <h2>SYNOPSIS</h2>
<pre><code>  my $repl = Devel::REPL-&gt;new;
  $repl-&gt;load_plugin($_) for qw(History LexEnv);
  $repl-&gt;run</code></pre><p>Alternatively, use the 're.pl' script installed with the distribution</p><pre><code>  system$ re.pl</code></pre><h2>DESCRIPTION</h2>
<p>This is an interactive shell for Perl, commonly known as a REPL - Read, Evaluate, Print, Loop. The shell provides for rapid development or testing of code without the need to create a temporary source code file.</p>
<p>Through a plugin system, many features are available on demand. You can also tailor the environment through the use of profiles and run control files, for example to pre-load certain Perl modules when working on a particular project.</p> <h2>USAGE</h2>
<p>To start a shell, follow one of the examples in the &quot;SYNOPSIS&quot; above.</p>
<p>Once running, the shell accepts and will attempt to execute any code given. If the code executes successfully you'll be shown the result, otherwise an error message will be returned. Here are a few examples:</p>

<pre> $_ print &quot;Hello, world!\n&quot;
 Hello, world!
 1
 $_ nosuchfunction
 Compile error: Bareword &quot;nosuchfunction&quot; not allowed while &quot;strict subs&quot; in use at (eval 130) line 5.
 $_
</pre>
<p>In the first example above you see the output of the command (&quot;Hello, world!&quot;), if any, and then the return value of the statement (1). Following that example, an error is returned when the execution of some code fails.</p>
<p>Note that the lack of semicolon on the end is not a mistake - the code is run inside a Block structure (to protect the REPL in case the code blows up), which means a single statement doesn't require the semicolon. You can add one if you like, though.</p>
<p>If you followed the first example in the &quot;SYNOPSIS&quot; above, you'll have the History and LexEnv plugins loaded (and there are many more available). Although the shell might support &quot;up-arrow&quot; history, the History plugin adds &quot;bang&quot; history to that so you can re-execute chosen commands (with e.g. &quot;!53&quot;). The LexEnv plugin ensures that lexical variables declared with the &quot;my&quot; keyword will automatically persist between statements executed in the REPL shell.</p>
<p>When you &quot;use&quot; any Perl module, the &quot;import()&quot; will work as expected - the exported functions from that module are available for immediate use:</p>

<pre> $_ carp &quot;I'm dieeeing!\n&quot;
 String found where operator expected at (eval 129) line 5, near &quot;carp &quot;I'm dieeeing!\n&quot;&quot;
         (Do you need to predeclare carp?)
 Compile error: syntax error at (eval 129) line 5, near &quot;carp &quot;I'm dieeeing!\n&quot;&quot;
 BEGIN not safe after errors--compilation aborted at (eval 129) line 5.
 $_ use Carp
 $_ carp &quot;I'm dieeeing!\n&quot;
 I'm dieeeing!
  at /usr/share/perl5/Lexical/Persistence.pm line 327
 1
 $_
</pre>
<p>To quit from the shell, hit &quot;Ctrl+D&quot; or &quot;Ctrl+C&quot;.</p>

<pre>  MSWin32 NOTE: control keys won't work if TERM=dumb
  because readline functionality will be disabled.
</pre> <h3>Run Control Files</h3>
<p>For particular projects you might well end up running the same commands each time the REPL shell starts up - loading Perl modules, setting configuration, and so on. A run control file lets you have this done automatically, and you can have multiple files for different projects.</p>
<p>By default the &quot;re.pl&quot; program looks for &quot;$HOME/.re.pl/repl.rc&quot;, and runs whatever code is in there as if you had entered it at the REPL shell yourself.</p>
<p>To set a new run control file that's also in that directory, pass it as a filename like so:</p>

<pre> system$ re.pl --rcfile myproject.pc
</pre>
<p>If the filename happens to contain a forward slash, then it's used absolutely, or realive to the current working directory:</p>

<pre> system$ re.pl --rcfile /path/to/my/project/repl.rc
</pre>
<p>Within the run control file you might want to load plugins. This is covered in &quot;The REPL shell object&quot; section, below.</p> <h3>Profiles</h3>
<p>To allow for the sharing of run control files, you can fashion them into a Perl module for distribution (perhaps via the CPAN). For more information on this feature, please see the Devel::REPL::Profile manual page.</p>
<p>A &quot;Standard&quot; profile ships with &quot;Devel::REPL&quot;; it loads the following plugins (note that some of these require optional features -- or you can also use the &quot;Minimal&quot; profile):</p>
<ul> <li>Devel::REPL::Plugin::History</li> <li>Devel::REPL::Plugin::LexEnv</li> <li>Devel::REPL::Plugin::DDS</li> <li>Devel::REPL::Plugin::Packages</li> <li>Devel::REPL::Plugin::Commands</li> <li>Devel::REPL::Plugin::MultiLine::PPI</li> <li>Devel::REPL::Plugin::Colors</li> <li>Devel::REPL::Plugin::Completion</li> <li>Devel::REPL::Plugin::CompletionDriver::INC</li> <li>Devel::REPL::Plugin::CompletionDriver::LexEnv</li> <li>Devel::REPL::Plugin::CompletionDriver::Keywords</li> <li>Devel::REPL::Plugin::CompletionDriver::Methods</li> <li>Devel::REPL::Plugin::ReadlineHistory</li>
</ul> <h3>Plugins</h3>
<p>Plugins are a way to add functionality to the REPL shell, and take advantage of &quot;Devel::REPL&quot; being based on the Moose object system for Perl 5. This means it's simple to 'hook into' many steps of the R-E-P-L process. Plugins can change the way commands are interpreted, or the way their results are output, or even add commands to the shell environment.</p>
<p>A number of plugins ship with &quot;Devel::REPL&quot;, and more are available on the CPAN. Some of the shipped plugins are loaded in the default profile, mentioned above. These plugins can be loaded in your <i> </i><i>$HOME</i><i>/.re.pl/repl.rc </i> like:</p>

<pre>  load_plugin qw( CompletionDriver::Global DumpHistory );
</pre>
<p>Writing your own plugins is not difficult, and is discussed in the Devel::REPL::Plugin manual page, along with links to the manual pages of all the plugins shipped with &quot;Devel::REPL&quot;.</p> <h3>The REPL shell object</h3>
<p>From time to time you'll want to interact with or manipulate the &quot;Devel::REPL&quot; shell object itself; that is, the instance of the shell you're currently running.</p>
<p>The object is always available through the $_REPL variable. One common requirement is to load an additional plugin, after your profile and run control files have already been executed:</p>

<pre> $_ $_REPL-&gt;load_plugin('Timing');
 1
 $_ print &quot;Hello again, world!\n&quot;
 Hello again, world!
 Took 0.00148296356201172 seconds.
 1
 $_
</pre> <h2>OPTIONAL FEATURES</h2>
<p>In addition to the prerequisites declared in this distribution, which should be automatically installed by your CPAN client, there are a number of optional features, used by additional plugins. You can install any of these features by installing this distribution interactively (e.g. &quot;cpanm --interactive Devel::REPL&quot;).</p>
<ul> <li>Completion plugin - extensible tab completion</li> <li>DDS plugin - better format results with Data::Dump::Streamer</li> <li>DDC plugin - even better format results with Data::Dumper::Concise</li> <li>INC completion driver - tab complete module names in use and require</li> <li>Interrupt plugin - traps SIGINT to kill long-running lines</li> <li>Keywords completion driver - tab complete Perl keywords and operators</li> <li>LexEnv plugin - variables declared with &quot;my&quot; persist between statements</li> <li>MultiLine::PPI plugin - continue reading lines until all blocks are closed</li> <li>Nopaste plugin - upload a session\'s input and output to a Pastebin</li> <li>PPI plugin - PPI dumping of Perl code</li> <li>Refresh plugin - automatically reload libraries with Module::Refresh</li>
</ul> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>A comparison of various REPLs &lt;https://www.shadowcat.co.uk/blog/matt-s-trout/mstpan-17/&gt;</dd>
</dl> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Devel-REPL&gt; (or bug-Devel-REPL@rt.cpan.org &lt;mailto:bug-Devel-REPL@rt.cpan.org&gt;).</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#devel&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#devel-repl&gt;.</p> <h2>AUTHOR</h2>
<p>Matt S Trout - mst (at) shadowcatsystems.co.uk (&lt;http://www.shadowcatsystems.co.uk/&gt;)</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Shawn M Moore &lt;code@sartak.org&gt;</li> <li>Chris Marshall &lt;devel.chm.01@gmail.com&gt;</li> <li>Matt S Trout &lt;mst@shadowcat.co.uk&gt;</li> <li>Oliver Gorwits &lt;oliver@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Arthur Axel 'fREW' Schmidt &lt;frioux@gmail.com&gt;</li> <li>Alexis Sukrieh &lt;sukria+perl@sukria.net&gt;</li> <li>Andrew Moore &lt;amoore@cpan.org&gt;</li> <li>epitaph &lt;unknown&gt;</li> <li>Jesse Luehrs &lt;doy@tozt.net&gt;</li> <li>Norbert Buchmuller &lt;norbi@nix.hu&gt;</li> <li>Tomas Doran (t0m) &lt;bobtfish@bobtfish.net&gt;</li> <li>Dagfinn Ilmari Mannsåker &lt;ilmari@ilmari.org&gt;</li> <li>Dave Houston &lt;dhouston@cpan.org&gt;</li> <li>Zakariyya Mughal &lt;zaki.mughal@gmail.com&gt;</li> <li>Ash Berlin &lt;ash_github@firemirror.com&gt;</li> <li>Justin Hunter &lt;justin.d.hunter@gmail.com&gt;</li> <li>mgrimes &lt;mgrimes@cpan.org&gt;</li> <li>naquad &lt;naquad@bd8105ee-0ff8-0310-8827-fb3f25b6796d&gt;</li> <li>Ryan Niebur &lt;ryan@debian.org&gt;</li> <li>Stevan Little &lt;stevan.little@iinteractive.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2007 by Matt S Trout - mst (at) shadowcatsystems.co.uk (&lt;http://www.shadowcatsystems.co.uk/&gt;).</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
