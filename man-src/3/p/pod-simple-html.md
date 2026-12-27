---
title: "Pod::Simple::HTML(3)"
name: "pod-simple-html"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-simple-html/"
description: "Pod::Simple::HTML – convert Pod to HTML"
---

<p>Pod::Simple::HTML – convert Pod to HTML</p> <h2>SYNOPSIS</h2>
<pre><code>  perl -MPod::Simple::HTML -e Pod::Simple::HTML::go thingy.pod</code></pre><h2>DESCRIPTION</h2>
<p>This class is for making an HTML rendering of a Pod document.</p>
<p>This is a subclass of Pod::Simple::PullParser and inherits all its methods (and options).</p>
<p>Note that if you want to do a batch conversion of a lot of Pod documents to HTML, you should see the module Pod::Simple::HTMLBatch.</p> <h2>CALLING FROM THE COMMAND LINE</h2>
<p>TODO</p>

<pre>  perl -MPod::Simple::HTML -e Pod::Simple::HTML::go Thing.pod Thing.html
</pre> <h2>CALLING FROM PERL</h2> <h3>Minimal code</h3>
<pre>  use Pod::Simple::HTML;
  my $p = Pod::Simple::HTML-&gt;new;
  $p-&gt;output_string(\my $html);
  $p-&gt;parse_file('path/to/Module/Name.pm');
  open my $out, '&gt;', 'out.html' or die &quot;Cannot open 'out.html': $!\n&quot;;
  print $out $html;
</pre> <h3>More detailed example</h3>
<pre>  use Pod::Simple::HTML;
</pre>
<p>Set the content type:</p>

<pre>  $Pod::Simple::HTML::Content_decl =  q{&lt;meta http-equiv=&quot;Content-Type&quot; content=&quot;text/html; charset=UTF-8&quot; &gt;};
  my $p = Pod::Simple::HTML-&gt;new;
</pre>
<p>Include a single javascript source:</p>

<pre>  $p-&gt;html_javascript('http://abc.com/a.js');
</pre>
<p>Or insert multiple javascript source in the header (or for that matter include anything, thought this is not recommended)</p>

