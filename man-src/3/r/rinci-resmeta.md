---
title: "Rinci::resmeta(3)"
name: "rinci-resmeta"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rinci-resmeta/"
description: "Rinci::resmeta – Function/method result metadata"
---

<p>Rinci::resmeta – Function/method result metadata</p> <h2>SPECIFICATION VERSION</h2>
<pre> 1.1
</pre> <h2>VERSION</h2>
<p>This document describes version 1.1.104 of Rinci::resmeta (from Perl distribution Rinci), released on 2023-09-30.</p> <h2>INTRODUCTION</h2>
<p>This document describes metadata for function/method result. This specification is part of Rinci. Please do a read up on it first, if you have not already done so.</p> <h2>SPECIFICATION</h2>
<p>There are currently several properties being used:</p> <h3>cmdline.*</h3>
<p>Interpreted by Perinci::CmdLine. See its documentation for more detail.</p> <h3>content_type</h3>
<p>Value: str* (MIME content type)</p>
<p>Can be used to describe the MIME content type of result. Example enveloped result (in Perl):</p>

<pre> [200, &quot;OK&quot;, &quot;...&quot;, {content_type =&gt; &quot;image/jpeg&quot;}]
</pre>
<p>See also &quot;Properties: func_content_type.*&quot;.</p>
<p>Note: borrowed from HTTP.</p> <h3>func.*</h3>
<p>Value: any.</p>
<p>These properties allow function to return extra results. Usually done to avoid breaking format of existing result (to maintain API compatibility). The attributes after &quot;func.&quot; is up to the respective function. An example is the get_args_from_argv() function in the Perinci::Sub::GetArgs::Argv Perl module. The function returns $args but from v0.26 it also wants to give hints about whether or not there are missing arguments. It can do this via &quot;func.missing_arg&quot; result metadata. Some other examples (in Perl):</p>

<pre> # result from check_user()
 [200, &quot;OK&quot;, 1,         # 1 means valie
 {
     &quot;func.detail&quot; =&gt; { # detailed check result
         last_login      =&gt; '2021-01-21T01:55:40Z',
         password_secure =&gt; 1,
         quota_exceeded  =&gt; 0,
     },
 }]
</pre> <h3>func_content_type.*</h3>
<p>Value: str* (MIME content type)</p>
<p>Can be used to describe the MIME content type of each extra result. Example (in Perl):</p>

<pre> func.attachment =&gt; '...',
 func_content_type.attachment =&gt; 'image/jpeg',
</pre>
<p>See also &quot;Property: content_type&quot;.</p> <h3>len</h3>
<p>Value: int*</p>
<p>The &quot;len&quot;, &quot;part_start&quot; and &quot;part_len&quot; properties specifies the range of data when function sends partial result. Suppose your function is returning a partial content of a large file where total file size is 24500000 bytes and the returned content is from bytes 10000000 to 15000000, then &quot;len&quot; is 24500000, &quot;part_len&quot; is 5000000, and &quot;part_start&quot; is 10000000. When returning partial content, status will be 206.</p> <h3>location</h3>
<p>Value: str* (URL)</p>
<p>Can be used to specify that the content is elsewhere. Used in combination with 301 or 302 result status. Example (in Perl):</p>

<pre> # result from a function that generates a chart
 [301, &quot;Moved&quot;, undef, {content_type =&gt; &quot;image/jpeg&quot;, location=&gt;&quot;file:/tmp/asd9uxzw.png&quot;}]
</pre>
<p>Note: borrowed from HTTP.</p> <h3>logs</h3>
<p>Value: array[hash]</p>
<p>Store log of events happening to this result, stored chronologically (older first). Each log should be a hash which should have at least the following keys: &quot;time&quot; (Unix timestamp), &quot;type&quot; (string).</p>
<p>Normally, the first element of the log will contain information about who produced the result and where/when. It has the &quot;type&quot; key with the value of &quot;create&quot;. It should be a hash with the following keys:</p>
<ul> <li>package <p>Package (namespace) where this result is produced.</p> </li> <li>file <p>File name where the result is created. Might be a relative or absolute path.</p> </li> <li>line <p>Line number where the result is created.</p> </li> <li>func <p>Function name where this result is produced.</p> </li> <li>stack_trace <p>Optional, a stack trace. In Perl this can be produced by using &lt;&lt; [<b><a href="/docs/linux/man/1-caller/">caller</a></b>(1), <b>caller</b>(2), ...] &gt;&gt;.</p> </li>
</ul> <h3>part_len</h3>
<p>Value: int*</p>
<p>See &quot;Property: len&quot;</p> <h3>part_start</h3>
<p>Value: int*</p>
<p>See &quot;Property: len&quot;.</p> <h3>perm_err</h3>
<p>Value: bool</p>
<p>Indicate that error is permanent (instead of temporary/transient). This is to provide a feature like that found in SMTP/POP protocol, where 4xx codes indicate transient errors and 5xx permanent ones.</p> <h3>prev</h3>
<p>Value: any</p>
<p>Store &quot;previous result&quot;. Result MUST be enveloped. Usually useful when tracing errors, especially in conjunction with &quot;logs&quot;: when reporting error that results from a call to another function, the original result can be set here, to preserve information. See Perinci::Sub::Util's err() for a convenience function for this, and Perinci::CmdLine's way of displaying it.</p>
<p>Example:</p>

