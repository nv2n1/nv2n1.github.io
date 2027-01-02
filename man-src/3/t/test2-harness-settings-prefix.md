---
title: "Test2::Harness::Settings::Prefix(3)"
name: "test2-harness-settings-prefix"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-harness-settings-prefix/"
description: "Test2::Harness::Settings::Prefix – Abstraction of a settings category, aka prefix."
---

<p>Test2::Harness::Settings::Prefix – Abstraction of a settings category, aka prefix.</p> <h2>DESCRIPTION</h2>
<p>This class represents a settings category (prefix).</p> <h2>SYNOPSIS</h2>
<pre><code>    # You will rarely if ever need to construct settings yourself, usually a
    # component of Test2::Harness will expose them to you.
    my $settings = $thing-&gt;settings;
    my $display = $settings-&gt;display;
    # Once you have your prefix you can read data from it:
    my $verbose = $display-&gt;verbose;
    # If you dislike autoload methods you can use the 'field' method:
    my $verbose = $display-&gt;field('verbose');
    # You can also change values:
    $display-&gt;field(verbose =&gt; 1);
    # You can also use the autoloaded method as an lvalue, but this breaks on
    # perls older than 5.16, so it is not used internally, and you should only
    # use it if you know you will never need an older perl:
    $display-&gt;verbose = 1;</code></pre><h2>METHODS</h2>
<p>Note that any field that does not conflict with the predefined methods can be accessed via AUTOLOAD generating the methods as needed.</p>
<dl> 
<dt>$scalar_ref = $prefix-&gt;vivify_field($field_name)</dt> 
<dd>This will force a field into existance. It returns a scalar reference to the field which can be used to set the value:  <pre>    my $vref = $display-&gt;vivify_field('verbose');    # Create or find field
    ${$vref} = 1;                                    # set verbosity to 1
    </pre> </dd> 
<dt>$bool = $prefix-&gt;check_field($field_name)</dt> 
<dd>Check if a field is defined or not.</dd> 
<dt>$val = $prefix-&gt;field($field_name)</dt> 
 
<dt>$val = $prefix-&gt;$field_name</dt> 
 
<dt>$prefix-&gt;field($field_name, $val)</dt> 
 
<dt>$prefix-&gt;$field_name = $val</dt> 
<dd>Retrieve or set the value of the specified field. This will throw an exception if the field does not exist. <p><b>Note</b>: The lvalue form &quot;$prefix-&gt;$field_name = $val&quot; breaks on perls older then 5.16.</p> </dd> 
<dt>$thing = $prefix-&gt;build($class, @args)</dt> 
<dd>This will create an instance of $class passing the key/value pairs from the prefix as arguments. Additional arguments can be provided in @args.</dd> 
<dt>$hashref = $prefix-&gt;<b>TO_JSON()</b></dt> 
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
