---
title: "Scrappy::Queue(3)"
name: "scrappy-queue"
section: "3"
letter: "s"
url: "/docs/linux/man/3-scrappy-queue/"
description: "Scrappy::Queue – Scrappy HTTP Request Flow-Control System"
---

<p>Scrappy::Queue – Scrappy HTTP Request Flow-Control System</p> <h2>VERSION</h2>
<p>version 0.94112090</p> <h2>SYNOPSIS</h2>
<pre><code>    #!/usr/bin/perl
    use Scrappy::Queue;
    my  $queue = Scrappy::Queue-&gt;new;
    
        $queue-&gt;add($url);
        
        while (my $url = $queue-&gt;next) {
            ... $queue-&gt;add(...);
        }</code></pre><h2>DESCRIPTION</h2>
<p>Scrappy::Queue provides a system for saving URLs to a recordset/queue and iterating of them using the Scrappy framework.</p> <h2>METHODS</h2> <h3>list</h3>
<p>The list method return the list of URLs in the queue. This is returned in list context.</p>

<pre>    my  $queue = Scrappy::Queue-&gt;new;
    
    ...
    
    my  @list = $queue-&gt;list;
</pre> <h3>add</h3>
<p>The add method adds new URLs to the queue. Duplicate URLs will be ignored.</p>

<pre>    my  $queue = Scrappy::Queue-&gt;new;
        $queue-&gt;add($url);
</pre> <h3>clear</h3>
<p>The clear method completely empties the queue and resets the cursor (loop position).</p>

<pre>    my  $queue = Scrappy::Queue-&gt;new;
    
        $queue-&gt;add(...);
        $queue-&gt;add(...);
        $queue-&gt;add(...);
    
        $queue-&gt;clear;
</pre> <h3>reset</h3>
<p>The reset method resets the cursor (loop position).</p>

<pre>    my  $queue = Scrappy::Queue-&gt;new;
    
        $queue-&gt;add(...);
        $queue-&gt;add(...);
        $queue-&gt;add(...);
        
        while (my $url = $queue-&gt;next) {
            $queue-&gt;reset if ...; # beware the infinate loop
        }
        
        $queue-&gt;reset;
</pre> <h3>current</h3>
<p>The current method returns the URL in the current loop position.</p>

<pre>    my  $queue = Scrappy::Queue-&gt;new;
    
        $queue-&gt;add(...);
        $queue-&gt;add(...);
        $queue-&gt;add(...);
        
        while (my $url = $queue-&gt;next) {
            last if ...;
        }
        
        print 'great' if $url eq $queue-&gt;current;
</pre> <h3>next</h3>
<p>The next method moves the cursor to the next loop position and returns the URL.</p>

<pre>    my  $queue = Scrappy::Queue-&gt;new;
    
        $queue-&gt;add(...);
        $queue-&gt;add(...);
        $queue-&gt;add(...);
        
        while (my $url = $queue-&gt;next) {
            ...
        }
</pre> <h3>previous</h3>
<p>The previous method moves the cursor to the previous loop position and returns the URL.</p>

<pre>    my  $queue = Scrappy::Queue-&gt;new;
    
        $queue-&gt;add(...);
        $queue-&gt;add(...);
        $queue-&gt;add(...);
        
        while (my $url = $queue-&gt;next) {
            ...
        }
        
        print $queue-&gt;previous;
</pre> <h3>first</h3>
<p>The first method moves the cursor to the first loop position and returns the URL.</p>

<pre>    my  $queue = Scrappy::Queue-&gt;new;
    
        $queue-&gt;add(...);
        $queue-&gt;add(...);
        $queue-&gt;add(...);
        
        print $queue-&gt;first;
</pre> <h3>last</h3>
<p>The last method moves the cursor to the last loop position and returns the URL.</p>

<pre>    my  $queue = Scrappy::Queue-&gt;new;
    
        $queue-&gt;add(...);
        $queue-&gt;add(...);
        $queue-&gt;add(...);
        
        print $queue-&gt;last;
</pre> <h3>index</h3>
<p>The index method moves the cursor to the specified loop position and returns the URL. The loop position is a standard array index position.</p>

<pre>    my  $queue = Scrappy::Queue-&gt;new;
    
        $queue-&gt;add(...);
        $queue-&gt;add(...);
        $queue-&gt;add(...);
        
        print $queue-&gt;index(1);
</pre> <h3>cursor</h3>
<p>The cursor method returns the current loop position.</p>

<pre>    my  $queue = Scrappy::Queue-&gt;new;
        print $queue-&gt;cursor;
</pre> <h2>AUTHOR</h2>
<p>Al Newkirk &lt;awncorp@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by awncorp.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
