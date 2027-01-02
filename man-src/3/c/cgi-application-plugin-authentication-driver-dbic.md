---
title: "CGI::Application::Plugin::Authentication::Driver::DBIC(3)"
name: "cgi-application-plugin-authentication-driver-dbic"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-plugin-authentication-driver-dbic/"
description: "CGI::Application::Plugin::Authentication::Driver::DBIC – DBIx::Class Authentication Driver"
---

<p>CGI::Application::Plugin::Authentication::Driver::DBIC – DBIx::Class Authentication Driver</p> <h2>VERSION</h2>
<p>Version 0.02</p> <h2>SYNOPSIS</h2>
<pre><code> use base qw(CGI::Application);
 use CGI::Application::Plugin::Authentication;
    
 __PACKAGE__-&gt;authen-&gt;config( 
     DRIVER =&gt; [ 
        'DBIC',
        SCHEMA =&gt; My::DBIC-&gt;connect($dsn), # or existing $schema object
        CLASS =&gt; 'Users', # = My::DBIC::Users
        FIELD_METHODS =&gt; [qw(user MD5:passphrase)]
     ],
     CREDENTIALS =&gt; [qw(auth_username auth_password)],
 );</code></pre><h2>DESCRIPTION</h2>
<p>This Authentication driver uses the DBIx::Class module to allow you to authenticate against any <i>DBIx::Class</i> class.</p> <h2>PARAMETERS</h2>
<p>The <i>DBIx::Class</i> authentication driver accepts the following required parameters.</p>
<dl> 
<dt>SCHEMA (required)</dt> 
<dd>Specifies the <i>DBIx::Class::Schema</i> object to use for authentication. This class must be loaded prior to use.</dd> 
<dt>CLASS (required)</dt> 
<dd>Specifies the <i>DBIx::Class</i> class within the schema which contains authentication information.</dd> 
<dt>FIELD_METHODS (required)</dt> 
<dd>FIELD_METHODS is an arrayref of the methods in the <i>DBIx::Class</i> class specified by CLASS to be used during authentication. The order of these methods needs to match the order of the CREDENTIALS. For example, if CREDENTIALS is set to:  <pre>  CREDENTIALS =&gt; [qw(auth_user auth_domain auth_password)]
    </pre> <p>Then FIELD_METHODS must be set to:</p>  <pre>  FIELD_METHODS =&gt; [qw(userid domain password)]
    </pre> <p>FIELD_METHODS supports filters as specified by CGI::Application::Plugin::Authentication::Driver</p> </dd>
</dl> <h2>METHODS</h2> <h3>verify_credentials</h3>
<p>This method will test the provided credentials against the values found in the database, according to the Driver configuration.</p> <h2>SEE ALSO</h2>
<p>CGI::Application::Plugin::Authentication::Driver, CGI::Application::Plugin::Authentication, <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-cgi-application-plugin-authentication-driver-dbic at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=CGI-Application-Plugin-Authentication-Driver-DBIC&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc CGI::Application::Plugin::Authentication::Driver::DBIC
</pre>
<p>You can also look for information at:</p>
<ul> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/CGI-Application-Plugin-Authentication-Driver-DBIC&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/CGI-Application-Plugin-Authentication-Driver-DBIC&gt;</p> </li> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=CGI-Application-Plugin-Authentication-Driver-DBIC&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/CGI-Application-Plugin-Authentication-Driver-DBIC&gt;</p> </li>
</ul> <h2>THANKS</h2>
<p>Cees Hek for <i>CGI::Application::Plugin::Authentication</i></p>
<p>Shawn Sorichetti for <i>CGI::Application::Plugin::Authentication::Driver::CDBI</i> which this module is shamelessly copied from.</p> <h2>AUTHOR</h2>
<p>Jaldhar H. Vyas, &quot;&lt;jaldhar at braincells.com&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007, Consolidated Braincells Inc., all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
