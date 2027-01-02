---
title: "Getopt::Yath::Settings::Group(3)"
name: "getopt-yath-settings-group"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getopt-yath-settings-group/"
description: "Getopt::Yath::Settings::Group – Representation of an option group."
---

<p>Getopt::Yath::Settings::Group – Representation of an option group.</p> <h2>DESCRIPTION</h2>
<p>This is used by Getopt::Yath::Settings to represent parsed group settings.</p> <h2>SYNOPSIS</h2>
<pre><code>    my $parsed = parse_options(\@ARGV, ...);
    my $settings = $parsed-&gt;settings;
    my $value = $settings-&gt;GROUP-&gt;OPTION;
    # Or
    my $value = $settings-&gt;group('GROUP')-&gt;option('OPTION');
    # Or
    my $value = $settings-&gt;maybe('GROUP' =&gt; 'OPTION', $default);
    if ($group = $settings-&gt;check_group('GROUP')) {
        # We have the specified group
    }</code></pre><h2>METHODS</h2>
<dl> 
<dt>%options = $group-&gt;all</dt> 
<dd>Get all options, key/value pairs.</dd> 
<dt>$bool = $group-&gt;check_option($option_name)</dt> 
<dd>Check if an option exists.</dd> 
<dt>$value = $group-&gt;option($option_name)</dt> 
 
<dt>$value = $group-&gt;option($option_name, $value)</dt> 
 
<dt>$group-&gt;option($option_name) = $value</dt> 
<dd>Get/set an option.</dd> 
<dt>$group-&gt;create_option($option_name, $value)</dt> 
<dd>Create the specified option.</dd> 
<dt>$ref = $group-&gt;option_ref($option_name)</dt> 
 
<dt>$ref = $group-&gt;option_ref($option_name, $create)</dt> 
<dd>Get a reference to the value of the specified option. Optionally create it if it does not exist.  <pre>    my $ref = $group-&gt;option_ref('foo');
    $$ref = 'I am setting the option value';
    </pre> </dd> 
<dt>$value = $group-&gt;delete_option($option_name)</dt> 
 
<dt>$value = $group-&gt;remove_option($option_name)</dt> 
<dd>Delete an option, returning the value it used to have.</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Getopt-Yath can be found at &lt;http://github.com/Test-More/Getopt-Yath/&gt;.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist7@gmail.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://dev.perl.org/licenses/&gt;</p>
