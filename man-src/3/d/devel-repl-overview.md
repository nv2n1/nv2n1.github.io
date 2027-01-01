---
title: "Devel::REPL::Overview(3)"
name: "devel-repl-overview"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-repl-overview/"
description: "Devel::REPL::Overview – overview of Devel::REPL."
---

<p>Devel::REPL::Overview – overview of Devel::REPL.</p> <h2>DESCRIPTION</h2> <h3>What is a console? How it can assist you?</h3>
<p>Most modern languages have consoles. The console is an interactive tool that evaluates your input while you type it. It gives you several advantages:</p>
<ul> <li>Quickly test some thought or tricky expression</li> <li>Run some code bigger than one line without a temporary file</li> <li>Play around with libraries and modules</li> <li>You can even call a console in your script and play around in script's context</li>
</ul>
<p>For Ruby it would be irb, for Python is... python by itself and for perl... and there was nothing for perl (except that ugly perl -d -e &quot;&quot; and several failed projects) until Devel::REPL was written by Matt S Trout (a.k.a. mst) from ShadowCatSystems &lt;http://www.shadowcatsystems.co.uk&gt;.</p> <h3>Devel::REPL - the Perl console</h3>
<p>REPL stands for Read, Evaluate, Print, Loop. Lets install and try it.</p>

<pre>       $ cpan Devel::REPL
</pre>
<p>After installation you have a lot of new modules, but the most interesting things are:</p>
<ul> <li>Devel::REPL <br/> A top level module.</li> <li>re.pl <br/> Wrapper script, running console.</li>
</ul>
<p>And a bunch of plugins (I'll describe them later). In command line type:</p>

<pre>      $ re.pl
</pre>
<p>If everything is ok you'll see a prompt (underlined $). That's it. You can start typing expressions.</p>
<p>An example session:</p>

<pre>  $ sub factorial {
  &gt; my $number = shift;
  &gt; return $number &gt; 1 ? $number * factorial($number-1) : $number;
  &gt; }
  $ factorial 1 # by the way, comments are allowed
  1 # our return value
  $ factorial 5
  120
  $ [1,2,3,4,5,6,7]
  $ARRAY1 = [
              1,
              2,
              3, # return values are printed with Data::Dumper::Streamer.
              4, # See Plugins section
              5,
              6,
              7
            ];
  $ {apple=&gt;1,fruit=&gt;'apple',cart=&gt;['apple','banana']}
  $HASH1 = {
            apple =&gt; 1,
            cart  =&gt; [
                      'apple',
                      'banana'
            ],
            fruit =&gt; 'apple'
  };
  $ package MyPackage; # create a package
  $ sub say_hi { # define a sub
  &gt; print &quot;Hi!\n&quot;;
  &gt; } # statement is evaluated only after we've finished typing block.
      # See Plugins section.
  &gt; __PACKAGE__
  MyPackage
  &gt; package main;
  &gt; __PACKAGE_
  main
  &gt; MyPackage-&gt;say_hi
  Hi!
  1
  $
</pre> <h3>Control files a.k.a. I don't want to type it every time</h3>
<p>Devel::REPL has a control files feature. Control files are evaluated on session start in the same way as you would type them manually in the console.</p>
<p>The default control file is located at <i></i><i>$HOME</i><i>/.re.pl/repl.rc</i>.</p>
<p>You can store there any statements you would normally type in.</p>
<p>I.e. my <i></i><i>$HOME</i><i>/.re.pl/repl.rc</i> has next lines:</p>

<pre>      use feature 'say'; # to don't write \n all the time
      use Data::Dumper;
      # pretty print data structures
      sub pp { print Data::Dumper-&gt;Dump([@_]) }
</pre>
<p>You can have multiple control files and they can be anywhere in the file system. To make <i>re.pl</i> use some rc-file other than <i>repl.rc</i>, call it like this:</p>

<pre>      $ re.pl --rcfile /path/to/your/rc.file
</pre>
<p>If your rc-file is in <i></i><i>$HOME</i><i>/.re.pl</i> directory, you can omit the path:</p>

<pre>      $ re.pl --rcfile rc.file
</pre>
<p>If you have rc-file with the same name in current directory and you don't want to type path, you can:</p>

<pre>      $ re.pl --rcfile ./rc.file
</pre> <h3>I want it to bark, fly, jump and swim! or Plugins</h3>
<p>Plugins extend functionality and change behavior of Devel::REPL. Bundled plugins are:</p>
<ul> <li>Devel::REPL::Plugin::History <br/> No comments. Simply history.</li> <li>Devel::REPL::Plugin::!LexEnv <br/> Provides a lexical environment for the Devel::REPL.</li> <li>Devel::REPL::Plugin::DDS <br/> Formats return values with Data::Dump::Streamer module.</li> <li>Devel::REPL::Plugin::Packages <br/> Keeps track of which package your're in.</li> <li>Devel::REPL::Plugin::Commands <br/> Generic command creation plugin using injected functions.</li> <li>Devel::REPL::Plugin::MultiLine::PPI <br/> Makes Devel::REPL read your input until your block <br/> is finished. What does this means: you can type a part of a block <br/> on one line and second part on another:  <pre>       $ sub mysub {
       &gt; print &quot;Hello, World!\n&quot;; ## notice prompt change
       &gt; }
       $ mysub
       Hello, World!
       1
       $
  but this *doesn't* mean you can print sub name or identifier
  on several lines. Don't do that! It won't work.
    </pre> </li>
</ul>
<p>There are lots of contributed plugins you can find at CPAN.</p> <h2>Profiles</h2>
<p>If plugins change and extend functionality of Devel::REPL, profiles are changing your environment (loaded plugins, constants, subs and etc.).</p>
<p>For example, the Minimal profile, Devel::REPL::Profile::Minimal:</p>

<pre>      package Devel::REPL::Profile::Minimal;
      use Moose; ### advanced OOP system for Perl
      ### keep those exports/imports out of our namespace
      use namespace::autoclean;
      with 'Devel::REPL::Profile';  ## seem perldoc Muse
      sub plugins { ### plugins we want to be loaded
        qw(History LexEnv DDS Packages Commands MultiLine::PPI);
      }
      ### the only required sub for profile,
      ### it is called on profile activation
      sub apply_profile {
        my ($self, $repl) = @_;
        ### $self - no comments, $repl - current instance of Devel::REPL
        $repl-&gt;load_plugin($_) for $self-&gt;plugins; ### load our plugins
      }
      1;
</pre>
<p>There is also the StandardDevel::REPL::Profile::Standard profile, which contains a number of optional (yet very useful) features.</p>
<p>To enable some profile use the &quot;--profile&quot; switch:</p>

<pre>      $ re.pl --profile SomeProfile
</pre>
<p>Alternatively, you can set the environment variable &quot;DEVEL_REPL_PROFILE&quot; to &quot;SomeProfile&quot;, or set the &quot;profile&quot; key in your &quot;rcfile&quot; (see Devel::REPL for more information).</p>
