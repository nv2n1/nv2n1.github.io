---
title: "Scrappy::Scraper::Control(3)"
name: "scrappy-scraper-control"
section: "3"
letter: "s"
url: "/docs/linux/man/3-scrappy-scraper-control/"
description: "Scrappy::Scraper::Control – Scrappy HTTP Request Constraints System"
---

<p>Scrappy::Scraper::Control – Scrappy HTTP Request Constraints System</p> <h2>VERSION</h2>
<p>version 0.94112090</p> <h2>SYNOPSIS</h2>
<pre><code>    #!/usr/bin/perl
    use Scrappy::Scraper::Control;
    my  $control = Scrappy::Scraper::Control-&gt;new;
    
        $control-&gt;allow('http://search.cpan.org');
        $control-&gt;allow('http://search.cpan.org', if =&gt; {
                content_type =&gt; ['text/html', 'application/x-tar']
            }
        );
        
        $control-&gt;restrict('http://www.cpan.org');
        
        if ($control-&gt;is_allowed('http://search.cpan.org/')) {
            ...
        }
        
        # constraints will only be checked if the is_allowed method is
        # passed a HTTP::Response object.</code></pre><h2>DESCRIPTION</h2>
<p>Scrappy::Scraper::Control provides HTTP request access control for the Scrappy framework.</p> <h3>ATTRIBUTES</h3>
<p>The following is a list of object attributes available with every Scrappy::Scraper::Control instance.</p>
<p><i>allowed</i></p>
<p>The allowed attribute holds a hasherf of allowed domain/contraints.</p>

<pre>    my  $control = Scrappy::Scraper::Control-&gt;new;
        $control-&gt;allowed;
        
        e.g.
        
        {
            'www.foobar.com' =&gt; {
                methods =&gt; [qw/GET POST PUSH PUT DELETE/],
                content_type =&gt; ['text/html']
            }
        }
</pre>
<p><i>restricted</i></p>
<p>The restricted attribute holds a hasherf of restricted domain/contraints.</p>

<pre>    my  $control = Scrappy::Scraper::Control-&gt;new;
        $control-&gt;restricted;
        
        e.g.
        
        {
            'www.foobar.com' =&gt; {
                methods =&gt; [qw/GET POST PUSH PUT DELETE/]
            }
        }
</pre> <h2>METHODS</h2> <h3>allow</h3>
<pre>    my  $control = Scrappy::Scraper::Control-&gt;new;
        $control-&gt;allow('http://www.perl.org');
        $control-&gt;allow('http://search.cpan.org', if =&gt; {
                content_type =&gt; ['text/html', 'application/x-tar']
            }
        );
</pre> <h3>restrict</h3>
<pre>    my  $control = Scrappy::Scraper::Control-&gt;new;
        $control-&gt;restrict('http://www.perl.org');
        $control-&gt;restrict('http://search.cpan.org', if =&gt; {
                content_type =&gt; ['text/html', 'application/x-tar']
            }
        );
</pre> <h3>is_allowed</h3>
<pre>    my  $control = Scrappy::Scraper::Control-&gt;new;
        $control-&gt;allow('http://search.cpan.org');
        $control-&gt;restrict('http://www.perl.org');
        
        if (! $control-&gt;is_allowed('http://perl.org')) {
            die 'Cant get to Perl.org';
        }
</pre> <h2>AUTHOR</h2>
<p>Al Newkirk &lt;awncorp@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by awncorp.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
