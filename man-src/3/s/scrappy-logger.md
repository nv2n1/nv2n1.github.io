---
title: "Scrappy::Logger(3)"
name: "scrappy-logger"
section: "3"
letter: "s"
url: "/docs/linux/man/3-scrappy-logger/"
description: "Scrappy::Logger – Scrappy Scraper Event Logging"
---

<p>Scrappy::Logger – Scrappy Scraper Event Logging</p> <h2>VERSION</h2>
<p>version 0.94112090</p> <h2>SYNOPSIS</h2>
<pre><code>    #!/usr/bin/perl
    use Scrappy::Logger;
    my  $logger = Scrappy::Logger-&gt;new;
    
        -f 'scraper.log' ?
        $logger-&gt;load('scraper.log');
        $logger-&gt;write('scraper.log');
        
        $logger-&gt;stash('foo' =&gt; 'bar');
        $logger-&gt;stash('abc' =&gt; [('a'..'z')]);</code></pre><h2>DESCRIPTION</h2>
<p>Scrappy::Logger provides YAML-Based event-log handling for recording events encountered using the Scrappy framework.</p> <h3>ATTRIBUTES</h3>
<p>The following is a list of object attributes available with every Scrappy::Logger instance.</p>
<p><i>auto_save</i></p>
<p>The auto_save attribute is a boolean that determines whether event data is automatically saved to the log file on update.</p>

<pre>    my  $logger = Scrappy::Logger-&gt;new;
        
        $logger-&gt;load('scraper.log');
        
        # turn auto-saving off
        $logger-&gt;auto_save(0);
        $logger-&gt;event('...', 'yada yada yada');
        $logger-&gt;write; # explicit write
</pre>
<p><i>file</i></p>
<p>The file attribute gets/sets the filename of the current event-log file.</p>

<pre>    my  $logger = Scrappy::Logger-&gt;new;
        
        $logger-&gt;load('scraper.log');
        $logger-&gt;write('scraper.log.bak');
        $logger-&gt;file('scraper.log');
</pre>
<p><i>verbose</i></p>
<p>The verbose attribute is a boolean that instructs the logger to write very detailed logs.</p>

<pre>    my  $logger = Scrappy::Logger-&gt;new;
        $logger-&gt;verbose(1);
</pre> <h2>METHODS</h2> <h3>load</h3>
<p>The load method is used to read-in an event-log file, it returns its data in the structure it was saved-in.</p>

<pre>    my  $logger = Scrappy::Logger-&gt;new;
    my  $data = $logger-&gt;load('scraper.log');
</pre> <h3>timestamp</h3>
<p>The timestamp method returns the current date/timestamp in string form. When supplied a properly formatted date/timestamp this method returns a corresponding DateTime object.</p>

<pre>    my  $logger = Scrappy::Logger-&gt;new;
    my  $date = $logger-&gt;timestamp;
    my  $dt = $logger-&gt;timestamp($date);
</pre> <h3>info</h3>
<p>The info method is used to capture informational events and returns the event data.</p>

<pre>    my  $logger = Scrappy::Logger-&gt;new;
    my  %data = (foo =&gt; 'bar', baz =&gt; 'xyz');
    my  $event = $logger-&gt;info('This is an informational message', %data);
    
        $logger-&gt;info('This is an informational message');
</pre> <h3>warn</h3>
<p>The warn method is used to capture warning events and returns the event data.</p>

<pre>    my  $logger = Scrappy::Logger-&gt;new;
    my  %data = (foo =&gt; 'bar', baz =&gt; 'xyz');
    my  $event = $logger-&gt;warn('This is a warning message', %data);
    
        $logger-&gt;info('This is an warning message');
</pre> <h3>error</h3>
<p>The error method is used to capture error events and returns the event data.</p>

<pre>    my  $logger = Scrappy::Logger-&gt;new;
    my  %data = (foo =&gt; 'bar', baz =&gt; 'xyz');
    my  $event = $logger-&gt;error('This is a n error message', %data);
    
        $logger-&gt;info('This is an error message');
</pre> <h3>event</h3>
<p>The event method is used to capture custom events and returns the event data.</p>

<pre>    my  $logger = Scrappy::Logger-&gt;new;
    my  %data = (foo =&gt; 'bar', baz =&gt; 'xyz');
    my  $event = $logger-&gt;event('myapp', 'This is a user-defined message', %data);
    
        $logger-&gt;event('myapp', 'This is a user-defined message');
</pre> <h3>write</h3>
<p>The write method is used to write-out an event-log file.</p>

<pre>    my  $logger = Scrappy::Logger-&gt;new;
    
        $logger-&gt;info('This is very cool', 'foo' =&gt; 'bar');
        $logger-&gt;warn('Somethin aint right here');
        $logger-&gt;error('It broke, I cant believe it broke');
    
        $logger-&gt;write('scraper.log');
</pre> <h2>AUTHOR</h2>
<p>Al Newkirk &lt;awncorp@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by awncorp.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
