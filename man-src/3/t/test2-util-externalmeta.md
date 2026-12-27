---
title: "Test2::Util::ExternalMeta(3)"
name: "test2-util-externalmeta"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-util-externalmeta/"
description: "Test2::Util::ExternalMeta – Allow third party tools to safely attach meta-data to your instances."
---

<p>Test2::Util::ExternalMeta – Allow third party tools to safely attach meta-data to your instances.</p> <h2>DESCRIPTION</h2>
<p>This package lets you define a clear, and consistent way to allow third party tools to attach meta-data to your instances. If your object consumes this package, and imports its methods, then third party meta-data has a safe place to live.</p> <h2>SYNOPSIS</h2>
<pre><code>    package My::Object;
    use strict;
    use warnings;
    use Test2::Util::ExternalMeta qw/meta get_meta set_meta delete_meta/;
    ...</code></pre><p>Now to use it:</p><pre><code>    my $inst = My::Object-&gt;new;
    $inst-&gt;set_meta(foo =&gt; 'bar');
    my $val = $inst-&gt;get_meta('foo');</code></pre><h2>WHERE IS THE DATA STORED?</h2>
<p>This package assumes your instances are blessed hashrefs, it will not work if that is not true. It will store all meta-data in the &quot;_meta&quot; key on your objects hash. If your object makes use of the &quot;_meta&quot; key in its underlying hash, then there is a conflict and you cannot use this package.</p> <h2>EXPORTS</h2>
<dl> 
<dt>$val = $obj-&gt;meta($key)</dt> 
 
<dt>$val = $obj-&gt;meta($key, $default)</dt> 
<dd>This will get the value for a specified meta $key. Normally this will return &quot;undef&quot; when there is no value for the $key, however you can specify a $default value to set when no value is already set.</dd> 
<dt>$val = $obj-&gt;get_meta($key)</dt> 
<dd>This will get the value for a specified meta $key. This does not have the $default overhead that meta() does.</dd> 
<dt>$val = $obj-&gt;delete_meta($key)</dt> 
<dd>This will remove the value of a specified meta $key. The old $val will be returned.</dd> 
<dt>$obj-&gt;set_meta($key, $val)</dt> 
<dd>Set the value of a specified meta $key.</dd>
</dl> <h2>META-KEY RESTRICTIONS</h2>
<p>Meta keys must be defined, and must be true when used as a boolean. Keys may not be references. You are free to stringify a reference &quot;$ref&quot; for use as a key, but this package will not stringify it for you.</p> <h2>SOURCE</h2>
<p>The source code repository for Test2 can be found at &lt;https://github.com/Test-More/test-more/&gt;.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;https://dev.perl.org/licenses/&gt;</p>