<pre> sub f1 {
     ...
     if (error) { return [500, &quot;Can't f1: blah&quot;] }
     ...
 }
 sub f2 {
     ...
     my $res = f1(...);
     if ($res is error) { return [500, &quot;Can't f2&quot;, undef, {prev=&gt;$res}] }
     ...
 }
 sub f3 {
     ...
     my $res = f1(...);
     if ($res is error) { return [500, &quot;Can't f3&quot;, undef, {prev=&gt;$res}] }
 }
</pre> <h3>results</h3>
<p>Value: array*</p>
<p>When a function returns an error response (in particular status 207, but other statuses can also use this), it can put detailed errors here. For example, a function which processed 5 items wanted to report that 2 items were successfully processed but the rest 3 failed:</p>

<pre> [207, &quot;Multistatus&quot;, undef, {
      results =&gt; [
          {status=&gt;200, message=&gt;&quot;OK&quot;, item_id=&gt;1},
          {status=&gt;403, message=&gt;&quot;Forbidden&quot;, item_id=&gt;2},
          {status=&gt;404, message=&gt;&quot;Not found&quot;, item_id=&gt;3},
          {status=&gt;500, message=&gt;&quot;Failed&quot;, item_id=&gt;4},
          {status=&gt;200, message=&gt;&quot;OK&quot;, item_id=&gt;5},
      ],
  }]
</pre>
<p>Each result is a hash to be able to store &quot;status&quot;, &quot;message&quot;, as well as additional data like &quot;item_id&quot; or whatever the function wants.</p>
<p>Another example, a function wants to give information on what arguments fail validation:</p>

<pre> [400, &quot;Some arguments fail validation&quot;, undef, {
      results =&gt; [
          {status=&gt;400, arg=&gt;&quot;name&quot;, message=&gt;&quot;Missing&quot;},
          {status=&gt;400, arg=&gt;&quot;location/street&quot;, message=&gt;&quot;Missing&quot;},
          {status=&gt;400, arg=&gt;&quot;age&quot;, message=&gt;&quot;Must be numbers only&quot;},
          {status=&gt;400, arg=&gt;&quot;password&quot;, is_warning=&gt;1,
           message=&gt;&quot;Should be longer than 4 characters&quot;}, # warning only
      ],
 }]
</pre> <h3>schema</h3>
<p>Value: sah::schema</p>
<p>Describe result's schema. Has lower precedence than schema from function metadata's result property.</p> <h3>stream</h3>
<p>Value: bool*</p>
<p>If set to true, signify that result is an output stream. Usually in implementations the result will be a filehandle or an object with &quot;getline&quot; or &quot;getitem&quot; methods, where caller can then fetch data from it.</p> <h3>caption</h3>
<p>Value: str*</p>
<p>Optional.</p> <h3>undo_data</h3>
<p>Value: any</p>
<p>(DEPRECATED) Explained in &quot;undo&quot; feature section in Rinci::function.</p>  <h2>HOMEPAGE</h2>
<p>Please visit the project's homepage at &lt;https://metacpan.org/release/Rinci&gt;.</p> <h2>SOURCE</h2>
<p>Source repository is at &lt;https://github.com/perlancar/perl-Rinci&gt;.</p> <h2>SEE ALSO</h2>
<p>Rinci</p> <h2>AUTHOR</h2>
<p>perlancar &lt;perlancar@cpan.org&gt;</p> <h2>CONTRIBUTING</h2>
<p>To contribute, you can send patches by email/via RT, or send pull requests on GitHub.</p>
<p>Most of the time, you don't need to build the distribution yourself. You can simply modify the code, then test via:</p>

<pre> % prove -l
</pre>
<p>If you want to build the distribution (e.g. to try to install it locally on your system), you can install Dist::Zilla, Dist::Zilla::PluginBundle::Author::PERLANCAR, Pod::Weaver::PluginBundle::Author::PERLANCAR, and sometimes one or two other Dist::Zilla- and/or Pod::Weaver plugins. Any additional steps required beyond that are considered a bug and can be reported to me.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2023, 2022, 2021, 2020, 2019, 2018, 2017, 2016, 2015, 2014, 2013, 2012 by perlancar &lt;perlancar@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Rinci&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p>
