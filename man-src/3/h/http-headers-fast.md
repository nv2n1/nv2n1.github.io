---
title: "HTTP::Headers::Fast(3)"
name: "http-headers-fast"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-headers-fast/"
description: "HTTP::Headers::Fast – faster implementation of HTTP::Headers"
---

<p>HTTP::Headers::Fast – faster implementation of HTTP::Headers</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTTP::Headers::Fast;
  # and, same as HTTP::Headers.</code></pre><h2>DESCRIPTION</h2>
<p>HTTP::Headers::Fast is a perl class for parsing/writing HTTP headers.</p>
<p>The interface is same as HTTP::Headers.</p> <h2>WHY YET ANOTHER ONE?</h2>
<p>HTTP::Headers is a very good. But I needed a faster implementation, fast =)</p> <h2>ADDITIONAL METHODS</h2>
<dl> 
<dt>as_string_without_sort</dt> 
<dd>as_string method sorts the header names.But, sorting is bit slow. <p>In this method, stringify the instance of HTTP::Headers::Fast without sorting.</p> </dd> 
<dt>psgi_flatten</dt> 
<dd>returns PSGI compatible arrayref of header.  <pre>    my $headers:ArrayRef = $header-&gt;flatten
    </pre> </dd> 
<dt>psgi_flatten_without_sort</dt> 
<dd>same as flatten but returns arrayref without sorting.</dd>
</dl> <h2>@ISA HACK</h2>
<p>If you want HTTP::Headers::Fast to pretend like it's really HTTP::Headers, you can try the following hack:</p>

<pre>    unshift @HTTP::Headers::Fast::ISA, 'HTTP::Headers';
</pre> <h2>BENCHMARK</h2>
<pre>    HTTP::Headers 5.818, HTTP::Headers::Fast 0.01
    -- push_header
            Rate orig fast
    orig 144928/s   -- -20%
    fast 181818/s  25%   --
    -- push_header_many
            Rate orig fast
    orig 74627/s   -- -16%
    fast 89286/s  20%   --
    -- get_date
            Rate orig fast
    orig 34884/s   -- -14%
    fast 40541/s  16%   --
    -- set_date
            Rate orig fast
    orig 21505/s   -- -19%
    fast 26525/s  23%   --
    -- scan
            Rate orig fast
    orig 57471/s   --  -1%
    fast 57803/s   1%   --
    -- get_header
            Rate orig fast
    orig 120337/s   -- -24%
    fast 157729/s  31%   --
    -- set_header
            Rate orig fast
    orig  79745/s   -- -30%
    fast 113766/s  43%   --
    -- get_content_length
            Rate orig fast
    orig 182482/s   -- -77%
    fast 793651/s 335%   --
    -- as_string
            Rate orig fast
    orig 23753/s   -- -41%
    fast 40161/s  69%   --
</pre> <h2>AUTHOR</h2>
<pre>    Tokuhiro Matsuno E&lt;lt&gt;tokuhirom@gmail.comE&lt;gt&gt;
    Daisuke Maki
</pre>
<p>And HTTP::Headers' originally written by Gisle Aas.</p> <h2>THANKS TO</h2>
<p>Markstos</p>
<p>Tatsuhiko Miyagawa</p> <h2>SEE ALSO</h2>
<p>HTTP::Headers</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
