---
title: "Catalyst::View::Mason(3)"
name: "catalyst-view-mason"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-view-mason/"
description: "Catalyst::View::Mason – Mason View Class"
---

<p>Catalyst::View::Mason – Mason View Class</p> <h2>SYNOPSIS</h2>
<pre><code>    # use the helper
    script/create.pl view Mason Mason
    # lib/MyApp/View/Mason.pm
    package MyApp::View::Mason;
    use base 'Catalyst::View::Mason';
    __PACKAGE__-&gt;config(use_match =&gt; 0);
    1;
    $c-&gt;forward('MyApp::View::Mason');</code></pre><h2>DESCRIPTION</h2>
<p>Want to use a Mason component in your views? No problem! Catalyst::View::Mason comes to the rescue.</p> <h2>EXAMPLE</h2>
<p>From the Catalyst controller:</p>

<pre>    $c-&gt;stash-&gt;{name} = 'Homer'; # Pass a scalar
    $c-&gt;stash-&gt;{extra_info} = {
               last_name =&gt; 'Simpson',
               children =&gt; [qw(Bart Lisa Maggie)]
    }; # A ref works too
</pre>
<p>From the Mason template:</p>

<pre>    &lt;%args&gt;
    $name
    $extra_info
    &lt;/%args&gt;
    &lt;p&gt;Your name is &lt;strong&gt;&lt;% $name %&gt; &lt;% $extra_info-&gt;{last_name} %&gt;&lt;/strong&gt;
    &lt;p&gt;Your children are:
    &lt;ul&gt;
    % foreach my $child (@{$extra_info-&gt;{children}}) {
    &lt;li&gt;&lt;% $child %&gt;&lt;/li&gt;
    % }
    &lt;/ul&gt;
</pre> <h2>METHODS</h2> <h3>new($app, \%config)</h3> <h3>get_component_path</h3>
<p>Returns the component path from $c-&gt;stash-&gt;{template} or $c-&gt;request-&gt;match or $c-&gt;action (depending on the use_match setting).</p> <h3>process</h3>
<p>Renders the component specified in $c-&gt;stash-&gt;{template} or $c-&gt;request-&gt;match or $c-&gt;action (depending on the use_match setting) to $c-&gt;response-&gt;body.</p>
<p>Note that the component name must be absolute, or is converted to absolute (i.e., a / is added to the beginning if it doesn't start with one).</p>
<p>Mason global variables $base, $c, and $name are automatically set to the base, context, and name of the app, respectively.</p> <h3>render($c, $component_path, \%args)</h3>
<p>Renders the given template and returns output, or a HTML::Mason::Exception object upon error.</p>
<p>The template variables are set to %$args if $args is a hashref, or $c-&gt;stash otherwise.</p>
<p><i>config</i></p>
<p>This allows you to to pass additional settings to the HTML::Mason::Interp constructor or to set the options as below:</p>
<dl> 
<dt>&quot;template_extension&quot;</dt> 
<dd>This string is appended (if present) to &quot;$c-&gt;action&quot; when generating a template path. <p>Defaults to an empty string.</p> <p>Example: &quot;template_extension =&gt; '.html'&quot;</p> </dd> 
<dt>&quot;always_append_template_extension&quot;</dt> 
<dd>Set this to a true value if you want &quot;template_extension&quot; to be appended to the component path even if it was explicitly set. <p>Defaults to 0.</p> <p>Example: &quot;always_append_template_extension =&gt; 1&quot;</p> </dd> 
<dt>&quot;use_match&quot;</dt> 
<dd>Use &quot;$c-&gt;request-&gt;match&quot; instead of &quot;$c-&gt;action&quot; to determine which template to use if &quot;$c-&gt;stash-&gt;{template}&quot; isn't set. This option is deprecated and exists for backward compatibility only. <p>Currently defaults to 0. Old code should set this to 1 to avoid breakage.</p> <p>Example: &quot;use_match =&gt; 0&quot;</p> </dd>
</dl>
<p>The default HTML::Mason::Interp config options are as follows:</p>
<dl> 
<dt>&quot;comp_root&quot;</dt> 
<dd>&quot;$app-&gt;config-&gt;root&quot;</dd> 
<dt>&quot;data_dir&quot;</dt> 
<dd>&quot;File::Spec-&gt;catdir( File::Spec-&gt;tmpdir, sprintf('%s_%d_mason_data_dir', $app, $&lt;) )&quot;</dd> 
<dt>&quot;allow_globals&quot;</dt> 
<dd>&quot;qw/$c $name $base/&quot; <p>If you add additional allowed globals those will be appended to the list of default globals.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Catalyst, HTML::Mason, &quot;Using Mason from a Standalone Script&quot; in HTML::Mason::Admin</p> <h2>AUTHORS</h2>
<dl> 
<dt>Andres Kievsky &quot;ank@cpan.org&quot;</dt> 
 
<dt>Sebastian Riedel &quot;sri@cpan.org&quot;</dt> 
 
<dt>Marcus Ramberg</dt> 
 
<dt>Florian Ragwitz &quot;rafl@debian.org&quot;</dt> 
 
<dt>Justin Hunter &quot;justin.d.hunter@gmail.com&quot;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005 - 2009 the Catalyst::View::Mason &quot;AUTHORS&quot; as listed above.</p>
<p>This program is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
