---
title: "Dancer2::Core::HTTP(3)"
name: "dancer2-core-http"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-core-http/"
description: "Dancer2::Core::HTTP – helper for rendering HTTP status codes for Dancer2"
---

<p>Dancer2::Core::HTTP – helper for rendering HTTP status codes for Dancer2</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>FUNCTIONS</h2> <h3>status(status_code)</h3>
<pre>    Dancer2::Core::HTTP-&gt;status(200); # returns 200
    Dancer2::Core::HTTP-&gt;status('Not Found'); # returns 404
    Dancer2::Core::HTTP-&gt;status('bad_request'); # 400
</pre>
<p>Returns a HTTP status code. If given an integer, it will return the value it received, else it will try to find the appropriate alias and return the correct status.</p> <h3>status_message(status_code)</h3>
<pre>    Dancer2::Core::HTTP-&gt;status_message(200); # returns 'OK'
    Dancer2::Core::HTTP-&gt;status_message('error'); # returns 'Internal Server Error'
</pre>
<p>Returns the HTTP status message for the given status code.</p> <h3><b>status_mapping()</b></h3>
<pre>    my %table = Dancer2::Core::HTTP-&gt;status_mapping;
    # returns ( 'Ok' =&gt; 200, 'Created' =&gt; 201, ... )
</pre>
<p>Returns the full table of status -&gt; code mappings.</p> <h3><b>code_mapping()</b></h3>
<pre>    my %table = Dancer2::Core::HTTP-&gt;code_mapping;
    # returns ( 200 =&gt; 'Ok', 201 =&gt; 'Created', ... )
</pre>
<p>Returns the full table of code -&gt; status mappings.</p> <h3><b>all_mappings()</b></h3>
<pre>    my %table = Dancer2::Core::HTTP-&gt;all_mappings;
    # returns ( 418 =&gt; 'I'm a teapot', &quot;I'm a teapot' =&gt; 418, 'i_m_a_teapot' =&gt; 418 )
</pre>
<p>Returns the code-to-status, status-to-code and underscore-groomed status-to-code mappings all mashed up in a single table. Mostly for internal uses.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
