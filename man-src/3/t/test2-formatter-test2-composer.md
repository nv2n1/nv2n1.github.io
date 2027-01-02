---
title: "Test2::Formatter::Test2::Composer(3)"
name: "test2-formatter-test2-composer"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-formatter-test2-composer/"
description: "Test2::Formatter::Test2::Composer – Compose output components from event facets"
---

<p>Test2::Formatter::Test2::Composer – Compose output components from event facets</p> <h2>DESCRIPTION</h2>
<p>This is used by Test2::Formatter::Test2 to turn events into output components. This logic lives here instead of in the formatter because it is also used by Test2::Harness::UI. Other tools may also find this conversion useful.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::Formatter::Test2::Composer;
    # Note, all methods are class methods, this is just here for convenience.
    my $comp = Test2::Formatter::Test2::Composer-&gt;new();
    my $out = $comp-&gt;render_one_line($event);
    my ($facet_name, $tag_string, $text_for_humans) = @$out;
    ...
    for my $line ($comp-&gt;render_verbose($event)) {
        my ($facet_name, $tag_string, $text_for_humans) = @$line;
        ...,
    }</code></pre><h2>METHODS</h2>
<p>All methods are class methods, but they also work just fine on a blessed instance. There is no benefit to a blessed instance, but you can create one for convenience if it makes you more comfortable.</p>
<dl> 
<dt>$inst = $class-&gt;<b>new()</b></dt> 
<dd>Create a blessed instance. This is here for convenience only. All methods are class methods.</dd> 
<dt>$arrayref = $class-&gt;render_one_line($event)</dt> 
 
<dt>$arrayref = $class-&gt;render_one_line(\%facet_data)</dt> 
<dd> <pre>    my $out = $comp-&gt;render_one_line($event);
    my ($facet_name, $tag_string, $text_for_humans) = @$out;
    </pre> <p>This will return a single line of output from the event, even if the event would normally return multiple lines.</p> <p>In order of priority:</p> </dd>
</dl> <dl> 
<dt>Custom 'render' facet</dt> 
 
<dt>Control 'halt' facet (bail-out)</dt> 
 
<dt>Assertion (pass/fail)</dt> 
 
<dt>Error message</dt> 
 
<dt>Plan</dt> 
 
<dt>Info (note/diag)</dt> 
 
<dt>Timing data</dt> 
 
<dt>About</dt> 

</dl> 
<dl> 
<dt>@lines = $class-&gt;render_verbose($event, %control_params)</dt> 
 
<dt>@lines = $class-&gt;render_verbose(\%facet_data, %control_params)</dt> 
<dd>This will verbosely render any event. The %control_params are passed directly to render_control() and are not used for anything else.  <pre>    for my $line ($comp-&gt;render_verbose($event)) {
        my ($facet_name, $tag_string, $text_for_humans) = @$line;
        ...,
    }
    </pre> </dd> 
<dt>@lines = $class-&gt;render_super_verbose($event)</dt> 
 
<dt>@lines = $class-&gt;render_super_verbose(\%facet_data)</dt> 
<dd>This is even more verbose than render_verbose() because it produces output lines even for facets that should normally not be seen, things that would usually be considered noise. <p>This is mainly useful for tools that allow deep inspection of log files.</p> </dd>
</dl> <h3>FACET RENDERERS</h3>
<p>With exception of render_control() these are all the same. These all take &quot;\%facet_data&quot; as their only argument, and return a list of line-arrayrefs &quot;[$facet, $tag, $text_for_humans]&quot;.</p>
<dl> 
<dt>@lines = $class-&gt;render_control(\%facet_data, super_verbose =&gt; $bool)</dt> 
<dd>This specific one is special in that it can take an extra argument. This argument is used to toggle between super_verbose and regular verbosity. No other facet renderer needs this toggle. If omitted it defaults to not being super verbose.</dd> 
<dt>@lines = $class-&gt;render_launch(\%facet_data)</dt> 
 
<dt>@lines = $class-&gt;render_start(\%facet_data)</dt> 
 
<dt>@lines = $class-&gt;render_exit(\%facet_data)</dt> 
 
<dt>@lines = $class-&gt;render_end(\%facet_data)</dt> 
 
<dt>@lines = $class-&gt;render_brief(\%facet_data)</dt> 
 
<dt>@lines = $class-&gt;render_plan(\%facet_data)</dt> 
 
<dt>@lines = $class-&gt;render_assert(\%facet_data)</dt> 
 
<dt>@lines = $class-&gt;render_amnesty(\%facet_data)</dt> 
 
<dt>@lines = $class-&gt;render_debug(\%facet_data)</dt> 
 
<dt>@lines = $class-&gt;render_info(\%facet_data)</dt> 
 
<dt>@lines = $class-&gt;render_about(\%facet_data)</dt> 
 
<dt>@lines = $class-&gt;render_errors(\%facet_data)</dt> 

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
