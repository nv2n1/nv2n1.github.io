---
title: "Mason::Manual::FAQ(3)"
name: "mason-manual-faq"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mason-manual-faq/"
description: "Mason::Manual::FAQ – Frequently asked questions about Mason"
---

<p>Mason::Manual::FAQ – Frequently asked questions about Mason</p> <h2>COMPONENTS</h2> <h3>Can I create global variable(s) that can be seen from all components?</h3>
<p>Mason components each run in their own packages, so if you set a regular global in one you won't be able to see it in the others.</p>
<p>But you can use allow_globals and set_global to create globals accessible from all components.</p> <h3>Why does my output have extra newlines/whitespace and how can I get rid of it?</h3>
<p>See Whitespace And Newlines in the syntax manual. To suppress extra newlines you can use a backslash at the end of each line, or you can use the NoBlankLines filter.</p>
<p>To emit binary data without the risk of inserting extra whitespace, surround your code with $m-&gt;clear_buffer and $m-&gt;abort:</p>

<pre>    &lt;%init&gt;
    $m-&gt;clear_buffer;
    open(my $fh, '&lt;', 'binary-file') or die $!;
    my $buffer;
    while (read $fh, $buffer, 8192) {
        $m-&gt;print($buffer);
    }
    $m-&gt;abort;
    &lt;/%init&gt;
</pre> <h3>I'm trying to generate an image or other binary file, but it seems to be getting corrupted.</h3>
<p>This is almost always caused by unwanted whitespace or other output at the beginning or end of your binary data. Use $m-&gt;clear_buffer and $m-&gt;abort as in previous answer.</p> <h3>How do I put comments in components?</h3>
<p>See Comments section in the syntax manual for reference.</p>
<ul> <li>Put general comments in the &quot;&lt;%doc&gt;&quot; section.</li> <li>Within code blocks (&quot;&lt;%class&gt;&quot;, &quot;&lt;%init&gt;&quot;, &quot;&lt;%perl&gt;&quot;, etc.), use standard Perl comments ('#').</li> <li>Use &quot;&lt;% # %&gt;&quot; for single or multi-line comments anywhere outside of Perl sections.</li> <li>If you are producing HTML, you can use standard HTML comments delimited by &lt;!-- --&gt;. The difference is that these comments will appear in the final output.</li>
</ul> <h3>What's a good way to temporarily comment out code in a component?</h3>
<p>For HTML, you might be tempted to surround the section with &quot;&lt;!-- --&gt;&quot;. But be careful! Any code inside the section will still execute. Here's a example of commenting out a call to an ad server:</p>

<pre>    &lt;!-- temporarily comment out
    &lt;&amp; /shared/fetch_ad.mi &amp;&gt;
    --&gt;
</pre>
<p>The ad will still be fetched and counted, but not displayed!</p>
<p>A better way to block out a section is &quot;if (0)&quot;:</p>

<pre>    % if (0) {
      ...
    % }
</pre>
<p>Code blocked out in this way will neither be executed nor displayed, and multiple &quot;if (0)&quot; blocks can be nested inside each other (unlike HTML comments).</p>
<p>Another way to block out code is with a &quot;&lt;%doc&gt;&quot; tag, although this not cannot be nested.</p> <h3>How can I capture the output of a component (and modify it, etc.) instead of having it automatically output?</h3>
<p>Use $m-&gt;scomp.</p> <h3>How can I capture the output from arbitrary code that calls components, etc.?</h3>
<p>Use $m-&gt;capture.</p> <h3>How can I get a list of components matching a path pattern?</h3>
<p>Use $m-&gt;glob_paths, e.g.</p>

<pre>    my @paths = $m-&gt;glob_paths('/some/comp/path/*');
</pre>
<p>This will work even with multiple component roots; you'll get a combined list of all matching component paths in all component roots.</p> <h3>How can I access $m (the request object) from outside a component, e.g. inside a regular class?</h3>
<p>Use Mason::Request-&gt;current_request:</p>

<pre>    package Foo;
    sub bar {
        my $m = Mason::Request-&gt;current_request;
    }
</pre> <h3>When using multiple component roots, is there a way to explicitly call a component in a specific root?</h3>
<p>Multiple component roots were designed to work just like Perl's @INC. A given component path matches exactly one file, the first file found in an ordered search through the roots. There is no way to explicitly ask for a file in a specific root.</p> <h2>HTTP and HTML</h2> <h3>How do I use Mason to process web requests?</h3>
<p>You need to use Mason in conjunction with a web framework. Poet is a web framework designed specially for Mason. Catalyst and Dancer can also use Mason for their templating layer. See Mason::Manual::Setup.</p> <h3>How can I HTML-escape the output of &quot;&lt;% %&gt;&quot; tags?</h3>
<p>See the &quot;H&quot; filter in Mason::Plugin::HTMLFilters. If you want to do this automatically for all &quot;&lt;% %&gt;&quot; tags, see Mason::Plugin::DefaultFilter.</p> <h3>Why is Mason so slow with standard CGI?</h3>
<p>Under standard CGI you must load all modules and initialize your environment with every request. Mason's startup cost (mostly due to Moose) will make this particularly sub-optimal. Ask yourself whether you absolutely have to use CGI, and if not, switch to a persistent solution like mod_perl or Fast CGI or Starman.</p> <h2>SEE ALSO</h2>
<p>Mason</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
