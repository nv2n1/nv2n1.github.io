---
title: "IO::Wrap(3)"
name: "io-wrap"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-wrap/"
description: "IO::Wrap – Wrap raw filehandles in the IO::Handle interface"
---

<p>IO::Wrap – Wrap raw filehandles in the IO::Handle interface</p> <h2>SYNOPSIS</h2>
<pre><code>    use strict;
    use warnings;
    use IO::Wrap;
    # this is a fairly senseless use case as IO::Handle already does this.
    my $wrap_fh = IO::Wrap-&gt;new(\*STDIN);
    my $line = $wrap_fh-&gt;getline();
    # Do stuff with any kind of filehandle (including a bare globref), or
    # any kind of blessed object that responds to a print() message.
    # already have a globref? a FileHandle? a scalar filehandle name?
    $wrap_fh = IO::Wrap-&gt;new($some_unknown_thing);
    # At this point, we know we have an IO::Handle-like object! YAY
    $wrap_fh-&gt;print("Hey there!");</code></pre><p>You can also do this using a convenience wrapper function</p><pre><code>    use strict;
    use warnings;
    use IO::Wrap qw(wraphandle);
    # this is a fairly senseless use case as IO::Handle already does this.
    my $wrap_fh = wraphandle(\*STDIN);
    my $line = $wrap_fh-&gt;getline();
    # Do stuff with any kind of filehandle (including a bare globref), or
    # any kind of blessed object that responds to a print() message.
    # already have a globref? a FileHandle? a scalar filehandle name?
    $wrap_fh = wraphandle($some_unknown_thing);
    # At this point, we know we have an IO::Handle-like object! YAY
    $wrap_fh-&gt;print("Hey there!");</code></pre><h2>DESCRIPTION</h2>
<p>Let's say you want to write some code which does I/O, but you don't want to force the caller to provide you with a FileHandle or IO::Handle object. You want them to be able to say:</p>

<pre>    do_stuff(\*STDOUT);
    do_stuff('STDERR');
    do_stuff($some_FileHandle_object);
    do_stuff($some_IO_Handle_object);
</pre>
<p>And even:</p>

<pre>    do_stuff($any_object_with_a_print_method);
</pre>
<p>Sure, one way to do it is to force the caller to use tiehandle(). But that puts the burden on them. Another way to do it is to use <b>IO::Wrap</b>.</p>
<p>Clearly, when wrapping a raw external filehandle (like &quot;\*STDOUT&quot;), I didn't want to close the file descriptor when the wrapper object is destroyed; the user might not appreciate that! Hence, there's no &quot;DESTROY&quot; method in this class.</p>
<p>When wrapping a FileHandle object, however, I believe that Perl will invoke the &quot;FileHandle::DESTROY&quot; when the last reference goes away, so in that case, the filehandle is closed if the wrapped FileHandle really was the last reference to it.</p> <h2>FUNCTIONS</h2>
<p>IO::Wrap makes the following functions available.</p> <h3>wraphandle</h3>
<pre>    # wrap a filehandle glob
    my $fh = wraphandle(\*STDIN);
    # wrap a raw filehandle glob by name
    $fh = wraphandle('STDIN');
    # wrap a handle in an object
    $fh = wraphandle('Class::HANDLE');
    # wrap a blessed FileHandle object
    use FileHandle;
    my $fho = FileHandle-&gt;new(&quot;/tmp/foo.txt&quot;, &quot;r&quot;);
    $fh = wraphandle($fho);
    # wrap any other blessed object that shares IO::Handle's interface
    $fh = wraphandle($some_object);
