---
title: "HTML::Mason::PSGIHandler(3)"
name: "html-mason-psgihandler"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-mason-psgihandler/"
description: "HTML::Mason::PSGIHandler – PSGI handler for HTML::Mason"
---

<p>HTML::Mason::PSGIHandler – PSGI handler for HTML::Mason</p> <h2>SYNOPSIS</h2>
<pre><code>  # app.psgi
  use HTML::Mason::PSGIHandler;
  my $h = HTML::Mason::PSGIHandler-&gt;new(
      comp_root =&gt; "/path/to/doc_root", # required
  );
  my $handler = sub {
      my $env = shift;
      $h-&gt;handle_psgi($env);
  };</code></pre><h2>DESCRIPTION</h2>
<p>HTML::Mason::PSGIHandler is a PSGI handler for HTML::Mason. It's based on HTML::Mason::CGIHandler and allows you to process Mason templates on any web servers that support PSGI.</p>  <h2>as_psgi</h2>
<p>This method returns a subroutine to be used as a PSGI application.</p>
<p>In other words, these are equivalent:</p>

<pre>  my $app = sub {
    my $env = shift;
    $h-&gt;handle_psgi($env);
  };
  my $app = $h-&gt;as_psgi;
</pre> <h3>new_psgi</h3>
<pre>  mount '/foo' =&gt; HTML::Mason::PSGIHandler-&gt;new_psgi( ... );
</pre>
<p>This method combines &quot;new&quot; and &quot;as_psgi&quot; to immediately return a subroutine that can be used as a PSGI application. It's useful for using inline with Plack::Builder.</p> <h2>SUPPORT</h2>
<ul> <li>Git Repository <p>The latest code is available from the git repository at &lt;http://github.com/abh/HTML-Mason-PSGIHandler&gt;.</p> <p>To send patches, make a fork on github and send a pull request.</p> </li> <li>Bugs <p>Please report bugs at &lt;http://github.com/abh/HTML-Mason-PSGIHandler/issues&gt;.</p> </li>
</ul> <h2>AUTHORS</h2>
<p>Ask Bjørn Hansen &lt;miyagawa@bulknews.net&gt;, Ricardo Signes &lt;rjbs@cpan.org&gt;, Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt;, Ruslan Zakirov &lt;ruz@bestpractical.com&gt;.</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>CGI::PSGI Plack PSGI HTML::Mason::CGIHandler</p>
