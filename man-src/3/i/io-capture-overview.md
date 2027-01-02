---
title: "IO::Capture::Overview(3)"
name: "io-capture-overview"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-capture-overview/"
description: "IO::Capture – Overview of \"IO::Capture\" Module, and classes derived from it."
---

<p>IO::Capture -- Overview of &quot;IO::Capture&quot; Module, and classes derived from it.</p> <h2>DESCRIPTION</h2>
<p>The modules in this distribution are designed to allow you to capture and process output sent to STDOUT and/or STDERR.</p>
<p>I initial created the modules to use in building module tests. I wanted to be able to intentionally cause errors, and insure the module responded correctly. E.g., Call a class method without a required argument. Using IO::Capture keeps the user from seeing these intentional errors when running 'make test'.</p>
<p>I have also found this useful on occasion in Perl Tk apps, where I wanted to capture output from a Perl module I was using. I could then capture, then put the text into a log or message window.</p>
<p>Note: None of the modules currently distributed will capture from the 'system' Perl function, or the like. It could be done, but generally, if you would like to capture from a system command, you don't need this module, just use the backticks operators.</p>

<pre>        my $output = '/usr/bin/ls';
</pre>
<p>They are small, lightweight modules. Instead of designing in a lot of features, we designed it to be easily reusable and adaptable. A module can be quickly built, that incorporates custom methods, but reuses all existing features of one of the derived classes. See the section on &quot;ADDING FEATURES&quot; Or, if you need to change the actual capture mechanism, &quot;WRITING YOUR OWN DERIVED CLASS&quot;. (Don't worry, it's a piece of cake)</p> <h2>DERIVED CLASSES</h2>
<p>There are several classes derived from &quot;IO::Capture&quot;.</p> <h3>IO::Capture::Stdout</h3>
<p>Module to capture &quot;STDOUT&quot; from program. See IO::Capture::Stdout.</p> <h3>IO::Capture::Stderr</h3>
<p>Module to capture &quot;STDERR&quot; from program. See IO::Capture::Stderr.</p> <h3>IO::Capture::ErrorMessages</h3>
<p>This method has been depreciated. The only difference between this one and Stderr.pm was the trap for WARN. I found it was fixed in 5.8 so just check in Stderr now. I.e., Just use Stderr now. It (Stderr) will detect what version of perl you are using, and act accordingly. The two (&quot;IO::Capture::ErrorMessages&quot; and &quot;IO::Capture::Stderr&quot;) are currently identical, and &quot;IO::Capture::ErrorMessages&quot; will be removed in a future release.</p>
<p>If you would like to add features to any of these, or build your own module using &quot;IO::Capture&quot; as a base, read on.</p> <h2>ADDING FEATURES</h2>
<p>If one of these modules takes care of your problem, install it and have fun!</p>
<p>But let's say you would like to add a feature to one of the derived classes, say IO::Capture::Stdout. No need to re-write the whole module, just use it as the base, and write your one feature. Here is a somewhat simplified example.</p>

<pre>    #
    # Example module to add a grep_it method
    #
    # Give your package a name
    package MyPackage;
    #use IO:Capture:Stdout as the base
    use base 'IO::Capture::Stdout';
    #define your method
    sub grep_it {
        my $self = shift;
        my $string = shift;
        my @found_lines;
        # Making a ref to the array makes it easier to read  :-)
        my $arrayref = \@{$self-&gt;{'IO::Capture::messages'}};
        
        for my $line (@$arrayref) {
            push @found_lines, $line if $line =~ /$string/;
        }
        return wantarray ? @found_lines : scalar(@found_lines);
    }
    1;
</pre>
<p>Using it in this script</p>

