---
title: "IO::Handle::Util(3)"
name: "io-handle-util"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-handle-util/"
description: "IO::Handle::Util – Functions for working with IO::Handle like objects."
---

<p>IO::Handle::Util – Functions for working with IO::Handle like objects.</p> <h2>SYNOPSIS</h2>
<pre><code>    # make something that looks like a filehandle from a random data:
    my $io = io_from_any $some_data;
    # or from a callback that returns strings:
    my $io = io_from_getline sub { return $another_line };
    # create a callback that iterates through the handle
    my $read_cb = io_to_read_cb $io;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a number of helpful routines to manipulate or create IO::Handle like objects.</p> <h2>EXPORTS</h2> <h3>Coercions resulting in IO objects</h3>
<p>These are available using the &quot;:io_from&quot; export group.</p>
<dl> 
<dt>io_from_any $whatever</dt> 
<dd>Inspects the value of &quot;whatever&quot; and calls the appropriate coercion function on it, either &quot;io_from_ref&quot; or &quot;io_from_string&quot;.</dd> 
<dt>io_from_ref $some_ref</dt> 
<dd>Depending on the reference type of $some_ref invokes either &quot;io_from_object&quot;, &quot;io_from_array&quot; or &quot;io_from_scalar_ref&quot;. <p>Code references are not coerced automatically because either &quot;io_from_thunk&quot; or &quot;io_from_getline&quot; or &quot;io_from_write_cb&quot; could all make sense.</p> <p>Globs are returned as is <b>only</b> if they have a valid &quot;IO&quot; slot.</p> </dd> 
<dt>io_from_object $obj</dt> 
<dd>Depending on the class of $obj either returns or coerces the object. <p>Objects that are passed through include anything that subclasses IO::Handle or seems to duck type (supports the &quot;print&quot; and &quot;getline&quot; methods, which might be a bit too permissive).</p> <p>Objects that are coerced currently only include Path::Class::File, which will have the &quot;openr&quot; method invoked on it.</p> <p>Anything else is an error.</p> </dd> 
<dt>io_from_string $str</dt> 
<dd>Instantiates an IO::String object using $str as the buffer. <p>Note that $str is <b>not</b> passed as an alias, so writing to the IO object will not modify string. For that see &quot;io_from_scalar_ref&quot;.</p> </dd> 
<dt>io_from_array \@array</dt> 
<dd>Creates an IO::Handle::Iterator that will return the elements of @array one by one. <p>Note that a <i>copy</i> of @array is made.</p> <p>In order to be able to append more elements to the array or remove the ones that have been returned use IO::Handle::Iterator yourself directly.</p> </dd> 
<dt>io_from_scalar_ref \$str</dt> 
<dd>Creates an IO::String object using $str as the buffer. <p>Writing to the IO object will modify $str.</p> </dd> 
<dt>io_from_thunk sub { ... }</dt> 
<dd>Invokes the callback once in list context the first time it's needed, and then returns each element of the list like &quot;io_from_array&quot; would.</dd> 
<dt>io_from_getline sub { ... }</dt> 
<dd>Creates an IO::Handle::Iterator object using the callback.</dd> 
<dt>io_from_write_cb sub { ... }</dt> 
<dd>Creates an IO::Handle::Prototype::Fallback using the callback. <p>The callback will always be invoked with one string argument and with the values of $, and &quot;$\&quot; localized to &quot;undef&quot;.</p> </dd>
</dl> <h3>Coercions utilizing IO objects</h3>
<p>These coercions will actually call &quot;io_from_any&quot; on their argument first. This allows you to do things like:</p>

<pre>    my $str = '';
    my $sub = io_to_write_cb(\$str);
    $sub-&gt;(&quot;foo&quot;);
</pre>
<p>These are available using the &quot;:io_to&quot; export group.</p>
<dl> 
<dt>io_to_write_cb $thing</dt> 
<dd>Creates a code ref that will invoke &quot;print&quot; on the handle with the arguments to the callback. <p>$, and &quot;$\&quot; will both be localized to &quot;undef&quot;.</p> </dd> 
<dt>io_to_read_cb $thing</dt> 
<dd>Creates a code ref that will invoke &quot;getline&quot; on the handle. <p>$/ will not be localized and should probably be set to a reference to a number if you want efficient iteration. See perlvar for details.</p> </dd> 
<dt>io_to_string $thing</dt> 
<dd>Slurps a string out of the IO object by reading all the data. <p>If a string was passed it is returned as is.</p> </dd> 
<dt>io_to_array $thing</dt> 
<dd>Returns an array reference containing all the lines of the IO object. <p>If an array reference was passed it is returned as is.</p> </dd> 
<dt>io_to_list $thing</dt> 
<dd>Returns the list of lines from the IO object. <p>Warns if not invoked in list context.</p> <p>If an array reference was passed it is dereferenced an its elements are returned.</p> </dd> 
<dt>io_to_glob $thing</dt> 
<dd>If the filehandle is an unblessed glob returns it as is, otherwise returns a new glob which is tied to delegate to the OO interface. <p>This lets you use most of the builtins without the method syntax:</p>  <pre>    my $fh = io_to_glob($some_kind_of_OO_handle);
    while ( defined( my $line = &lt;$fh&gt; ) ) {
        ...
    }
    </pre> </dd>
</dl> <h3>Misc functions</h3>
<dl> 
<dt>io_prototype %callbacks</dt> 
<dd>Given a key-value pair list of named callbacks, constructs an IO::Handle::Prototype::Fallback object with those callbacks. <p>For example:</p>  <pre>    my $io = io_prototype print =&gt; sub {
        my $self = shift;
        no warnings 'uninitialized';
        $string .= join($,, @_) . $\;
    };
    $io-&gt;say(&quot;Hello&quot;); # $string now has &quot;Hello\n&quot;
    </pre> <p>See IO::Handle::Prototype::Fallback for more details.</p> </dd> 
<dt>is_real_fh $io</dt> 
<dd>Returns true if the IO handle probably could be passed to something like AnyEvent::Handle which would break encapsulation. <p>Checks for the following conditions:</p> </dd>
</dl> <ul> <li>The handle has a reftype of either a &quot;GLOB&quot; with an &quot;IO&quot; slot, or is an &quot;IO&quot; itself.</li> <li>The handle's &quot;fileno&quot; method returns a positive number, corresponding to a filedescriptor.</li> <li>The &quot;fileno&quot; builtin returns the same thing as &quot;fileno&quot; invoked as a method.</li>
</ul> <p>If these conditions hold the handle is <i>probably</i> OK to work with using the IO builtins directly, or passing the filedescriptor to C land, instead of by invoking methods on it.</p> <h2>SEE ALSO</h2>
<p>IO::Handle, FileHandle, IO::String, perlio, &quot;open&quot; in perlfunc</p> <h2>VERSION CONTROL</h2>
<p>&lt;http://github.com/nothingmuch/io-handle-util&gt;</p> <h2>AUTHOR</h2>
<p>Yuval Kogman</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<pre>        Copyright (c) 2009 Yuval Kogman. All rights reserved
        This program is free software; you can redistribute
        it and/or modify it under the same terms as Perl itself.
</pre>
