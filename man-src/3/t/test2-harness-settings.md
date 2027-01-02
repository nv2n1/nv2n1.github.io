---
title: "Test2::Harness::Settings(3)"
name: "test2-harness-settings"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-harness-settings/"
description: "Test2::Harness::Settings – Configuration settings for Test2::Harness."
---

<p>Test2::Harness::Settings – Configuration settings for Test2::Harness.</p> <h2>DESCRIPTION</h2>
<p>This module represents the options provided at the command line. Each option has a prefix, and each prefix can be accessed from the settings.</p> <h2>SYNOPSIS</h2>
<pre><code>    # You will rarely if ever need to construct settings yourself, usually a
    # component of Test2::Harness will expose them to you.
    my $settings = $thing-&gt;settings;
    # All prefixes have a method generated for them via AUTOLOAD
    my $display = $settings-&gt;display;
    # You can also use the prefix method
    my $display = $settings-&gt;prefix('display');
    # The prefix can be used in a similar way
    my $verbose = $settings-&gt;display-&gt;verbose;</code></pre><p>See Test2::Harness::Settings::Prefix for more details on how to use the prefixes.</p><h2>METHODS</h2>
<p>Note that any prefix that does not conflict with the predefined methods can be accessed via AUTOLOAD generating the methods as needed.</p>
<dl> 
<dt>$settings-&gt;define_prefix($prefix_name)</dt> 
<dd>This is used to create a prefix.</dd> 
<dt>$bool = $settings-&gt;check_prefix($prefix_name)</dt> 
<dd>This is used to check if a prefix is defined or not.</dd> 
<dt>$prefix = $settings-&gt;prefix($prefix_name)</dt> 
 
<dt>$prefix = $settings-&gt;$prefix_name</dt> 
<dd>This will retrieve a prefix if it exists. If the prefix is not defined this will throw an exception. If you are unsure if a prefix exists use &quot;$settings-&quot;check_prefix($prefix_name)&gt;.</dd> 
<dt>$thing = $settings-&gt;build($prefix_name, $class, @args)</dt> 
<dd>This will create an instance of $class passing the key/value pairs from the specified prefix as arguments. Additional arguments can be provided in @args.</dd> 
<dt>$hashref = $settings-&gt;<b>TO_JSON()</b></dt> 
<dd>This method allows settings to be serialized into JSON.</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2-Harness can be found at <i>http://github.com/Test-More/Test2-Harness/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2020 Chad Granum &lt;exodist7@gmail.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