<pre>  $p-&gt;html_javascript('
      &lt;script type=&quot;text/javascript&quot; src=&quot;http://abc.com/b.js&quot;&gt;&lt;/script&gt;
      &lt;script type=&quot;text/javascript&quot; src=&quot;http://abc.com/c.js&quot;&gt;&lt;/script&gt;');
</pre>
<p>Include a single css source in the header:</p>

<pre>  $p-&gt;html_css('/style.css');
</pre>
<p>or insert multiple css sources:</p>

<pre>  $p-&gt;html_css('
      &lt;link rel=&quot;stylesheet&quot; type=&quot;text/css&quot; title=&quot;pod_stylesheet&quot; href=&quot;http://remote.server.com/jquery.css&quot;&gt;
      &lt;link rel=&quot;stylesheet&quot; type=&quot;text/css&quot; title=&quot;pod_stylesheet&quot; href=&quot;/style.css&quot;&gt;');
</pre>
<p>Tell the parser where should the output go. In this case it will be placed in the $html variable:</p>

<pre>  my $html;
  $p-&gt;output_string(\$html);
</pre>
<p>Parse and process a file with pod in it:</p>

<pre>  $p-&gt;parse_file('path/to/Module/Name.pm');
</pre> <h2>METHODS</h2>
<p>TODO all (most?) accessorized methods</p>
<p>The following variables need to be set <b>before</b> the call to the -&gt;new constructor.</p>
<p>Set the string that is included before the opening &lt;html&gt; tag:</p>

<pre>  $Pod::Simple::HTML::Doctype_decl = qq{&lt;!DOCTYPE HTML PUBLIC &quot;-//W3C//DTD HTML 4.01 Transitional//EN&quot;
    &quot;http://www.w3.org/TR/html4/loose.dtd&quot;&gt;\n};
</pre>
<p>Set the content-type in the HTML head: (defaults to ISO-8859-1)</p>

<pre>  $Pod::Simple::HTML::Content_decl =  q{&lt;meta http-equiv=&quot;Content-Type&quot; content=&quot;text/html; charset=UTF-8&quot; &gt;};
</pre>
<p>Set the value that will be embedded in the opening tags of F, C tags and verbatim text. F maps to &lt;em&gt;, C maps to &lt;code&gt;, Verbatim text maps to &lt;pre&gt; (Computerese defaults to &quot;&quot;)</p>

<pre>  $Pod::Simple::HTML::Computerese =  ' class=&quot;some_class_name';
</pre> <h3>html_css</h3> <h3>html_javascript</h3> <h3>title_prefix</h3> <h3>title_postfix</h3> <h3>html_header_before_title</h3>
<p>This includes everything before the &lt;title&gt; opening tag including the Document type and including the opening &lt;title&gt; tag. The following call will set it to be a simple HTML file:</p>

<pre>  $p-&gt;html_header_before_title('&lt;html&gt;&lt;head&gt;&lt;title&gt;');
</pre> <h3>top_anchor</h3>
<p>By default Pod::Simple::HTML adds a dummy anchor at the top of the HTML. You can change it by calling</p>

<pre>  $p-&gt;top_anchor('&lt;a name=&quot;zz&quot; &gt;');
</pre> <h3>html_h_level</h3>
<p>Normally =head1 will become &lt;h1&gt;, =head2 will become &lt;h2&gt; etc. Using the html_h_level method will change these levels setting the h level of =head1 tags:</p>

<pre>  $p-&gt;html_h_level(3);
</pre>
<p>Will make sure that =head1 will become &lt;h3&gt; and =head2 will become &lt;h4&gt; etc...</p> <h3>index</h3>
<p>Set it to some true value if you want to have an index (in reality a table of contents) to be added at the top of the generated HTML.</p>

<pre>  $p-&gt;index(1);
</pre> <h3>html_header_after_title</h3>
<p>Includes the closing tag of &lt;/title&gt; and through the rest of the head till the opening of the body</p>

<pre>  $p-&gt;html_header_after_title('&lt;/title&gt;...&lt;/head&gt;&lt;body id=&quot;my_id&quot;&gt;');
</pre> <h3>html_footer</h3>
<p>The very end of the document:</p>

<pre>  $p-&gt;html_footer( qq[\n&lt;!-- end doc --&gt;\n\n&lt;/body&gt;&lt;/html&gt;\n] );
</pre> <h2>SUBCLASSING</h2>
<p>Can use any of the methods described above but for further customization one needs to override some of the methods:</p>

<pre>  package My::Pod;
  use strict;
  use warnings;
  use base 'Pod::Simple::HTML';
  # needs to return a URL string such
  # http://some.other.com/page.html
  # #anchor_in_the_same_file
  # /internal/ref.html
  sub do_pod_link {
    # My::Pod object and Pod::Simple::PullParserStartToken object
    my ($self, $link) = @_;
    say $link-&gt;tagname;          # will be L for links
    say $link-&gt;attr('to');       #
    say $link-&gt;attr('type');     # will be 'pod' always
    say $link-&gt;attr('section');
    # Links local to our web site
    if ($link-&gt;tagname eq 'L' and $link-&gt;attr('type') eq 'pod') {
      my $to = $link-&gt;attr('to');
      if ($to =~ /^Padre::/) {
          $to =~ s{::}{/}g;
          return &quot;/docs/Padre/$to.html&quot;;
      }
    }
    # all other links are generated by the parent class
    my $ret = $self-&gt;SUPER::do_pod_link($link);
    return $ret;
  }
  1;
</pre>
<p>Meanwhile in script.pl:</p>

<pre>  use My::Pod;
  my $p = My::Pod-&gt;new;
  my $html;
  $p-&gt;output_string(\$html);
  $p-&gt;parse_file('path/to/Module/Name.pm');
  open my $out, '&gt;', 'out.html' or die;
  print $out $html;
</pre>
<p>TODO</p>
<p>maybe override do_beginning do_end</p> <h2>SEE ALSO</h2>
<p>Pod::Simple, Pod::Simple::HTMLBatch</p>
<p>TODO: a corpus of sample Pod input and HTML output? Or common idioms?</p> <h2>SUPPORT</h2>
<p>Questions or discussion about POD and Pod::Simple should be sent to the pod-people@perl.org mail list. Send an empty email to pod-people-subscribe@perl.org to subscribe.</p>
<p>This module is managed in an open GitHub repository, &lt;https://github.com/perl-pod/pod-simple/&gt;. Feel free to fork and contribute, or to clone &lt;https://github.com/perl-pod/pod-simple.git&gt; and send patches!</p>
<p>Patches against Pod::Simple are welcome. Please send bug reports to &lt;bug-pod-simple@rt.cpan.org&gt;.</p> <h2>COPYRIGHT AND DISCLAIMERS</h2>
<p>Copyright (c) 2002-2004 Sean M. Burke.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Hurricane Electric &lt;http://he.net/&gt; for permission to use its Linux man pages online &lt;http://man.he.net/&gt; site for man page links.</p>
<p>Thanks to search.cpan.org &lt;http://search.cpan.org/&gt; for permission to use the site for Perl module links.</p> <h2>AUTHOR</h2>
<p>Pod::Simple was created by Sean M. Burke &lt;sburke@cpan.org&gt;. But don't bother him, he's retired.</p>
<p>Pod::Simple is maintained by:</p>
<ul> <li>Allison Randal &quot;allison@perl.org&quot;</li> <li>Hans Dieter Pearcey &quot;hdp@cpan.org&quot;</li> <li>David E. Wheeler &quot;dwheeler@cpan.org&quot;</li>
</ul>
