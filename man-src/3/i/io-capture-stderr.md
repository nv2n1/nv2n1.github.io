---
title: "IO::Capture::Stderr(3)"
name: "io-capture-stderr"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-capture-stderr/"
description: "\"IO::Capture::Stderr\" – Capture all output sent to \"STDERR\""
---

<p>&quot;IO::Capture::Stderr&quot; – Capture all output sent to &quot;STDERR&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>    use IO::Capture::Stderr;
    $capture = IO::Capture::Stderr-&gt;new();
    $capture-&gt;start();          # STDERR Output captured
    print STDERR "Test Line One\n";
    print STDERR "Test Line Two\n";
    print STDERR "Test Line Three\n";
    $capture-&gt;stop();           # STDERR output sent to wherever it was before 'start'
    # In 'scalar context' returns next line
    $line = $capture-&gt;read;
    print "$line";         # prints "Test Line One"
    $line = $capture-&gt;read;
    print "$line";         # prints "Test Line Two"
    # move line pointer to line 1
    $capture-&gt;line_pointer(1);
    $line = $capture-&gt;read;
    print "$line";         # prints "Test Line One"
    # Find out current line number
    $current_line_position = $capture-&gt;line_pointer;
    # In 'List Context' return an array(list)
    @all_lines = $capture-&gt;read;
    # Example 1 - "Using in module tests"
    #  Note: If you don't want to make users install 
    #        the IO::Capture module just for your tests,
    #        you can just install in the t/lib directory
    #        of your module and use the lib pragma in  
    #        your tests. 
    use lib "t/lib";
    use IO::Capture:Stderr;
    use Test::More;
        # Create new capture object.  Showing FORCE_CAPTURE_WARN being cleared
        # for example, but 0 is the default, so you don't need to specify
        # unless you want to set.
    my $capture =  IO::Capture:Stderr-&gt;new( {FORCE_CAPTURE_WARN =&gt; 0} );
    $capture-&gt;start
    # execute with a bad parameter to make sure get
    # an error.
    ok( ! $test("Bad Parameter") );
    $capture-&gt;stop();</code></pre><h2>DESCRIPTION</h2>
<p>The module &quot;IO::Capture::Stderr&quot;, is derived from the abstract class &quot;IO::Capture&quot;. See IO::Capture. The purpose of the module (as the name suggests) is to capture any output sent to &quot;STDOUT&quot;. After the capture is stopped, the STDOUT filehandle will be reset to the previous location. E.g., If previously redirected to a file, when &quot;IO::Capture-&gt;stop&quot; is called, output will start going into that file again.</p>
<p>Note: This module won't work with the perl function, <b>system()</b>, or any other operation <br/> involving a <b>fork()</b>. If you want to capture the output from a system command, <br/> it is faster to use <b>open()</b> or back-ticks.</p>

<pre>       my $output = `/usr/sbin/ls -l 2&gt;&amp;1`;
</pre> <h2>METHODS</h2> <h3>new</h3>
<ul> <li>Creates a new capture object.</li> <li>An object can be reused as needed, so will only need to do one of these.</li>
</ul> <dl> 
<dt>•</dt> 
<dd>Be aware, any data previously captured will be discarded if a new capture session is started.</dd>
</dl>  <h3>start</h3>
<ul> <li>Start capturing data into the &quot;IO::Capture&quot; Object.</li> <li>Can <b>not</b> be called on an object that is already capturing.</li> <li>Can <b>not</b> be called while STDERR tied to an object.</li> <li>&quot;undef&quot; will be returned on an error.</li>
</ul> <h3>stop</h3>
<dl> 
<dt>•</dt> 
<dd>Stop capturing data and point STDERR back to it's previous output location I.e., untie STDERR</dd>
</dl> <h3>read</h3>
<dl> 
<dt>•</dt> 
<dd>In <i>Scalar Context</i></dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Lines are read from the buffer at the position of the &quot;line_pointer&quot;, and the pointer is incremented by one.  <pre>    $next_line = $capture-&gt;read;
    </pre> </dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>In <i>List Context</i></dd>
</dl> <dl> 
<dt>•</dt> 
<dd>The array is returned. The &quot;line_pointer&quot; is not affected.  <pre>    @buffer = $capture-&gt;read;
    </pre> </dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>Data lines are returned exactly as they were captured. You may want to use &quot;chomp&quot; on them if you don't want the end of line character(s)  <pre>    while (my $line = $capture-&gt;read) {
        chomp $line;
        $cat_line = join '', $cat_line, $line;
    }
    </pre> </dd>
</dl> <h3>line_pointer</h3>
<dl> 
<dt>•</dt> 
<dd>Reads or sets the &quot;line_pointer&quot;.  <pre>    my $current_line = $capture-&gt;line_pointer;
    $capture-&gt;line_pointer(1);
    </pre> </dd>
</dl> <h2>ARGUMENTS</h2>
<p>Pass any arguments to <b>new()</b> in a single array reference.</p>

<pre>   IO::Capture::Stderr-&gt;new( {FORCE_CAPTURE_WARN =&gt; 1} );
</pre> <h3>FORCE_CAPTURE_WARN</h3>
<p>Normally, IO::Capture::Stderr will capture text from <i></i><b><i>warn()</i></b><i></i> function calls. This is because output from <i></i><b><i>warn()</i></b><i></i> is normally directed to STDERR. If you wish to force IO::Capture::Stderr to grab the text from <i></i><b><i>warn()</i></b><i></i>, set FORCE_CAPTURE_WARN to a 1. Then &quot;IO::Capture::Stderr&quot; will save the handle that $SIG{__WARN__} was set to, redirect it to itself on &quot;start()&quot;, and then set $SIG{__WARN__} back after &quot;stop()&quot; is called.</p> <h2>SUB-CLASSING</h2> <h3>Adding Features</h3>
<p>If you would like to sub-class this module to add a feature (method) or two, here is a couple of easy steps. Also see IO::Capture::Overview.</p>
<dl> 
<dt>1.</dt> 
<dd>Give your package a name  <pre>    package MyPackage;
    </pre> </dd> 
<dt>2.</dt> 
<dd>Use this &quot;IO::Capture::Stderr&quot; as your base class like this:  <pre>    package MyPackage;
    use base qw/IO::Capture::Stderr/;
    </pre> </dd> 
<dt>3.</dt> 
<dd>Add your new method like this  <pre>    package MyPackage;
    use base qw/IO::Capture::Stderr/;
    sub grep {
        my $self = shift;
        for $line (
    }
    </pre> </dd>
</dl> <h2>See Also</h2>
<p>IO::Capture::Overview</p>
<p>IO::Capture</p>
<p>IO::Capture::Stdout</p> <h2>AUTHORS</h2>
<p>Mark Reynolds reynolds@sgi.com</p>
<p>Jon Morgan jmorgan@sgi.com</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003, Mark Reynolds. All Rights Reserved. This module is free software. It may be used, redistributed and/or modified under the same terms as Perl itself.</p>
