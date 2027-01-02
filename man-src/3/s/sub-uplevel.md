---
title: "Sub::Uplevel(3)"
name: "sub-uplevel"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sub-uplevel/"
description: "Sub::Uplevel – apparently run a function in a higher stack frame"
---

<p>Sub::Uplevel – apparently run a function in a higher stack frame</p> <h2>VERSION</h2>
<p>version 0.2800</p> <h2>SYNOPSIS</h2>
<pre><code>  use Sub::Uplevel;
  sub foo {
      print join " - ", caller;
  }
  sub bar {
      uplevel 1, \&amp;foo;
  }
  #line 11
  bar();    # main - foo.plx - 11</code></pre><h2>DESCRIPTION</h2>
<p>Like Tcl's <b>uplevel()</b> function, but not quite so dangerous. The idea is just to fool <b>caller()</b>. All the really naughty bits of Tcl's <b>uplevel()</b> are avoided.</p>
<p><b>THIS IS NOT THE SORT OF THING YOU WANT TO DO EVERYDAY</b></p>
<dl> 
<dt><b>uplevel</b></dt> 
<dd> <pre>  uplevel $num_frames, \&amp;func, @args;
    </pre> <p>Makes the given function think it's being executed $num_frames higher than the current stack level. So when they use caller($frames) it will actually give caller($frames + $num_frames) for them.</p> <p>&quot;uplevel(1, \&amp;some_func, @_)&quot; is effectively &quot;goto &amp;some_func&quot; but you don't immediately exit the current subroutine. So while you can't do this:</p>  <pre>    sub wrapper {
        print &quot;Before\n&quot;;
        goto &amp;some_func;
        print &quot;After\n&quot;;
    }
    </pre> <p>you can do this:</p>  <pre>    sub wrapper {
        print &quot;Before\n&quot;;
        my @out = uplevel 1, &amp;some_func;
        print &quot;After\n&quot;;
        return @out;
    }
    </pre> <p>&quot;uplevel&quot; has the ability to issue a warning if $num_frames is more than the current call stack depth, although this warning is disabled and compiled out by default as the check is relatively expensive.</p> <p>To enable the check for debugging or testing, you should set the global $Sub::Uplevel::CHECK_FRAMES to true before loading Sub::Uplevel for the first time as follows:</p>  <pre>    #!/usr/bin/perl
    
    BEGIN {
        $Sub::Uplevel::CHECK_FRAMES = 1;
    }
    use Sub::Uplevel;
    </pre> <p>Setting or changing the global after the module has been loaded will have no effect.</p> </dd>
</dl> <h2>EXAMPLE</h2>
<p>The main reason I wrote this module is so I could write wrappers around functions and they wouldn't be aware they've been wrapped.</p>

<pre>    use Sub::Uplevel;
    my $original_foo = \&amp;foo;
    *foo = sub {
        my @output = uplevel 1, $original_foo;
        print &quot;foo() returned:  @output&quot;;
        return @output;
    };
</pre>
<p>If this code frightens you <b>you should not use this module.</b></p> <h2>BUGS and CAVEATS</h2>
<p>Well, the bad news is <b>uplevel()</b> is about 5 times slower than a normal function call. XS implementation anyone? It also slows down every invocation of <b>caller()</b>, regardless of whether <b>uplevel()</b> is in effect.</p>
<p>Sub::Uplevel overrides CORE::GLOBAL::caller temporarily for the scope of each uplevel call. It does its best to work with any previously existing CORE::GLOBAL::caller (both when Sub::Uplevel is first loaded and within each uplevel call) such as from Contextual::Return or Hook::LexWrap.</p>
<p>However, if you are routinely using multiple modules that override CORE::GLOBAL::caller, you are probably asking for trouble.</p>
<p>You <b>should</b> load Sub::Uplevel as early as possible within your program. As with all CORE::GLOBAL overloading, the overload will not affect modules that have already been compiled prior to the overload. One module that often is unavoidably loaded prior to Sub::Uplevel is Exporter. To forcibly recompile Exporter (and Exporter::Heavy) after loading Sub::Uplevel, use it with the &quot;:aggressive&quot; tag:</p>

<pre>    use Sub::Uplevel qw/:aggressive/;
</pre>
<p>The private function &quot;Sub::Uplevel::_force_reload()&quot; may be passed a list of additional modules to reload if &quot;:aggressive&quot; is not aggressive enough. Reloading modules may break things, so only use this as a last resort.</p>
<p>As of version 0.20, Sub::Uplevel requires Perl 5.6 or greater.</p> <h2>HISTORY</h2>
<p>Those who do not learn from HISTORY are doomed to repeat it.</p>
<p>The lesson here is simple: Don't sit next to a Tcl programmer at the dinner table.</p> <h2>THANKS</h2>
<p>Thanks to Brent Welch, Damian Conway and Robin Houston.</p>
<p>See http://www.perl.com/perl/misc/Artistic.html</p> <h2>SEE ALSO</h2>
<p>PadWalker (for the similar idea with lexicals), Hook::LexWrap, Tcl's <b>uplevel()</b> at http://www.scriptics.com/man/tcl8.4/TclCmd/uplevel.htm</p> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests through the issue tracker at &lt;https://github.com/Perl-Toolchain-Gang/Sub-Uplevel/issues&gt;. You will be notified automatically of any progress on your issue.</p> <h3>Source Code</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;https://github.com/Perl-Toolchain-Gang/Sub-Uplevel&gt;</p>

<pre>  git clone https://github.com/Perl-Toolchain-Gang/Sub-Uplevel.git
</pre> <h2>AUTHORS</h2>
<ul> <li>Michael Schwern &lt;mschwern@cpan.org&gt;</li> <li>David Golden &lt;dagolden@cpan.org&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Adam Kennedy &lt;adamk@cpan.org&gt;</li> <li>Alexandr Ciornii &lt;alexchorny@gmail.com&gt;</li> <li>David Golden &lt;xdg@xdg.me&gt;</li> <li>Graham Ollis &lt;plicease@cpan.org&gt;</li> <li>J. Nick Koston &lt;nick@cpanel.net&gt;</li> <li>Michael Gray &lt;mg13@sanger.ac.uk&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Michael Schwern and David Golden.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
