---
title: "Test2::Util::UUID(3)"
name: "test2-util-uuid"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-util-uuid/"
description: "Test2::Util::UUID – Utils for generating UUIDs under Test2."
---

<p>Test2::Util::UUID – Utils for generating UUIDs under Test2.</p> <h2>DESCRIPTION</h2>
<p>This module provides a consistent UUID source for all of Test2.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::Util::UUID qw/gen_uuid looks_like_uuid uuid2bin bin2uuid/;
    my $uuid = gen_uuid;
    my $bin = bin2uuid($uuid);
    my $uuid_again = uuid2bin($uuid);</code></pre><h2>UNDER THE HOOD</h2>
<p>One of the following modules will be used under the hood, they are listed here in order of preference.</p>
<dl> 
<dt>UUID &gt;= 0.35</dt> 
<dd>When possible this module will use the UUID cpan module, but it must be version 0.35 or greater to avoid a fork related bug. It will generate version 7 UUIDs as they are most suitible for database entry.</dd> 
<dt>Data::UUID::MT</dt> 
<dd>Data::UUID::MT is the second choice for UUID generation. With this module version 4 UUIDs are generated as they are fairly usable in databases.</dd> 
<dt>UUID::Tiny - slow</dt> 
<dd>UUID::Tiny is used if the previous 2 are not available. This module is pure perl and thus could be slower than the others. Version 4 UUIDs are generated when this module is used. <p>A warning will be issued with this module. You can surpress the warning with either the $TEST2_UUID_NO_WARN environment variable or the &quot;warn =&gt; 0&quot; import argument.</p> </dd> 
<dt>Data::UUID - Not Suitible for Databases</dt> 
<dd>This is the last resort module. This generates UUIDs fast, but they are of a type/version that is not suitible for database keys. <p>A warning will be issued with this module. You can surpress the warning with either the $TEST2_UUID_NO_WARN environment variable or the &quot;warn =&gt; 0&quot; import argument.</p> </dd>
</dl> <h3>CONTROLLING WARNINGS</h3>
<p><i>AT IMPORT</i></p>

<pre>    use Test2::Util::UUID 'gen_uuid', warn =&gt; 0;
</pre>
<p>Passing in &quot;warn =&gt; 0&quot; will disable the warnings normally issued when using UUID::Tiny or Data::UUID as a backend.</p> <h3>SELECTING A BACKEND</h3>
<p><i>AT IMPORT</i></p>
<p>If you wish to override the order and specify which backend to use you may do so by listing them during import prefixed with ':'.</p>

<pre>    use Test2::Util::UUID 'gen_uuid', backends =&gt; [':UUID', ':UUID::Tiny'];
</pre>
<p>The above will try the UUID module first, followed by the UUID::Tiny module. It will not try Data::UUID::MT or Data::UUID.</p>
<p><b>Note:</b> You must include these import arguments anywhere you import this module, otherwise the other imports will use the default list, resulting in different places using different UUIDs.</p>
<p><i>THE </i><i>$TEST2_UUID_BACKEND</i><i> ENV VAR</i></p>
<p>Setting the $TEST2_UUID_BACKEND env var to one of the backends, or a comma seperated list will override the default list for all imports. It will <b>NOT</b> override imports that specify their own lists.</p> <h2>EXPORTS</h2>
<dl> 
<dt>$uuid = <b>gen_uuid()</b></dt> 
<dd>Generate a UUID, always normalized to upper case.</dd> 
<dt>$uuid_or_undef = looks_like_uuid($UUID)</dt> 
<dd>Checks if the provided value looks like a UUID. Make sure it is defined, 36 characters long, has dashes, and only contains 0-9 a-f and dash (case insensitive). <p>Returns the input value if it looks like a UUID, otherise it returns undef.</p> </dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2-Plugin-UUID can be found at <i>https://github.com/Test-More/Test2-Plugin-UUID/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
