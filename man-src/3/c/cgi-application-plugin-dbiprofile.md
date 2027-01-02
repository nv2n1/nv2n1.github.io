---
title: "CGI::Application::Plugin::DBIProfile(3)"
name: "cgi-application-plugin-dbiprofile"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-plugin-dbiprofile/"
description: "CGI::Application::Plugin::DBIProfile – DBI profiling plugin"
---

<p>CGI::Application::Plugin::DBIProfile – DBI profiling plugin</p> <h2>SYNOPSIS</h2>
<pre><code>    # Set env in apache or in perl.
    $ENV{DBI_PROFILE} = '2/CGI::Application::Plugin::DBIProfile::Driver';
    use CGI::Application::Plugin::DevPopup;
    use CGI::Application::Plugin::DBIProfile;
    The rest of your application follows
    ...</code></pre><h2>INSTALLATION</h2>
<p>To install this module, run the following commands:</p>

<pre>    perl Makefile.PL
    make 
    make test
    make install
</pre> <h2>DESCRIPTION</h2>
<p>CGI::Application::Plugin::DBIProfile provides popup (using CAP::DevPopup if available) holding DBI Profile information (see DBI::Profile, DBI::ProfileDumper). It will output both graphed output and a DBI::ProfileDumper report.</p> <h2>CONFIGURATION</h2>
<p>To enable, set the DBI_PROFILE environment variables. For example</p>
<dl> 
<dt>in apache config for cgi</dt> 
<dd> <pre>    SetVar DBI_PROFILE 2/CGI::Application::Plugin::DBIProfile::Driver
    SetVar CAP_DBIPROFILE_EXEC 1
    </pre> </dd> 
<dt>in apache config for mod_perl</dt> 
<dd> <pre>    PerlSetVar DBI_PROFILE 2/CGI::Application::Plugin::DBIProfile::Driver
    PerlSetVar CAP_DBIPROFILE_EXEC 1
    </pre> </dd> 
<dt>in your CAP module</dt> 
<dd> <pre>    BEGIN {
        $ENV{DBI_PROFILE} = '2/CGI::Application::Plugin::DBIProfile::Driver';
        $ENV{CAP_DBIPROFILE_EXEC} = 1;
    }
    </pre> </dd>
</dl>
<p>If you disable it, be sure to unset the DBI_PROFILE env var, as it will continue to accumulate stats regardless of the setting of CAP_DBIPROFILE_EXEC, you just won't see them.</p> <h3>MODES OF OPERATION</h3>
<p>It has two modes of opperation; per-request or per-process. In a CGI environment, there is no difference.</p>
<dl> 
<dt>per-request - this is the default.</dt> 
 
<dt>per-process - set the following env var to a true value.</dt> 
<dd> <pre>    CAP_DBIPROFILE_PERPROCESS 1
    </pre> </dd>
</dl>
<p>Under mod_perl, the per-request setup will show the DBI Profile specific to each page hit. The per-process setup will show the DBI Profile that has accumulated for the life of the apache process you are hitting.</p>
<p>Please note, running under the per-process setting can cause your memory usage to grow significantly, as the profile data is never cleared.</p> <h3>GRAPHING PLUGINS</h3>
<p>The default graphing module is CGI::Application::Plugin::DBIProfile::Graph::HTML, which generates a minimal inline HTML graph. To change which graphing plugin is used, it's just another environment variable (no need to set this if you like the default).</p>

<pre>    CAP_DBIPROFILE_GRAPHMODULE Your::Graph::Module::Name
</pre>
<p>Please see CGI::Application::Plugin::DBIProfile::Graph::HTML for information on writing new graph modules.</p> <h2>TODO</h2>
<p>Tests. None exist at this time.</p>
<p>Other graphing plugins (Plotr, Open Flash Chart, GraphML using Graph::Easy).</p>
<p>Add checks to be sure $dbh-&gt;{Profile} isn't disabled (probably better in ::Driver).</p> <h2>REQUIREMENTS</h2>
<dl> 
<dt>Data::JavaScript</dt> 
 
<dt>IO::Scalar</dt> 
 
<dt>HTML::Template</dt> 

</dl>
<p>Optional:</p>
<ul> <li>GD::Graph <p>For CGI::Application::Plugin::DBIProfile::Graph::GDGraphInline support.</p> </li> <li>SVG::TT::Graph <p>For CGI::Application::Plugin::DBIProfile::Graph::SVGTT support.</p> </li> <li>HTML::BarGraph <p>For CGI::Application::Plugin::DBIProfile::Graph::HTMLBarGraph support.</p> </li>
</ul> <h2>SEE ALSO</h2>
<dl> 
<dt>CGI::Application</dt> 
 
<dt>CGI::Application::Plugin::DevPopup</dt> 
 
<dt>CGI::Application::Plugin::DBIProfile::Data</dt> 
 
<dt>CGI::Application::Plugin::DBIProfile::Driver</dt> 
 
<dt>CGI::Application::Plugin::DBIProfile::Graph::HTML</dt> 
 
<dt>CGI::Application::Plugin::DBIProfile::Graph::HTML::Horizontal</dt> 
 
<dt>CGI::Application::Plugin::DBIProfile::Graph::HTMLBarGraph</dt> 
 
<dt>CGI::Application::Plugin::DBIProfile::Graph::GDGraphInline</dt> 
 
<dt>CGI::Application::Plugin::DBIProfile::Graph::SVGTT</dt> 

</dl> <h2>SPECIAL THANKS</h2>
<p>To Sam Tregar, for the original codebase on which this was based, and DBI::ProfileDumper itself.</p> <h2>AUTHOR</h2>
<pre>    Sam Tregar, C&lt;&lt; &lt;sam@tregar.com&gt; &gt;&gt;
    Joshua I Miller, C&lt;&lt; &lt;unrtst@cpan.org&gt; &gt;&gt;
</pre> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to bug-cgi-application-plugin-dbiprofile@rt.cpan.org, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=CGI-Application-Plugin-DBIProfile&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007 Joshua Miller, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
