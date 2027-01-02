---
title: "Scrappy::Scraper::Parser(3)"
name: "scrappy-scraper-parser"
section: "3"
letter: "s"
url: "/docs/linux/man/3-scrappy-scraper-parser/"
description: "Scrappy::Scraper::Parser – Scrappy Scraper Data Extrator"
---

<p>Scrappy::Scraper::Parser – Scrappy Scraper Data Extrator</p> <h2>VERSION</h2>
<p>version 0.94112090</p> <h2>SYNOPSIS</h2>
<pre><code>    #!/usr/bin/perl
    use Scrappy::Scraper::Parser;
    my  $parser = Scrappy::Scraper::Parser-&gt;new;
        $parser-&gt;html($html);
        
        # get all links in all table rows with CSS selector
        my  $links = $parser-&gt;scrape('table tr a');
        
        # select all links in the 2nd table row of all tables with XPATH selector
        my  $links = $parser-&gt;scrape('//table/tr[2]/a');
        
        # percision scraping !
        # select all links in the 2nd table row ONLY with CSS selectors and focus()
        my  $links = 
            $parser-&gt;select('table tr')
               -&gt;focus(2)
               -&gt;scrape('a');</code></pre><h2>DESCRIPTION</h2>
<p>Scrappy::Scraper::Parser provides various tools for scraping/extracting information from web pages using the Scrappy framework.</p> <h3>ATTRIBUTES</h3>
<p>The following is a list of object attributes available with every Scrappy::Scraper::Parser instance.</p>
<p><i>data</i></p>
<p>The data attribute gets/sets the extracted data which is returned from the scrape method.</p>

<pre>    my  $parser = Scrappy::Scraper::Parser-&gt;new;
        $parser-&gt;select('table tr');
        $parser-&gt;data;
</pre>
<p><i>html</i></p>
<p>The html attribute gets/sets the HTML content to be parsed and extracted from.</p>

<pre>    my  $parser = Scrappy::Scraper::Parser-&gt;new;
        $parser-&gt;html($HTML);
</pre>
<p><i>html_tags</i></p>
<p>The html_tags attribute gets a hashref of all known HTML tags and attributes to be used with Web::Scraper.</p>

<pre>    my  $parser = Scrappy::Scraper::Parser-&gt;new;
        $parser-&gt;html_tags;
</pre>
<p><i>worker</i></p>
<p>The worker attribute holds the Web::Scraper object which is used to parse HTML and extract data.</p>

<pre>    my  $parser = Scrappy::Scraper::Parser-&gt;new;
        $parser-&gt;worker;
</pre> <h2>METHODS</h2> <h3>filter</h3>
<p>The filter method allows you to filter the tags returned within the results by supplying the filter method with a list of tag attributes that you specifically want to return, forsaking all others, including the special text and html tags/keys.</p>

<pre>    # filter results and only return meta tags with a content attribute
    my  $parser = Scrappy::Scraper::Parser-&gt;new;
        $parser-&gt;select('meta');
        print $parser-&gt;data;
        
        ...
        
        {
            name =&gt; '...',
            text =&gt; '...',
            html =&gt; '...',
            content =&gt; '....',
            http =&gt; '...',
            ....
        }
        
        print $parser-&gt;filter('name', 'content')-&gt;data;
        
        ...
        
        {
            name =&gt; '...',
            content =&gt; '....',
        }
</pre> <h3>focus</h3>
<p>The focus method is used zero-in on specific blocks of HTML so the selectors only extract data from within the highlighted block. The focus method is meant to be used after the select method extracts rows of data, the focus method is passed an array index which zeros-in on that row of data.</p>

<pre>    my  $parser = Scrappy::Scraper::Parser-&gt;new;
    
    # percision scraping !
    # select all links in the 2nd table row ONLY
    my  $links = 
        $parser-&gt;select('table tr')
           -&gt;focus(2)
           -&gt;scrape('a');
</pre> <h3>scrape</h3>
<p>The scrape method is used to extract data from the specified HTML and return the extracted data. This method is dentical to the select method with the exception of what is returned.</p>

<pre>    my  $parser = Scrappy::Scraper::Parser-&gt;new;
    my  $links = $parser-&gt;scrape('a', $from_html); #get all links
</pre> <h3>select</h3>
<p>The select method is used to extract data from the specified HTML and return the parser object. The data method can be used to access the extracted information.</p>

<pre>    my  $parser = Scrappy::Scraper::Parser-&gt;new;
        $parser-&gt;select('a', $from_html); #get all links
        
    my  $links = $parser-&gt;data;
</pre> <h3>first</h3>
<p>The first method is used to return the first element from the extracted dataset.</p>

<pre>    my  $parser = Scrappy::Scraper::Parser-&gt;new;
        $parser-&gt;select('a', $from_html); #get all links
        
    my  $first_link = $parser-&gt;first;
    
    # equivalent to ...
    my  $first_link = $parser-&gt;data-&gt;[0];
</pre> <h3>last</h3>
<p>The last method is used to return the last element from the extracted dataset.</p>

<pre>    my  $parser = Scrappy::Scraper::Parser-&gt;new;
        $parser-&gt;select('a', $from_html); #get all links
        
    my  $last_link = $parser-&gt;last;
    
    # equivalent to ...
    my  $last_link = $parser-&gt;data-&gt;[(@{$parser-&gt;data}-1)];
</pre> <h3>select_first</h3>
<p>The select_first method is a convenience feature combining the <b>select()</b> and <b>first()</b> methods to return the first element from the extracted data.</p>

<pre>    my  $parser = Scrappy::Scraper::Parser-&gt;new;
        $parser-&gt;select_first('a'); #get link text
        $parser-&gt;select_first('a', 'href'); #get link URL
</pre> <h3>select_last</h3>
<p>The select_last method is a convenience feature combining the <b>select()</b> and <b>last()</b> methods to return the last element from the extracted data.</p>

<pre>    my  $parser = Scrappy::Scraper::Parser-&gt;new;
        $parser-&gt;select_last('a'); #get link text
        $parser-&gt;select_last('a', 'href'); #get link URL
</pre> <h3>each</h3>
<p>The each method is used loop through the extracted dataset. The each method takes one argument, a code reference, and is passed the each extracted item.</p>

<pre>    my  $parser = Scrappy::Scraper::Parser-&gt;new;
        $parser-&gt;select('a', $from_html); #get all links
        
        $parser-&gt;each(sub{
            print shift-&gt;{href} . &quot;\n&quot;
        });
</pre> <h3>has_html</h3>
<p>The has_html method return a boolean which determine whether HTML content has been set.</p>

<pre>    my  $parser = Scrappy::Scraper::Parser-&gt;new;
        print 'oh no' unless $parser-&gt;has_html;
</pre> <h2>AUTHOR</h2>
<p>Al Newkirk &lt;awncorp@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by awncorp.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
