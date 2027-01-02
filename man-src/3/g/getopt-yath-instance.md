---
title: "Getopt::Yath::Instance(3)"
name: "getopt-yath-instance"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getopt-yath-instance/"
description: "Getopt::Yath::Instance – An instance of options."
---

<p>Getopt::Yath::Instance – An instance of options.</p> <h2>DESCRIPTION</h2>
<p>This does the real work for Getopt::Yath under the hood. It is probably better not to use this directly.</p> <h2>SYNOPSIS</h2>
<p>Do not use this directly. The user interface you should be looking at is Getopt::Yath.</p><h2>METHODS</h2>
<dl> 
<dt>$state = $instance-&gt;process_args(\@argv, %params)</dt> 
<dd>Parse the given argument list according to the defined options. Returns a Getopt::Yath::State object containing &quot;settings&quot;, &quot;skipped&quot;, &quot;remains&quot;, &quot;stop&quot;, &quot;cleared&quot;, &quot;modules&quot;, and &quot;env&quot; accessors. See Getopt::Yath for the full list of parameters and Getopt::Yath::State for the returned object.</dd> 
<dt>$option = $instance-&gt;add_option(%option_spec)</dt> 
<dd>Add a new option to this instance. The %option_spec is passed directly to &quot;create&quot; in Getopt::Yath::Option.</dd> 
<dt>$instance-&gt;add_post_process($weight, $applicable, $callback)</dt> 
<dd>Register a post-processing callback. $weight controls ordering (lower runs first), $applicable is an optional coderef filter, and $callback is the coderef to run after parsing.</dd> 
<dt>$instance-&gt;include($other_instance)</dt> 
 
<dt>$instance-&gt;include($other_instance, \@list)</dt> 
<dd>Merge options and post-processors from another instance into this one. If &quot;\@list&quot; is provided, only options whose title, field, or name appears in the list are included.</dd> 
<dt>$text = $instance-&gt;docs($format, %params)</dt> 
<dd>Generate documentation for all applicable options. $format must be 'cli' or 'pod'. Params may include:</dd>
</dl> <dl> 
<dt>head =&gt; $level</dt> 
<dd>Heading level for POD output (e.g., 2 for &quot;=head2&quot;).</dd> 
<dt>group =&gt; $group_name</dt> 
<dd>Only show options from the specified group.</dd> 
<dt>settings =&gt; $settings</dt> 
<dd>An Getopt::Yath::Settings object used to evaluate option applicability.</dd> 
<dt>applicable =&gt; $bool</dt> 
<dd>If true, include all options regardless of their applicability filter.</dd> 
<dt>color =&gt; $bool</dt> 
<dd>Enable or disable ANSI color in CLI output. Defaults to true if color is available and STDOUT is a terminal.</dd>
</dl> 
<dl> 
<dt>$map = $instance-&gt;<b>option_map()</b></dt> 
 
<dt>$map = $instance-&gt;option_map(\@options)</dt> 
<dd>Returns a hashref mapping all option forms (e.g., &quot;--verbose&quot;, &quot;-v&quot;, &quot;--no-verbose&quot;) to their Getopt::Yath::Option objects. Also includes a &quot;custom_match&quot; key with an arrayref of custom match coderefs. Results are cached unless an explicit option list is provided.</dd> 
<dt>$groups = $instance-&gt;<b>option_groups()</b></dt> 
<dd>Returns a hashref of group names defined by the current options. Results are cached.</dd> 
<dt>$bool = $instance-&gt;have_group($name)</dt> 
<dd>Returns true if any option defines the given group name.</dd> 
<dt>$instance-&gt;set_category_sort_map(%map)</dt> 
<dd>Set the sort ordering for documentation categories. See &quot;category_sort_map&quot; in Getopt::Yath.</dd> 
<dt>$options = $instance-&gt;<b>options()</b></dt> 
<dd>Returns the arrayref of Getopt::Yath::Option objects registered in this instance.</dd>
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
