---
title: "CGI::Application::Plugin::FillInForm(3)"
name: "cgi-application-plugin-fillinform"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-plugin-fillinform/"
description: "CGI::Application::Plugin::FillInForm – integrate with HTML::FillInForm"
---

<p>CGI::Application::Plugin::FillInForm – integrate with HTML::FillInForm</p> <h2>SYNOPSIS</h2>
<pre><code>    use CGI::Application::Plugin::FillInForm (qw/fill_form/);
    my $t = $self-&gt;load_tmpl('farm.html');
    $t-&gt;param( organic =&gt; 'less_pesticides' );
    return $self-&gt;fill_form( \$t-&gt;output );</code></pre><h2>DESCRIPTION</h2>
<p>This plugin provides a mix-in method to make using HTML::FillInForm more convenient.</p> <h3><b>fill_form()</b></h3>
<pre> # fill an HTML form with data in a hashref or from an object with with a param() method
 my $filled_html = $self-&gt;fill_form($html, $data);
 # ...or fill from a list of data sources
 # (each item in the list can be either a hashref or an object)
 my $filled_html = $self-&gt;fill_form($html, [$user, $group, $query]);
 # ...or default to getting data from $self-&gt;query()
 my $filled_html = $self-&gt;fill_form($html);
 # extra fields will be passed on through:
 my $filled_html = $self-&gt;fill_form($html, undef, fill_password =&gt; 0 );
</pre>
<p>This method provides an easier syntax for calling HTML::FillInForm, and an intelligent default of using $self-&gt;<b>query()</b> as the default data source.</p>
<p>By default, the mode param (usually 'rm') of every data source will be ignored. This prevents accidently clobbering your run mode for the next page, which may be stored in a hidden field.</p>
<p><b></b><b>$html</b><b></b> must be a scalarref, or a reference to a scalarref. <b></b><b>$filled_html</b><b></b> will be a reference to a string.</p>
<p>Because this method only loads HTML::FillInForm if it's needed, it should be reasonable to load it in a base class and always have it available:</p>

<pre>  use CGI::Application::Plugin::FillInForm (qw/fill_form/);
</pre> <h2>AUTHORS</h2>
<pre> Cees Hek published the first draft on the CGI::App wiki
 Mark Stosberg, C&lt;&lt; &lt;mark@summersault.com&gt; &gt;&gt; polished it for release.
 Michael Graham, C&lt;&lt; &lt;mag-perl@occamstoothbrush.com&gt; &gt;&gt; added tests and some new features.
 The module is now co-maintained by Mark and Michael.
</pre> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-cgi-application-plugin-fillinform@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>CONTRIBUTING</h2>
<p>Patches, questions and feedback are welcome. This project is managed using the darcs source control system ( http://www.darcs.net/ ). My darcs archive is here: http://mark.stosberg.com/darcs_hive/cap-fif/</p> <h2>Copyright &amp; License</h2>
<p>Copyright 2005 Mark Stosberg, All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
