---
title: "HTML::Display::Common(3)"
name: "html-display-common"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-display-common/"
description: "HTML::Display::Common – routines common to all HTML::Display subclasses"
---

<p>HTML::Display::Common – routines common to all HTML::Display subclasses</p> <h3>__PACKAGE__-&gt;new %ARGS</h3>
<p>Creates a new object as a blessed hash. The passed arguments are stored within the hash. If you need to do other things in your constructor, remember to call this constructor as well :</p>

<pre>  package HTML::Display::WhizBang;
  use parent 'HTML::Display::Common';
  sub new {
    my ($class) = shift;
    my %args = @_;
    my $self = $class-&gt;SUPER::new(%args);
    # do stuff
    $self;
  };
</pre> <h3>$display-&gt;display %ARGS</h3>
<p>This is the routine used to display the HTML to the user. It takes the following parameters :</p>

<pre>  html     =&gt; SCALAR containing the HTML
  file     =&gt; SCALAR containing the filename of the file to be displayed
  base     =&gt; optional base url for the HTML, so that relative links still work
  location    (synonymous to base)
</pre>
<p><i>Basic usage :</i></p>

<pre>  my $html = &quot;&lt;html&gt;&lt;body&gt;&lt;h1&gt;Hello world!&lt;/h1&gt;&lt;/body&gt;&lt;/html&gt;&quot;;
  my $browser = HTML::Display-&gt;new();
  $browser-&gt;display( html =&gt; $html );
</pre>
<p><i>Location parameter :</i></p>
<p>If you fetch a page from a remote site but still want to display it to the user, the &quot;location&quot; parameter comes in very handy :</p>

<pre>  my $html = '&lt;html&gt;&lt;body&gt;&lt;img src=&quot;/images/hp0.gif&quot;&gt;&lt;/body&gt;&lt;/html&gt;';
  my $browser = HTML::Display-&gt;new();
  # This will display part of the Google logo
  $browser-&gt;display( html =&gt; $html, base =&gt; 'http://www.google.com' );
</pre> <h2>AUTHOR</h2>
<p>Copyright (c) 2004-2013 Max Maischein &quot;&lt;corion@cpan.org&gt;&quot;</p> <h2>LICENSE</h2>
<p>This module is released under the same terms as Perl itself.</p>
