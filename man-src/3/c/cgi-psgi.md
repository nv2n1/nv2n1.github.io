---
title: "CGI::PSGI(3)"
name: "cgi-psgi"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-psgi/"
description: "CGI::PSGI – Adapt CGI.pm to the PSGI protocol"
---

<p>CGI::PSGI – Adapt CGI.pm to the PSGI protocol</p> <h2>SYNOPSIS</h2>
<pre><code>  use CGI::PSGI;
  my $app = sub {
      my $env = shift;
      my $q = CGI::PSGI-&gt;new($env);
      return [ $q-&gt;psgi_header, [ $body ] ];
  };</code></pre><h2>DESCRIPTION</h2>
<p>This module is for web application framework developers who currently uses CGI to handle query parameters, and would like for the frameworks to comply with the PSGI protocol.</p>
<p>Only slight modifications should be required if the framework is already collecting the body content to print to STDOUT at one place (rather using the print-as-you-go approach).</p>
<p>On the other hand, if you are an &quot;end user&quot; of CGI.pm and have a CGI script that you want to run under PSGI web servers, this module might not be what you want. Take a look at CGI::Emulate::PSGI instead.</p>
<p>Your application, typically the web application framework adapter should update the code to do &quot;CGI::PSGI-&gt;new($env)&quot; instead of &quot;CGI-&gt;new&quot; to create a new CGI object. (This is similar to how CGI::Fast object is initialized in a FastCGI environment.)</p> <h2>INTERFACES SUPPORTED</h2>
<p>Only the object-oriented interface of CGI.pm is supported through CGI::PSGI. This means you should always create an object with &quot;CGI::PSGI-&gt;new($env)&quot; and should call methods on the object.</p>
<p>The function-based interface like &quot;use CGI ':standard'&quot; does not work with this module.</p> <h2>METHODS</h2>
<p>CGI::PSGI adds the following extra methods to CGI.pm:</p> <h3>env</h3>
<pre>  $env = $cgi-&gt;env;
</pre>
<p>Returns the PSGI environment in a hash reference. This allows CGI.pm-based application frameworks such as CGI::Application to access PSGI extensions, typically set by Plack Middleware components.</p>
<p>So if you enable Plack::Middleware::Session, your application and plugin developers can access the session via:</p>

<pre>  $cgi-&gt;env-&gt;{'plack.session'}-&gt;get(&quot;foo&quot;);
</pre>
<p>Of course this should be coded carefully by checking the existence of &quot;env&quot; method as well as the hash key &quot;plack.session&quot;.</p> <h3>psgi_header</h3>
<pre> my ($status_code, $headers_aref) = $cgi-&gt;psgi_header(%args);
</pre>
<p>Works like CGI.pm's <b>header()</b>, but the return format is modified. It returns an array with the status code and arrayref of header pairs that PSGI requires.</p>
<p>If your application doesn't use &quot;$cgi-&gt;header&quot;, you can ignore this method and generate the status code and headers arrayref another way.</p> <h3>psgi_redirect</h3>
<pre> my ($status_code, $headers_aref) = $cgi-&gt;psgi_redirect(%args);
</pre>
<p>Works like CGI.pm's <b>redirect()</b>, but the return format is modified. It returns an array with the status code and arrayref of header pairs that PSGI requires.</p>
<p>If your application doesn't use &quot;$cgi-&gt;redirect&quot;, you can ignore this method and generate the status code and headers arrayref another way.</p> <h2>LIMITATIONS</h2>
<p>Do not use CGI::Pretty or something similar in your controller. The module messes up CGI's DIY autoloader and breaks CGI::PSGI (and potentially other) inheritance.</p> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt;</p>
<p>Mark Stosberg &lt;mark@summersault.com&gt;</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>CGI, CGI::Emulate::PSGI</p>
