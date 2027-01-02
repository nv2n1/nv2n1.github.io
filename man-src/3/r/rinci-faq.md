---
title: "Rinci::FAQ(3)"
name: "rinci-faq"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rinci-faq/"
description: "Rinci::FAQ – FAQ on Rinci"
---

<p>Rinci::FAQ – FAQ on Rinci</p> <h2>VERSION</h2>
<p>This document describes version 1.1.104 of Rinci::FAQ (from Perl distribution Rinci), released on 2023-09-30.</p> <h2>FAQ</h2> <h3>Rinci::function</h3>
<ul> <li>Why do you make enveloped result an array instead of hash? <p>For example, a hash-based enveloped result can be something like:</p>  <pre> {status=&gt;200, message=&gt;&quot;OK&quot;, result=&gt;42, meta1=&gt;..., meta2=&gt;...}
    </pre> <p>This has the benefit of a single container, but I picked array because of the brevity for simple cases (which are the majority), e.g.:</p>  <pre> [200]        # versus {status=&gt;200}
 [200, &quot;OK&quot;]  # versus {status=&gt;200, message=&gt;&quot;OK&quot;}
    </pre> <p>When handling enveloped result, the array version is also shorter:</p>  <pre> if ($res-&gt;[0] == 200) { ... }
 # versus: if ($res-&gt;{status} == 200) { ... }
 print &quot;Error $res-&gt;[0] - $res-&gt;[1]&quot;;
 # versus: print &quot;Error $res-&gt;{status} - $res-&gt;{message}&quot;;
    </pre> <p>The hash version is more obvious for first-time reader, but after just some amount of time, &quot;$res-&gt;[0]&quot;, &quot;$res-&gt;[1]&quot; will become obvious if you use it consistently.</p> <p>As a bonus, arrays are faster and more space-efficient than hashes.</p> </li> <li>How do you indicate transient/temporary vs permanent errors? <p>Some protocols, like SMTP or POP, defines 4xx codes as temporary errors and 5xx as permanent ones. This gives clue to clients whether to retry or not. HTTP, which Rinci is modelled after, does not provide such distinction to its status codes. However, Rinci defines a &quot;perm_err&quot; result metadata that can be used for such purpose, e.g.:</p>  <pre> [500, &quot;Can't submit mail, we are being blocked by RBL&quot;, undef,
  {perm_err=&gt;0}]
 [500, &quot;Can't submit mail, destination address does not exist&quot;, undef,
  {perm_err=&gt;1}]
    </pre> </li> <li>How to handle binary data? <p>To accept binary data, you can set one or more arguments as having the schema type &quot;buf&quot; (instead of &quot;str&quot;):</p>  <pre> args =&gt; {
     data =&gt; { schema =&gt; 'buf*', req=&gt;1 },
 }
    </pre> <p>To return binary data, you can set result's schema type to &quot;buf&quot;, e.g.:</p>  <pre> result =&gt; { schema =&gt; 'buf*' }
    </pre> <p>For handling binary data when writing Perl-based command-line applications, see Perinci::CmdLine::Manual::Examples.</p> </li> <li>How to accept partial data? <p>First, set an argument property &quot;partial&quot; to true to signify that this argument accept partial value. You can then call with special arguments &quot;-arg_len&quot;, &quot;-arg_part_start&quot;, &quot;-arg_part_len&quot;. See Rinci::function for more details. Riap::HTTP can also do this via HTTP Content-Range.</p> </li> <li>How to accept streaming input? <p>Many program environments (like in Unix) have the concept of standard input. Rinci provides a thin abstraction over this. You can set the argument property &quot;stream&quot; to true. This way, in most implementation like in Perl, your function will receive the argument value as filehandle which it can then read from. See &quot;partial&quot; property in &quot;args&quot; function metadata property in Rinci::function for an example.</p> <p>Your function can also read from standard input directly, but this means you cannot use conveniences like the &quot;cmdline_src&quot;, where the command-line framework can supply an argument value for you from various sources including standard input and/or files.</p> </li> <li>How to produce streaming output? <p>Many program environments (like in Unix) have the concept of standard output. To produce output stream, you can set result metadata property &quot;stream&quot; to true. And then in the result you can put a filehandle or an object that responds to getline/getitem methods.</p> </li> <li>What is the difference between accepting partial data and streaming input? <p>If a function accepts partial data, to send a large data without taking up too much memory, a caller needs to break the data into several parts and call the function several times, each with a different part.</p> <p>If a function accepts a stream input, to send a large data a caller can send a filehandle/iterator object from which the function can read the data iteratively.</p> <p>Stream input is easier and simpler for the function writer to write. A caller also only needs to call the function once instead of multiple times. However, there is no resume capability.</p> <p>On the other hand, partial input data is easier to implement with Riap::HTTP, as it maps rather closely to HTTP Content-Range.</p> <p>If you are uploading a large data over a network to a function, partial input data is preferred because of its ease to work with HTTP and its resume ability.</p> <p>However, if input is really a stream (i.e. unknown/infinite length), then streaming input is the option to use.</p> </li> <li>What is the difference between returning partial result and streaming output? <p>If a function can return partial result, to retrieve a large result from a function a caller can calls several times and each time request to retrieve parts of result.</p> <p>If a function returns output stream, a caller can then retrieve data from the stream iteratively.</p> <p>Output stream is easier to handle by the caller. The caller also only needs to call once instead of multiple times. However, there is no resume capability.</p> <p>On the other hand, partial result is easier to implement with Riap::HTTP, as it maps rather closely to HTTP Content-Range.</p> <p>If you are retrieving a large data over a network from a function, partial result is preferred because of its ease to work with HTTP</p> </li>
</ul> <h2>HOMEPAGE</h2>
<p>Please visit the project's homepage at &lt;https://metacpan.org/release/Rinci&gt;.</p> <h2>SOURCE</h2>
<p>Source repository is at &lt;https://github.com/perlancar/perl-Rinci&gt;.</p> <h2>AUTHOR</h2>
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
