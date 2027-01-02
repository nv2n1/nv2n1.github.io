---
title: "Parse::Netstat(3)"
name: "parse-netstat"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-netstat/"
description: "Parse::Netstat – Parse the output of \"netstat\" command"
---

<p>Parse::Netstat – Parse the output of &quot;netstat&quot; command</p> <h2>VERSION</h2>
<p>This document describes version 0.150 of Parse::Netstat (from Perl distribution Parse-Netstat), released on 2022-12-04.</p> <h2>SYNOPSIS</h2>
<pre><code> use Parse::Netstat qw(parse_netstat);
 my $res = parse_netstat(output =&gt; join("", `netstat -anp`), flavor=&gt;'linux');</code></pre><h2>FUNCTIONS</h2> <h3>parse_netstat</h3>
<p>Usage:</p>

<pre> parse_netstat(%args) -&gt; [$status_code, $reason, $payload, \%result_meta]
</pre>
<p>Parse the output of &quot;netstat&quot; command.</p>
<p>This utility support several flavors of netstat. The default flavor is &quot;linux&quot;. Use &quot;--flavor&quot; to select which flavor you want.</p>
<p>Since different flavors provide different fields and same-named fields might contain data in different format, and also not all kinds of possible output from a single flavor are supported, please see the sample parse output for each flavor (in corresponding &quot;Parse::Netstat::*&quot; per-flavor module) you want to use and adjust accordingly.</p>
<p>This function is not exported by default, but exportable.</p>
<p>Arguments ('*' denotes required arguments):</p>
<ul> <li><b>flavor</b> =&gt; <i>str</i> (default: &quot;linux&quot;) <p>Flavor of netstat.</p> </li> <li><b>output</b>* =&gt; <i>str</i> <p>Output of netstat command.</p> <p>This utility only parses program's output. You need to invoke &quot;netstat&quot; on your own.</p> </li> <li><b>tcp</b> =&gt; <i>bool</i> (default: 1) <p>Parse TCP connections.</p> </li> <li><b>udp</b> =&gt; <i>bool</i> (default: 1) <p>Parse UDP connections.</p> </li> <li><b>unix</b> =&gt; <i>bool</i> (default: 1) <p>Parse Unix socket connections.</p> </li>
</ul>
<p>Returns an enveloped result (an array).</p>
<p>First element ($status_code) is an integer containing HTTP-like status code (200 means OK, 4xx caller error, 5xx function error). Second element ($reason) is a string containing error message, or something like &quot;OK&quot; if status is 200. Third element ($payload) is the actual result, but usually not present when enveloped result is an error response ($status_code is not 2xx). Fourth element (%result_meta) is called result metadata and is optional, a hash that contains extra information, much like how HTTP response headers provide additional metadata.</p>
<p>Return value: (any)</p> <h2>HOMEPAGE</h2>
<p>Please visit the project's homepage at &lt;https://metacpan.org/release/Parse-Netstat&gt;.</p> <h2>SOURCE</h2>
<p>Source repository is at &lt;https://github.com/perlancar/perl-Parse-Netstat&gt;.</p> <h2>SEE ALSO</h2>
<p>Parse::Netstat::* for per-flavor notes and sample outputs.</p>
<p>parse-netstat from App::ParseNetstat is a CLI for this module.</p> <h2>AUTHOR</h2>
<p>perlancar &lt;perlancar@cpan.org&gt;</p> <h2>CONTRIBUTOR</h2>
<p>Steven Haryanto &lt;stevenharyanto@gmail.com&gt;</p> <h2>CONTRIBUTING</h2>
<p>To contribute, you can send patches by email/via RT, or send pull requests on GitHub.</p>
<p>Most of the time, you don't need to build the distribution yourself. You can simply modify the code, then test via:</p>

<pre> % prove -l
</pre>
<p>If you want to build the distribution (e.g. to try to install it locally on your system), you can install Dist::Zilla, Dist::Zilla::PluginBundle::Author::PERLANCAR, Pod::Weaver::PluginBundle::Author::PERLANCAR, and sometimes one or two other Dist::Zilla- and/or Pod::Weaver plugins. Any additional steps required beyond that are considered a bug and can be reported to me.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022, 2017, 2015, 2014, 2012, 2011 by perlancar &lt;perlancar@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Parse-Netstat&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p>
