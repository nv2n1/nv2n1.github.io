---
title: "Redis::List(3)"
name: "redis-list"
section: "3"
letter: "r"
url: "/docs/linux/man/3-redis-list/"
description: "Redis::List – tie Perl arrays to Redis lists"
---

<p>Redis::List – tie Perl arrays to Redis lists</p> <h2>VERSION</h2>
<p>version 2.000</p> <h2>SYNOPSYS</h2>
<pre>    tie @my_list, 'Redis::List', 'list_name', @Redis_new_parameters;
    $value = $my_list[$index];
    $my_list[$index] = $value;
    $count = @my_list;
    push @my_list, 'values';
    $value = pop @my_list;
    unshift @my_list, 'values';
    $value = shift @my_list;
    ## NOTE: fourth parameter of splice is *NOT* supported for now
    @other_list = splice(@my_list, 2, 3);
    @my_list = ();
</pre> <h2>AUTHORS</h2>
<ul> <li>Pedro Melo &lt;melo@cpan.org&gt;</li> <li>Damien Krotkine &lt;dams@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2015 by Pedro Melo, Damien Krotkine.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
