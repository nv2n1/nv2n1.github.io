---
title: "Perlude::Tutorial(3)"
name: "perlude-tutorial"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perlude-tutorial/"
description: "Perlude::Tutorial"
---

<h2>Write your own generators</h2>
<p>Have you ever miss the shell pipe in Perl? Such a clever operator: it streams data from programs to programs on demand, which means that nothing will compute more than expected by the whole stream, any part the pipe can stop the whole stream.</p>

<pre>    seq 1000
</pre>
<p>will compute 1000 lines</p>

<pre>    seq 1000 | sed 5q
</pre>
<p>will compute only 5 lines as sed ends its job there. We somehow miss it in perl. Sure, we have grep and map but they are only acting in complete arrays.</p>
<p>Perlude comes with all most common filters, i doubt you'll missing one. If you do so: please feedback and i'll probably add it! So your job is about writing generators (or using those written in Perlude::Stuff and Perlude::Sh). If you have to write a generic one, please contribute.</p>
<p>To write them, you have to understand the Perlude conventions. When you're using an iterator, say &quot;range 1,4&quot;, you have to think about the whole list of potential results. Those can be written as</p>

<pre>    ( 1, 2, 3, 4     )
    ( 1, 2, 3, 4,    )
    ( 1, 2, 3, 4, () )
</pre>
<p>so &quot;()&quot; is used as a list terminator. your iterator must return one scalar by call and last it work sending a terminator. As example:</p>

<pre>    sub read_file {
        open my $fh, shift; 
        sub { &lt;$fh&gt; // () }
    }
</pre>
<p>now you can write</p>

<pre>    now {say}
        filter {/foo/}
        take 5,
        read_file &quot;test.txt&quot;
</pre>
<p>which is equivalent to</p>

<pre>    sed 5q test.txt | grep foo
</pre>
<p>Not only it's easy to read and write, its behaviour is also the best expected:</p>
<ul> <li>it reads one record, use it and forget it before reading the next record. This is a memory friendly behavior</li> <li>whoever in the pipe can decide to stop it. For example: it's fine for grep to release 3 records only.</li>
</ul>
<p>Writing unix filters is really easy. Also note that filters/generators compositions rules are simple and powerful</p>

<pre>    G | F =&gt; G 
    F | F =&gt; F
</pre>
<p>If you wrote shell, powershell, perl6 or any other functionnal language, you probably miss it coming back to perl5.</p>
<p>Basically, on demand lists are just iterators. Perlude is just a pleasant way to deal with them stealing keywords from haskell Perlude.</p>
<p><i>example</i></p>
<p>As example: What are the 5 first naturals containing a 3?</p>
<p>A perl implementation would be:</p>

<pre>    for
    ( my $_=0, my $count=0
    ; $count &lt;= 5
    ; $_++ )
    { if (/3/) { $count++; say } }
</pre>
<p>Hard to read ... and worth: nothing is reusable at all</p>
<p>The shell counterpart would be</p>

<pre>    nat () { while {true} { print $[i++] } }
    nat | grep 3 | head -n5
</pre>
<p>There are things to understand about the shell elegance:</p>
<ul> <li>there is no need of a counter variable, neither a for loop: head is the single command which handles it for you.</li> <li>the implementation of nat is bare simple: you just focus on your nat problem, you don't care how many elements the filter could need.</li> <li>you added nat to your toolkit, it's much more pain to resuse it in perl ... before Perlude</li>
</ul>
<p>also, it's easy to create a new function 'top5' by passsing a an argument to head (looks like a partial application):</p>

<pre>    top5 () { head -n5 }
    contains3 () { grep 3 }
    nat | contains3 | top5
</pre>
<p>No perl builtin provide this power.</p> <h3>I can haz nat in perl ?</h3>
<p>Perlude is a set of functions that takes closures as arguments, and returns others</p>
<p>nat is the basic closure example:</p>

<pre>    my $nat = sub { state $x=0; $x++ }
</pre>
<p>a reusable way to write it would be:</p>

<pre>    sub nat_from {
        my $x = shift;
        sub { $x++ }
    }
    sub nat { nat_from 0 }
</pre>
<p>now you can use Perlude keywords on this functions</p>

<pre>    sub evens_in { filter { not( $_ % 2 ) } shift }
    sub top5 { take 5, shift }
</pre> <h2>Other dynamic languages stuff</h2>
<pre>    Ruby       : Rubylude was written by Nono after RMLL'11 https://github.com/nono/Rubylude
    Javascript :
        http://weepy.github.com/kaffeine/ was quoted it the python pipe intro but i guess it's useless
        as http://jashkenas.github.com/coffee-script/ is javascript made right.
    Python     : https://github.com/JulienPalard/Pipe with an introduction here: http://dev-tricks.net/pipe-infix-syntax-for-python
</pre> <h2>Contribute</h2>
<pre>    http://github.com/eiro/p5-perlude
</pre>
