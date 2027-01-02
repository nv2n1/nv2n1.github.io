---
title: "HTTP::Headers::ActionPack::DateHeader(3)"
name: "http-headers-actionpack-dateheader"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-headers-actionpack-dateheader/"
description: "HTTP::Headers::ActionPack::DateHeader – A Date Header"
---

<p>HTTP::Headers::ActionPack::DateHeader – A Date Header</p> <h2>VERSION</h2>
<p>version 0.09</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTTP::Headers::ActionPack::DateHeader;
  # create from string
  my $date = HTTP::Headers::ActionPack::DateHeader-&gt;new_from_string(
      'Mon, 23 Apr 2012 14:14:19 GMT'
  );
  # create using Time::Peice object
  my $date = HTTP::Headers::ActionPack::DateHeader-&gt;new(
      $timepeice_object
  );</code></pre><h2>DESCRIPTION</h2>
<p>This is an object which represents an HTTP header with a date. It will inflate the header value into a Time::Piece object and proxy most of the relevant methods.</p> <h2>DateTime compatibility</h2>
<p>I opted to not use DateTime (by default) for this class since it is not a core module and can be a memory hog at times. That said, it should be noted that DateTime objects are compatible with this class. You will need to pass in a DateTime instance to &quot;new&quot; and after that everything should behave properly. If you want &quot;new_from_string&quot; to inflate strings to DateTime objects you will need to override that method yourself.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;date&quot;</dt> 
<dd>Returns the underlying Time::Piece object.</dd> 
<dt>&quot;new_from_string ( $date_header_string )&quot;</dt> 
<dd>This will take an HTTP header Date string and parse it into and object.</dd> 
<dt>&quot;as_string&quot;</dt> 
 
<dt>&quot;second&quot;</dt> 
 
<dt>&quot;minute&quot;</dt> 
 
<dt>&quot;hour&quot;</dt> 
 
<dt>&quot;day_of_month&quot;</dt> 
 
<dt>&quot;month_number&quot;</dt> 
 
<dt>&quot;fullmonth&quot;</dt> 
 
<dt>&quot;month&quot;</dt> 
 
<dt>&quot;year&quot;</dt> 
 
<dt>&quot;day_of_week&quot;</dt> 
 
<dt>&quot;day&quot;</dt> 
 
<dt>&quot;fullday&quot;</dt> 
 
<dt>&quot;epoch&quot;</dt> 
<dd>These delegate to the underlying Time::Piece object.</dd>
</dl> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan.little@iinteractive.com&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Andrew Nelson &lt;anelson@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Jesse Luehrs &lt;doy@tozt.net&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Infinity Interactive, Inc..</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
