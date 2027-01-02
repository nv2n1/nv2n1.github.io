---
title: "Path::Dispatcher(3)"
name: "path-dispatcher"
section: "3"
letter: "p"
url: "/docs/linux/man/3-path-dispatcher/"
description: "Path::Dispatcher – Flexible and extensible dispatch"
---

<p>Path::Dispatcher – Flexible and extensible dispatch</p> <h2>VERSION</h2>
<p>version 1.08</p> <h2>SYNOPSIS</h2>
<pre><code>    use Path::Dispatcher;
    my $dispatcher = Path::Dispatcher-&gt;new;
    $dispatcher-&gt;add_rule(
        Path::Dispatcher::Rule::Regex-&gt;new(
            regex =&gt; qr{^/(foo)/},
            block =&gt; sub { warn shift-&gt;pos(1); },
        )
    );
    $dispatcher-&gt;add_rule(
        Path::Dispatcher::Rule::Tokens-&gt;new(
            tokens    =&gt; ['ticket', 'delete', qr/^\d+$/],
            delimiter =&gt; '/',
            block     =&gt; sub { delete_ticket(shift-&gt;pos(3)) },
        )
    );
    my $dispatch = $dispatcher-&gt;dispatch("/foo/bar");
    die "404" unless $dispatch-&gt;has_matches;
    $dispatch-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>We really like Jifty::Dispatcher and wanted to use it for Prophet's command line.</p>
<p>The basic operation is that of dispatch. Dispatch takes a path and a list of rules, and it returns a list of matches. From there you can &quot;run&quot; the rules that matched. These phases are distinct so that, if you need to, you can inspect which rules were matched without ever running their codeblocks.</p>
<p>Tab completion support is also available (see in particular &quot;How can I configure tab completion for shells?&quot; in Path::Dispatcher::Cookbook) for the dispatchers you write.</p>
<p>Each rule may take a variety of different forms (which I think justifies the &quot;flexible&quot; adjective in the module's description). Some of the rule types are:</p>
<dl> 
<dt>Path::Dispatcher::Rule::Regex</dt> 
<dd>Matches the path against a regular expression.</dd> 
<dt>Path::Dispatcher::Rule::Enum</dt> 
<dd>Match one of a set of strings.</dd> 
<dt>Path::Dispatcher::Rule::CodeRef</dt> 
<dd>Execute a coderef to determine whether the path matches the rule. So you can do anything you like. Though writing a domain-specific rule (see below) will enable better introspection and encoding intent.</dd> 
<dt>Path::Dispatcher::Rule::Dispatch</dt> 
<dd>Use another Path::Dispatcher to match the path. This facilitates both extending dispatchers (a bit like subclassing) and delegating to plugins.</dd>
</dl>
<p>Since Path::Dispatcher is designed with good object-oriented programming practices, you can also write your own domain-specific rule classes (which earns it the &quot;extensible&quot; adjective). For example, in Prophet, we have a custom rule for matching, and tab completing, record IDs.</p>
<p>You may want to use Path::Dispatcher::Declarative which gives you some sugar inspired by Jifty::Dispatcher.</p> <h2>ATTRIBUTES</h2> <h3>rules</h3>
<p>A list of Path::Dispatcher::Rule objects.</p> <h2>METHODS</h2> <h3>add_rule</h3>
<p>Adds a Path::Dispatcher::Rule to the end of this dispatcher's rule set.</p> <h3>dispatch path -&gt; dispatch</h3>
<p>Takes a string (the path) and returns a Path::Dispatcher::Dispatch object representing a list of matches (Path::Dispatcher::Match objects).</p> <h3>run path, args</h3>
<p>Dispatches on the path and then invokes the &quot;run&quot; method on the Path::Dispatcher::Dispatch object, for when you don't need to inspect the dispatch.</p>
<p>The args are passed down directly into each rule codeblock. No other args are given to the codeblock.</p> <h3>complete path -&gt; strings</h3>
<p>Given a path, consult each rule for possible completions for the path. This is intended for tab completion. You can use it with Term::ReadLine like so:</p>

<pre>    $term-&gt;Attribs-&gt;{completion_function} = sub {
        my ($last_word, $line, $start) = @_;
        my @matches = map { s/^.* //; $_ } $dispatcher-&gt;complete($line);
        return @matches;
    };
</pre>
<p>This API is experimental and subject to change. In particular I think I want to return an object that resembles Path::Dispatcher::Dispatch.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>&lt;http://sartak.org/talks/yapc-na-2010/path-dispatcher/&gt;</dt> 
 
<dt>&lt;http://sartak.org/talks/yapc-asia-2010/evolution-of-path-dispatcher/&gt;</dt> 
 
<dt>&lt;http://github.com/miyagawa/plack-dispatching-samples&gt;</dt> 
 
<dt>Jifty::Dispatcher</dt> 
 
<dt>Catalyst::Dispatcher</dt> 
 
<dt>Mojolicious::Dispatcher</dt> 
 
<dt>Path::Router</dt> 
 
<dt>Router::Simple</dt> 
 
<dt>&lt;http://github.com/bestpractical/path-dispatcher-debugger&gt; - Not quite ready for release</dt> 

</dl> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Path-Dispatcher&gt; (or bug-Path-Dispatcher@rt.cpan.org &lt;mailto:bug-Path-Dispatcher@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>Shawn M Moore, &quot;&lt;sartak at bestpractical.com&gt;&quot;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>sartak &lt;sartak@e417ac7c-1bcc-0310-8ffa-8f5827389a85&gt;</li> <li>Shawn M Moore &lt;sartak@bestpractical.com&gt;</li> <li>Shawn M Moore &lt;sartak@gmail.com&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>robertkrimen &lt;robertkrimen@gmail.com&gt;</li> <li>Aaron Trevena &lt;aaron@aarontrevena.co.uk&gt;</li> <li>David Pottage &lt;david@chrestomanci.org&gt;</li> <li>Shawn M Moore &lt;code@sartak.org&gt;</li> <li>Shawn M Moore &lt;shawn.moore@iinteractive.com&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Shawn M Moore &lt;shawn@bestpractical.com&gt;</li> <li>clkao &lt;clkao@e417ac7c-1bcc-0310-8ffa-8f5827389a85&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020 by Shawn M Moore.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
