---
title: "CGI::Parse::PSGI(3)"
name: "cgi-parse-psgi"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-parse-psgi/"
description: "CGI::Parse::PSGI – Parses CGI output and creates PSGI response out of it"
---

<p>CGI::Parse::PSGI – Parses CGI output and creates PSGI response out of it</p> <h2>DESCRIPTION</h2>
<pre>  use CGI::Parse::PSGI qw(parse_cgi_output);
  my $output = YourApp-&gt;run;
  my $psgi_res = parse_cgi_output(\$output);
</pre>
<p>An option hash can also be passed:</p>

<pre>  my $psgi_res = parse_cgi_output(\$output, \%options);
</pre> <h2>SYNOPSIS</h2>
<p>CGI::Parse::PSGI exports one function "parse_cgi_output" that takes a filehandle or a reference to a string to read a CGI script output, and creates a PSGI response (an array reference containing status code, headers and a body) by reading the output.</p><p>Use CGI::Emulate::PSGI if you have a CGI code not the output, which takes care of automatically parsing the output, using this module, from your callback code.</p><h2>OPTIONS</h2>
<p>As mentioned above, &quot;parse_cgi_output&quot; can accept an options hash as the second argument.</p>
<p>Currently the options available are:</p>
<dl> 
<dt>&quot;ignore_status_line&quot;</dt> 
<dd>A boolean value, defaulting to 0 (false). If true, the status in the HTTP protocol line is not used to set the default status in absence of a status header.</dd>
</dl>
<p>The options can be supplied to earlier versions, and will be ignored without error. Hence you can preserve legacy behaviour like this:</p>

<pre>    parse_cgi_output(\$output, {ignore_status_line =&gt; 1});
</pre>
<p>This will ensure that if the script output includes an edge case like this:</p>

<pre>    HTTP/1.1 666 SNAFU
    Content-Type: text/plain
    This should be OK!
</pre>
<p>then the old behaviour of ignoring the status line and returning 200 is preserved.</p> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa</p> <h2>SEE ALSO</h2>
<p>CGI::Emulate::PSGI</p>