<pre>    #!/usr/sbin/perl
    use strict;
    use warnings;
    use MyPackage;
    my $capture = MyPackage-&gt;new();
    $capture-&gt;start;
    print &quot;The quick brown fox jumped over ...&quot;;
    print &quot;garden wall&quot;;
    print &quot;The quick red fox jumped over ...&quot;;
    print &quot;garden wall&quot;;
    $capture-&gt;stop;
    for my $line ($capture-&gt;grep_it(&quot;fox&quot;)) {
        print &quot;$line\n&quot;;
    }
</pre>
<p>Results in</p>

<pre>    $ grep_it   
    The quick brown fox jumped over ...
    The quick red fox jumped over ...
</pre> <h2>WRITING YOUR OWN DERIVED CLASS</h2>
<p>Before starting your own sub-class, be sure to read through IO::Capture. Pay special attention to the internal methods that are only defined as <i>abstract</i> methods in &quot;IO::Capture&quot;. For examples, look at the sub-classes included with this distribution. (&quot;IO::Capture::Stdout&quot;, &quot;IO:Capture::Stderr&quot;. You can start by copying one of these and using it as a template. They have the required private methods defined already, and you may very well be able to use them as is. Change any methods, and add any new ones, as needed.</p>
<p>For example, here is a commented copy of &quot;IO::Capture::Stderr&quot;.</p>

<pre>    #
    # Example module using abstract class IO::Capture
    #
    # Change this to give your class it's own name
    package IO::Capture::Stderr;
    # Make IO::Capture the base class
    use base qw/IO::Capture/;
    # If using included utility module in '_start()'
    use IO::Capture::Tie_STDx;
    # Override the three abstract methods needed to make a valid
    # module. See IO::Capture manpage
    #  1) _start - Starts the data capture. Is run from public method
    #     start();
    #
    #  2) _retrieve_captured_text() - Move the captured text into the
    #  object hash key, &quot;IO::Capture::messages&quot;. Called by public method 
    #
    #  3) _stop - Stop the data capture. Called by public method 'stop()'
    #    after private method '_retrieve_captured_text()' returns. 
    #
    sub _start {
        tie *STDERR, &quot;IO::Capture::Tie_STDx&quot;;
    }
    sub _retrieve_captured_text {
        my $self = shift;
        # making a reference to it makes it more readable ;-)
        my $messages = \@{$self-&gt;{'IO::Capture::messages'}};
        @$messages = &lt;STDERR&gt;;
    }
    sub _stop {
        untie *STDERR;
                return 1;
    }
    1;
</pre>
<p>Lets say you don't want to capture <b>all</b> the text. You just want to grab the lines that have the word &quot;Error&quot; in them. The only thing you need to change is _retrieve_captured_text. (Besides the package name)</p>
<p>Something like:</p>

<pre>    sub _retrieve_captured_text {
        my $self = shift;
        # making a reference to it makes it more readable ;-)
        my $messages = \@{$self-&gt;{'IO::Capture::messages'}};
        while (&lt;STDERR&gt;) {
            push @$messages, $_ if /error/i;
        }
    }
</pre>
<p>Yes. You could do this easier by just using &quot;IO::Capture::Stderr&quot; as the base and overriding &quot;_retrieve_captured_text&quot; like in &quot;ADDING FEATURES&quot;, but hey, we needed an easy example. :-)</p>
<p>If you want your class to have arguments that users can pass in, just use the default &quot;new()&quot; method and have the arguments passed in as an anonymous array. See the &quot;IO::Capture::Stderr&quot; module for an example.</p> <h2>BUGS</h2>
<p>Please report bugs on http://rt.cpan.org/</p> <h2>CREDITS</h2>
<p>Special thanks to James E Keenan for many bug fixes and tests he provided.</p> <h2>AUTHOR</h2>
<p>Mark Reynolds reynolds&lt;at&gt;sgi.com</p>
<p>Note: &quot;Change &lt;at&quot; to 'at' sign.&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003-2005, Mark Reynolds. All Rights Reserved. This module is free software. It may be used, redistributed and/or modified under the same terms as Perl itself.</p>
