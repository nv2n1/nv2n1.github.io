---
title: "Redis::Fast::List(3)"
name: "redis-fast-list"
section: "3"
letter: "r"
url: "/docs/linux/man/3-redis-fast-list/"
description: "Redis::Fast::List"
---

<pre>    Redis::Fast::List - tie Perl arrays to Redis lists
</pre> <h2>SYNOPSYS</h2>
<pre>    tie @my_list, 'Redis::Fast::List', 'list_name', @Redis_new_parameters;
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
</pre>
