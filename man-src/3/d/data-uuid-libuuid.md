---
title: "Data::UUID::LibUUID(3)"
name: "data-uuid-libuuid"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-uuid-libuuid/"
description: "Data::UUID::LibUUID – uuid.h based UUID generation (versions 2 and 4 depending on platform)"
---

<p>Data::UUID::LibUUID – uuid.h based UUID generation (versions 2 and 4 depending on platform)</p> <h2>SYNOPSIS</h2>
<pre><code>    use Data::UUID::LibUUID;
    my $uuid = new_uuid_string();</code></pre><h2>DESCRIPTION</h2>
<p>This module provides bindings for libuuid shipped with e2fsprogs or uuid-dev on debian, and also works with the system <i>uuid.h</i> on darwin.</p> <h2>EXPORTS</h2>
<dl> 
<dt>new_uuid_string $version</dt> 
 
<dt>new_uuid_binary $version</dt> 
<dd>Returns a new UUID in string (dash separated hex) or binary (16 octets) format. <p>$version can be either 2, or 4 and defaults to whatever the underlying implementation prefers.</p> <p>Version 1 is timestamp/MAC based UUIDs, like Data::UUID provides. They reveal time and host information, so they may be considered a security risk.</p> <p>Version 2 is described here &lt;http://www.opengroup.org/onlinepubs/9696989899/chap5.htm#tagcjh_08_02_01_01&gt;. It is similar to version 1 but considered more secure.</p> <p>Version 4 is based just on random data. This is not guaranteed to be high quality random data, but usually is supposed to be.</p> <p>On MacOS X &quot;getpid&quot; is called before UUID generation, to ensure UUIDs are unique accross forks. Behavior on other platforms may vary.</p> </dd> 
<dt>uuid_to_binary $str_or_bin</dt> 
<dd>Converts a UUID from string or binary format to binary format. <p>Returns undef on a non UUID argument.</p> </dd> 
<dt>uuid_to_string $str_or_bin</dt> 
<dd>Converts a UUID from string or binary format to string format. <p>Returns undef on a non UUID argument.</p> </dd> 
<dt>uuid_eq $str_or_bin, $str_or_bin</dt> 
<dd>Checks if two UUIDs are equivalent. Returns true if they are, or false if they aren't. <p>Returns undef on non UUID arguments.</p> </dd> 
<dt>uuid_compare $str_or_bin, $str_or_bin</dt> 
<dd>Returns -1, 0 or 1 depending on the lexicographical order of the UUID. This works like the &quot;cmp&quot; builtin. <p>Returns undef on non UUID arguments.</p> </dd> 
<dt>new_dce_uuid_string</dt> 
 
<dt>new_dce_uuid_binary</dt> 
<dd>These two subroutines are a little hackish in that they take no arguments but also do not validate the arguments, so they can be abused as methods:  <pre>    package MyFoo;
    use Data::UUID::LibUUID (
        new_dce_uuid_string =&gt; { -as &quot;generate_uuid&quot; },
    );
    sub yadda {
        my $self = shift;
        my $id = $self-&gt;generate_uuid;
    }
    </pre> <p>This allows the ID generation code to be subclassed, but still keeps the hassle down to a minimum. DCE is UUID version two specification.</p> </dd> 
<dt>ascending_ident</dt> 
<dd>Creates a lexically ascending identifier containing a UUID, high resolution timestamp, and a counter. <p>This is not a UUID (it's longer), but if you can store variable length identifier (and exposing the system clock is not an issue) they can be used to create an identifier that is both universally unique, and lexically increasing.</p> <p>Note that while the identifiers are universally unique, there is no universal ordering (that would require synchronization), so identifiers generated on different machines or even different process/thread could have IDs which interleave.</p> </dd>
</dl> <h2>TODO</h2>
<dl> 
<dt>•</dt> 
<dd>Consider bundling libuuid for when no system &quot;uuid.h&quot; exists.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Data::GUID, Data::UUID, UUID, &lt;http://e2fsprogs.sourceforge.net/&gt;</p> <h2>VERSION CONTROL</h2>
<p>This module is maintained using Darcs. You can get the latest version from &lt;http://nothingmuch.woobling.org/code&gt;, and use &quot;darcs send&quot; to commit changes.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT</h2>
<pre>    Copyright (c) 2008 Yuval Kogman. All rights reserved
    This program is free software; you can redistribute
    it and/or modify it under the same terms as Perl itself.
</pre>
