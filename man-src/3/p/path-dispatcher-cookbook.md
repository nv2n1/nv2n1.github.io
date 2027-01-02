---
title: "Path::Dispatcher::Cookbook(3)"
name: "path-dispatcher-cookbook"
section: "3"
letter: "p"
url: "/docs/linux/man/3-path-dispatcher-cookbook/"
description: "Path::Dispatcher::Cookbook – A cookbook for Path::Dispatcher"
---

<p>Path::Dispatcher::Cookbook – A cookbook for Path::Dispatcher</p> <h2>VERSION</h2>
<p>version 1.08</p> <h2>NAME</h2>
<p>Path::Dispatcher::Cookbook - A cookbook for Path::Dispatcher</p> <h2>RECIPES</h2> <h3>How can I change the path delimiter from a space ' ' to a slash '/'?</h3>
<p>When importing the Path::Dispatcher::Declarative sugar, specify the &quot;token_delimiter&quot; option for the &quot;default&quot; group.</p>

<pre>    package My::Dispatcher;
    use Path::Dispatcher::Declarative -base, -default =&gt; {
        token_delimiter =&gt; '/',
    };
</pre>
<p>Or define a subclass of Path::Dispatcher::Declarative with a &quot;token_delimiter&quot; method:</p>

<pre>    package Web::Dispatcher::Maker;
    use base 'Path::Dispatcher::Declarative';
    use constant token_delimiter =&gt; '/';
    package My::Dispatcher;
    use Web::Dispatcher::Maker -base;
</pre> <h3>How can I do rule chaining (like in Catalyst)?</h3>
<p>You can use a &quot;chain&quot; rule approximate chaining behavior:</p>

<pre>    package MyDispatcher;
    use Path::Dispatcher::Declarative -base;
    under show =&gt; sub {
        chain {
            print &quot;Displaying &quot;;
        };
        on inventory =&gt; sub {
            print &quot;inventory:\n&quot;;
            ...
        };
        on score =&gt; sub {
            print &quot;score:\n&quot;;
            ...
        };
    };
    package main;
    MyDispatcher-&gt;run(&quot;show inventory&quot;); # &quot;Displaying inventory:\n ...&quot;
    MyDispatcher-&gt;run(&quot;show score&quot;); # &quot;Displaying score:\n ...&quot;
</pre> <h3>How can I configure tab completion for shells?</h3>
<p>First add a dispatcher rule for generating completions based on the path. Here we name it _gencomp, so that if the user types &quot;app _gencomp hel&quot; it will print out the various completions of &quot;hel&quot;.</p>

<pre>    on qr/^_gencomp\s*(.*)/ =&gt; sub {
        my $prefix = shift-&gt;pos(1);
        $prefix = &quot;&quot; if !defined($prefix);
        print &quot;$_\n&quot; for dispatcher-&gt;complete($prefix);
    };
</pre>
<p>Then tell your shell about how to use _gencomp. For zsh it might look like this (replace &quot;APP&quot; with your binary name):</p>

<pre>    /usr/share/zsh/site-functions/_APP:
        #compdef APP
        typeset -a APP_completions
        APP_completions=($($words[1] _gencomp $words[2,-1]))
        compadd $APP_completions
</pre>
<p>For bash it might look like this:</p>

<pre>    /etc/bash_completion.d/APP.bash:
        function _APP_()
        {
            COMPREPLY=($($1 _gencomp ${COMP_WORDS[COMP_CWORD]}))
        }
        complete -F _APP_ APP
</pre> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Path-Dispatcher&gt; (or bug-Path-Dispatcher@rt.cpan.org &lt;mailto:bug-Path-Dispatcher@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>Shawn M Moore, &quot;&lt;sartak at bestpractical.com&gt;&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020 by Shawn M Moore.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
