---
title: "Path::IsDev::Object(3)"
name: "path-isdev-object"
section: "3"
letter: "p"
url: "/docs/linux/man/3-path-isdev-object/"
description: "Path::IsDev::Object – Object Oriented guts for IsDev export"
---

<p>Path::IsDev::Object – Object Oriented guts for IsDev export</p> <h2>VERSION</h2>
<p>version 1.001003</p> <h2>SYNOPSIS</h2>
<pre><code>    use Path::IsDev::Object;
    my $dev = Path::IsDev::Object-&gt;new();
    my $dev = Path::IsDev::Object-&gt;new( set =&gt; 'MySet' );
    if ( $dev-&gt;matches($path) ){
        print "$path is dev";
    }</code></pre><h2>DESCRIPTION</h2>
<p>Exporting functions is handy for end users, but quickly becomes a huge headache when you're trying to chain them.</p>
<p>e.g: If you're writing an exporter yourself, and you want to wrap responses from an exported symbol, while passing through user configuration =&gt; Huge headache.</p>
<p>So the exporter based interface is there for people who don't need anything fancy, while the Object based interface is there for people with more complex requirements.</p> <h2>METHODS</h2> <h3>&quot;matches&quot;</h3>
<p>Determine if a given path satisfies the &quot;set&quot;</p>

<pre>    if( $o-&gt;matches($path) ){
        print &quot;We have a match!&quot;;
    }
</pre> <h2>ATTRIBUTES</h2> <h3>&quot;set&quot;</h3>
<p>The name of the &quot;HeuristicSet::&quot; to use.</p>
<p>Default is &quot;Basic&quot;, or the value of $ENV{PATH_ISDEV_DEFAULT_SET}</p> <h3>&quot;set_prefix&quot;</h3>
<p>The &quot;HeuristicSet&quot; prefix to use to expand &quot;set&quot; to a module name.</p>
<p>Default is &quot;Path::IsDev::HeuristicSet&quot;</p> <h3>&quot;set_module&quot;</h3>
<p>The fully qualified module name.</p>
<p>Composed by joining &quot;set&quot; and &quot;set_prefix&quot;</p> <h3>&quot;loaded_set_module&quot;</h3>
<p>An accessor which returns a module name after loading it.</p> <h2>PRIVATE METHODS</h2> <h3>&quot;_instance_id&quot;</h3>
<p>An opportunistic sequence number for help with debug messages.</p>
<p>Note: This is not guaranteed to be unique per instance, only guaranteed to be constant within the life of the object.</p>
<p>Based on &quot;refaddr&quot;, and giving out new ids when new &quot;refaddr&quot;'s are seen.</p> <h3>&quot;_debug&quot;</h3>
<p>The debugger callback.</p>

<pre>    export PATH_ISDEV_DEBUG=1
</pre>
<p>to get debug info.</p> <h3>&quot;_with_debug&quot;</h3>
<p>Wrap calls to Path::IsDev::debug to have a prefix with an object identifier.</p>

<pre>    $ob-&gt;_with_debug(sub{
        # Path::Tiny::debug now localised.
    });
</pre> <h3>&quot;BUILD&quot;</h3>
<p>&quot;BUILD&quot; is an implementation detail of &quot;Class::Tiny&quot;.</p>
<p>This module hooks &quot;BUILD&quot; to give a self report of the object to *STDERR after &quot;-&gt;new&quot; when under $DEBUG</p> <h3>&quot;_matches&quot;</h3>
<pre>    my $result = $o-&gt;matches( $path );
</pre>
<p>$result here will be a constructed &quot;Path::IsDev::Result&quot;.</p>
<p>Note this method may be handy for debugging, but you should still call &quot;matches&quot; for all real code.</p> <h2>AUTHOR</h2>
<p>Kent Fredric &lt;kentnl@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Kent Fredric &lt;kentfredric@gmail.com&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