</pre>
<p>This function is simply a wrapper to the &quot;new&quot; in IO::Wrap constructor method.</p> <h2>METHODS</h2>
<p>IO::Wrap implements the following methods.</p> <h3>close</h3>
<pre>    $fh-&gt;close();
</pre>
<p>The &quot;close&quot; method will attempt to close the system file descriptor. For a more complete description, read &quot;close&quot; in perlfunc.</p> <h3>fileno</h3>
<pre>    my $int = $fh-&gt;fileno();
</pre>
<p>The &quot;fileno&quot; method returns the file descriptor for the wrapped filehandle. See &quot;fileno&quot; in perlfunc for more information.</p> <h3>getline</h3>
<pre>    my $data = $fh-&gt;getline();
</pre>
<p>The &quot;getline&quot; method mimics the function by the same name in IO::Handle. It's like calling &quot;my $data = &lt;$fh&gt;;&quot; but only in scalar context.</p> <h3>getlines</h3>
<pre>    my @data = $fh-&gt;getlines();
</pre>
<p>The &quot;getlines&quot; method mimics the function by the same name in IO::Handle. It's like calling &quot;my @data = &lt;$fh&gt;;&quot; but only in list context. Calling this method in scalar context will result in a croak.</p> <h3>new</h3>
<pre>    # wrap a filehandle glob
    my $fh = IO::Wrap-&gt;new(\*STDIN);
    # wrap a raw filehandle glob by name
    $fh = IO::Wrap-&gt;new('STDIN');
    # wrap a handle in an object
    $fh = IO::Wrap-&gt;new('Class::HANDLE');
    # wrap a blessed FileHandle object
    use FileHandle;
    my $fho = FileHandle-&gt;new(&quot;/tmp/foo.txt&quot;, &quot;r&quot;);
    $fh = IO::Wrap-&gt;new($fho);
    # wrap any other blessed object that shares IO::Handle's interface
    $fh = IO::Wrap-&gt;new($some_object);
</pre>
<p>The &quot;new&quot; constructor method takes in a single argument and decides to wrap it or not it based on what it seems to be.</p>
<p>A raw scalar file handle name, like &quot;STDOUT&quot; or &quot;Class::HANDLE&quot; can be wrapped, returning an IO::Wrap object instance.</p>
<p>A raw filehandle glob, like &quot;\*STDOUT&quot; can also be wrapped, returning an IO::Wrawp object instance.</p>
<p>A blessed FileHandle object can also be wrapped. This is a special case where an IO::Wrap object instance will only be returned in the case that your FileHandle object doesn't support the &quot;read&quot; method.</p>
<p>Also, any other kind of blessed object that conforms to the IO::Handle interface can be passed in. In this case, you just get back that object.</p>
<p>In other words, we only wrap it into an IO::Wrap object when what you've supplied doesn't already conform to the IO::Handle interface.</p>
<p>If you get back an IO::Wrap object, it will obey a basic subset of the &quot;IO::&quot; interface. It will do so with object <b>methods</b>, not <b>operators</b>.</p>
<p><i>CAVEATS</i></p>
<p>This module does not allow you to wrap filehandle names which are given as strings that lack the package they were opened in. That is, if a user opens FOO in package Foo, they must pass it to you either as &quot;\*FOO&quot; or as &quot;Foo::FOO&quot;. However, &quot;STDIN&quot; and friends will work just fine.</p> <h3>print</h3>
<pre>    $fh-&gt;print(&quot;Some string&quot;);
    $fh-&gt;print(&quot;more&quot;, &quot; than one&quot;, &quot; string&quot;);
</pre>
<p>The &quot;print&quot; method will attempt to print a string or list of strings to the filehandle. For a more complete description, read &quot;print&quot; in perlfunc.</p> <h3>read</h3>
<pre>    my $buffer;
    # try to read 30 chars into the buffer starting at the
    # current cursor position.
    my $num_chars_read = $fh-&gt;read($buffer, 30);
</pre>
<p>The read method attempts to read a number of characters, starting at the filehandle's current cursor position. It returns the number of characters actually read. See &quot;read&quot; in perlfunc for more information.</p> <h3>seek</h3>
<pre>    use Fcntl qw(:seek); # import the SEEK_CUR, SEEK_SET, SEEK_END constants
    # seek to the position in bytes
    $fh-&gt;seek(0, SEEK_SET);
    # seek to the position in bytes from the current position
    $fh-&gt;seek(22, SEEK_CUR);
    # seek to the EOF plus bytes
    $fh-&gt;seek(0, SEEK_END);
</pre>
<p>The &quot;seek&quot; method will attempt to set the cursor to a given position in bytes for the wrapped file handle. See &quot;seek&quot; in perlfunc for more information.</p> <h3>tell</h3>
<pre>    my $bytes = $fh-&gt;tell();
</pre>
<p>The &quot;tell&quot; method will attempt to return the current position of the cursor in bytes for the wrapped file handle. See &quot;tell&quot; in perlfunc for more information.</p> <h2>AUTHOR</h2>
<p>Eryq (<i>eryq@zeegee.com</i>). President, ZeeGee Software Inc (<i>http://www.zeegee.com</i>).</p> <h2>CONTRIBUTORS</h2>
<p>Dianne Skoll (<i>dfs@roaringpenguin.com</i>).</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) 1997 Erik (Eryq) Dorfman, ZeeGee Software, Inc. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
