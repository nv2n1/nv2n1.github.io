---
title: "Getopt::Yath::Settings(3)"
name: "getopt-yath-settings"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getopt-yath-settings/"
description: "Getopt::Yath::Settings – Representation of parsed command line options."
---

<p>Getopt::Yath::Settings – Representation of parsed command line options.</p> <h2>DESCRIPTION</h2>
<p>When you parse command line options using Getopt::Yath an instance of this data structure is included in the returned structure.</p> <h2>SYNOPSIS</h2>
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
<dt>$group = $settings-&gt;GROUP</dt> 
<dd>If a group exists, there will be a -&gt;GROUP method for it.</dd> 
<dt>$value = $settings-&gt;maybe($group_name, $option_name)</dt> 
 
<dt>$value = $settings-&gt;maybe($group_name, $option_name, $default_value)</dt> 
<dd>If the group and option both exist and are defined return the value, otherwise return the default.</dd> 
<dt>$group = $settings-&gt;check_group($group_name)</dt> 
<dd>Check if the group exists, if so return it.</dd> 
<dt>$group = $settings-&gt;group($group_name)</dt> 
 
<dt>$group = $settings-&gt;group($group_name, $vivify)</dt> 
<dd>Get the specified group. If $vivify is true it will create the group if it does not already exist. <p>Throws an exception if the group does not exist and vivify is not specified.</p> </dd> 
<dt>$group = $settings-&gt;create_group($group_name)</dt> 
 
<dt>$group = $settings-&gt;create_group($group_name, %group_construction_args)</dt> 
 
<dt>$group = $settings-&gt;create_group($group_name, \%group_construction_args)</dt> 
<dd>Create or replace the specified group.</dd> 
<dt>$group = $settings-&gt;delete_group($group_name)</dt> 
<dd>Delete the specified group. Also returns a reference to the now deleted group.</dd>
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
