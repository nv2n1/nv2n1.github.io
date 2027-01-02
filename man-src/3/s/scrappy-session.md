---
title: "Scrappy::Session(3)"
name: "scrappy-session"
section: "3"
letter: "s"
url: "/docs/linux/man/3-scrappy-session/"
description: "Scrappy::Session – Scrappy Scraper Session Handling"
---

<p>Scrappy::Session – Scrappy Scraper Session Handling</p> <h2>VERSION</h2>
<p>version 0.94112090</p> <h2>SYNOPSIS</h2>
<pre><code>    #!/usr/bin/perl
    use Scrappy::Session;
    my  $session = Scrappy::Session-&gt;new;
    
        -f 'scraper.sess' ?
        $session-&gt;load('scraper.sess');
        $session-&gt;write('scraper.sess');
        
        $session-&gt;stash('foo' =&gt; 'bar');
        $session-&gt;stash('abc' =&gt; [('a'..'z')]);</code></pre><h2>DESCRIPTION</h2>
<p>Scrappy::Session provides YAML-Based session file handling for saving recorded data across multiple execution using the Scrappy framework.</p> <h3>ATTRIBUTES</h3>
<p>The following is a list of object attributes available with every Scrappy::Session instance.</p>
<p><i>auto_save</i></p>
<p>The auto_save attribute is a boolean that determines whether stash data is automatically saved to the session file on update.</p>

<pre>    my  $session = Scrappy::Session-&gt;new;
        
        $session-&gt;load('scraper.sess');
        $session-&gt;stash('foo' =&gt; 'bar');
        
        # turn auto-saving off
        $session-&gt;auto_save(0);
        $session-&gt;stash('foo' =&gt; 'bar');
        $session-&gt;write; # explicit write
</pre>
<p><i>file</i></p>
<p>The file attribute gets/sets the filename of the current session file.</p>

<pre>    my  $session = Scrappy::Session-&gt;new;
        
        $session-&gt;load('scraper.sess');
        $session-&gt;write('scraper.sess.bak');
        $session-&gt;file('scraper.sess');
</pre> <h2>METHODS</h2> <h3>load</h3>
<p>The load method is used to read-in a session file, it returns its data in the structure it was saved-in.</p>

<pre>    my  $session = Scrappy::Session-&gt;new;
    my  $data = $session-&gt;load('scraper.sess');
</pre> <h3>stash</h3>
<p>The stash method accesses the stash object which is used to store data to be written to the session file.</p>

<pre>    my  $session = Scrappy::Session-&gt;new;
        $session-&gt;load('scraper.sess');
        
        $session-&gt;stash('foo' =&gt; 'bar');
        $session-&gt;stash('abc' =&gt; [('a'..'z')]);
        $session-&gt;stash-&gt;{123} = [(1..9)];
</pre> <h3>write</h3>
<p>The write method is used to write-out a session file, it saves the data stored in the session stash and it returns the data written upon completion.</p>

<pre>    my  $session = Scrappy::Session-&gt;new;
    
        $session-&gt;stash('foo' =&gt; 'bar');
        $session-&gt;stash('abc' =&gt; [('a'..'z')]);
        $session-&gt;stash-&gt;{123} = [(1..9)];
    
    my  $data = $session-&gt;write('scraper.sess');
</pre> <h2>AUTHOR</h2>
<p>Al Newkirk &lt;awncorp@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by awncorp.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
