---
title: "CGI::Application::Plugin::Authentication::Driver::CDBI(3)"
name: "cgi-application-plugin-authentication-driver-cdbi"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-plugin-authentication-driver-cdbi/"
description: "THIS MODULE IS UNSUPPORTED! YOU CAN ADOPT IT IF YOU LIKE IT! WRITE TO modules@perl.org IF YOU WANT TO MAINTAIN IT."
---

<p>THIS MODULE IS UNSUPPORTED! YOU CAN ADOPT IT IF YOU LIKE IT! WRITE TO modules@perl.org IF YOU WANT TO MAINTAIN IT.</p>
<p>CGI::Application::Plugin::Authentication::Driver::CDBI - Class::DBI Authentication Driver</p> <h2>VERSION</h2>
<p>Version 0.03</p>
<p>THIS MODULE IS UNSUPPORTED! YOU CAN ADOPT IT IF YOU LIKE IT! WRITE TO modules@perl.org IF YOU WANT TO MAINTAIN IT.</p> <h2>SYNOPSIS</h2>
<pre><code>  use base qw(CGI::Application);
  use CGI::Application::Plugin::Authentication;
  __PACKAGE__-&gt;authen-&gt;config(
    DRIVER =&gt; [ 'CDBI',
      CLASS   =&gt; 'My::CDBI::Users',
      FIELD_METHODS =&gt; [qw(user MD5:passphrase)]
    ],
    CREDENTIALS =&gt; [qw(auth_username auth_password)],
  );</code></pre><h2>DESCRIPTION</h2>
<p>This Authentication driver uses the Class::DBI module to allow you to authenticate against any Class::DBI class.</p> <h2>PARAMETERS</h2>
<p>The Class::DBI authentication driver accepts the following required parameters.</p> <h3>CLASS (required)</h3>
<p>Specifies the Class::DBI class to use for authentication. This class must be loaded prior to use.</p> <h3>FIELD_METHODS (required)</h3>
<p>FIELD_METHODS is an arrayref of the methods in the Class::DBI class specified by CLASS to be used during authentication. The order of these methods needs to match the order of the CREDENTIALS. For example, if CREDENTIALS is set to:</p>

<pre>  CREDENTIALS =&gt; [qw(auth_user auth_domain auth_password)]
</pre>
<p>Then FIELD_METHODS must be set to:</p>

<pre>  FIELD_METHODS =&gt; [qw(userid domain password)]
</pre>
<p>FIELD_METHODS supports filters as specified by CGI::Application::Plugin::Authentication::Driver</p> <h2>METHODS</h2> <h3>verify_credentials</h3>
<p>This method will test the provided credentials against the values found in the database, according to the Driver configuration.</p> <h2>SEE ALSO</h2>
<p>CGI::Application::Plugin::Authentication::Driver, CGI::Application::Plugin::Authentication, <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Shawn Sorichetti, &quot;&lt;ssoriche@coloredblocks.net&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-cgi-application-plugin-authentication-driver-cdbi@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=CGI-Application-Plugin-Authentication-Driver-CDBI&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Special thanks to Cees Hek for writing CGI::Application::Plugin::Authentication and his assistance in writing this module.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>THIS MODULE IS UNSUPPORTED! YOU CAN ADOPT IT IF YOU LIKE IT! WRITE TO modules@perl.org IF YOU WANT TO MAINTAIN IT.</p>
<p>Copyright 2005 Shawn Sorichetti, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
