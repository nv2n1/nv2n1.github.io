---
title: "Path::IsDev::Result(3)"
name: "path-isdev-result"
section: "3"
letter: "p"
url: "/docs/linux/man/3-path-isdev-result/"
description: "Path::IsDev::Result – Result container"
---

<p>Path::IsDev::Result – Result container</p> <h2>VERSION</h2>
<p>version 1.001003</p> <h2>SYNOPSIS</h2>
<pre><code>    use Path::IsDev::Result;
    my $result = Path::IsDev::Result-&gt;new( path =&gt; '/some/path/that/exists' ):
    if ( $heuristcset-&gt;matches( $result ) ) {
        print Dumper($result);
    }</code></pre><h2>DESCRIPTION</h2>
<p>This is a reasonably new internal component for Path::IsDev.</p>
<p>Its purpose is to communicate state between internal things, and give some sort of introspectable context for why things happened in various places without resorting to spamming debug everywhere.</p>
<p>Now instead of turning on debug, as long as you can get a result, you can inspect and dump that result at the point you need it.</p> <h2>METHODS</h2> <h3>&quot;BUILD&quot;</h3> <h3>&quot;add_reason&quot;</h3>
<p>Call this method from a heuristic to record checking of the heuristic and the relevant meta-data.</p>

<pre>    $result-&gt;add_reason( $heuristic, $matchvalue, $reason_summary, \%contextinfo );
</pre>
<p>For example:</p>

<pre>    sub Foo::matches  {
        my ( $self , $result_object ) = @_;
        if ( $result_object-&gt;path-&gt;child('bar')-&gt;exists ) {
            $result_object-&gt;add_reason( $self, 1, &quot;child 'bar' exists&quot; , {
                child =&gt; 'bar',
                'exists?' =&gt; 1,
                child_path =&gt; $result_object-&gt;path-&gt;child('bar')
            });
            $result_object-&gt;result(1);
            return 1;
        }
        return;
    }
</pre>
<p>Note that here, $matchvalue should be the result of the relevant matching logic, not the global impact.</p>
<p>For instance, &quot;excludes&quot; compositions should still add reasons of &quot;$matchvalue == 1&quot;, but they should not set &quot;$result_object-&gt;result(1)&quot;. ( In fact, setting &quot;result&quot; is the job of the individual heuristic, not the matches that are folded into it )</p> <h2>ATTRIBUTES</h2> <h3>&quot;path&quot;</h3> <h3>&quot;result&quot;</h3> <h3>&quot;reasons&quot;</h3> <h2>AUTHOR</h2>
<p>Kent Fredric &lt;kentnl@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Kent Fredric &lt;kentfredric@gmail.com&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
