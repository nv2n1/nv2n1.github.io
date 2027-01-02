---
title: "CGI::Emulate::PSGI(3)"
name: "cgi-emulate-psgi"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-emulate-psgi/"
description: "CGI::Emulate::PSGI – PSGI adapter for CGI"
---

<p>CGI::Emulate::PSGI – PSGI adapter for CGI</p> <h2>SYNOPSIS</h2>
<pre><code>    my $app = CGI::Emulate::PSGI-&gt;handler(sub {
        # Existing CGI code
    });</code></pre><h2>DESCRIPTION</h2>
<p>This module allows an application designed for the CGI environment to run in a PSGI environment, and thus on any of the backends that PSGI supports.</p>
<p>It works by translating the environment provided by the PSGI specification to one expected by the CGI specification. Likewise, it captures output as it would be prepared for the CGI standard, and translates it to the format expected for the PSGI standard using CGI::Parse::PSGI module.</p> <h2>CGI.pm</h2>
<p>If your application uses CGI, be sure to cleanup the global variables in the handler loop yourself, so:</p>

<pre>    my $app = CGI::Emulate::PSGI-&gt;handler(sub {
        use CGI;
        CGI::initialize_globals();
        my $q = CGI-&gt;new;
        # ...
    });
</pre>
<p>Otherwise previous request variables will be reused in the new requests.</p>
<p>Alternatively, you can install and use CGI::Compile from CPAN and compiles your existing CGI scripts into a sub that is perfectly ready to be converted to PSGI application using this module.</p>

<pre>  my $sub = CGI::Compile-&gt;compile(&quot;/path/to/script.cgi&quot;);
  my $app = CGI::Emulate::PSGI-&gt;handler($sub);
</pre>
<p>This will take care of assigning a unique namespace for each script etc. See CGI::Compile for details.</p>
<p>You can also consider using CGI::PSGI but that would require you to slightly change your code from:</p>

<pre>  my $q = CGI-&gt;new;
  # ...
  print $q-&gt;header, $output;
</pre>
<p>into:</p>

<pre>  use CGI::PSGI;
  my $app = sub {
      my $env = shift;
      my $q = CGI::PSGI-&gt;new($env);
      # ...
      return [ $q-&gt;psgi_header, [ $output ] ];
  };
</pre>
<p>See CGI::PSGI for details.</p> <h2>METHODS</h2>
<dl> 
<dt>handler</dt> 
<dd> <pre>  my $app = CGI::Emulate::PSGI-&gt;handler($code);
    </pre> <p>Creates a PSGI application code reference out of CGI code reference.</p> </dd> 
<dt>emulate_environment</dt> 
<dd> <pre>  my %env = CGI::Emulate::PSGI-&gt;emulate_environment($env);
    </pre> <p>Creates an environment hash out of PSGI environment hash. If your code or framework just needs an environment variable emulation, use this method like:</p>  <pre>  local %ENV = (%ENV, CGI::Emulate::PSGI-&gt;emulate_environment($env));
  # run your application
    </pre> <p>If you use &quot;handler&quot; method to create a PSGI environment hash, this is automatically called in the created application.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Tokuhiro Matsuno &lt;tokuhirom@cpan.org&gt;</p>
<p>Tatsuhiko Miyagawa</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2009-2010 by tokuhirom.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p> <h2>SEE ALSO</h2>
<p>PSGI CGI::Compile CGI::PSGI Plack CGI::Parse::PSGI</p>
