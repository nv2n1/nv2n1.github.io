---
title: "File::Find::Rule::Procedural(3)"
name: "file-find-rule-procedural"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-find-rule-procedural/"
description: "File::Find::Rule::Procedural – File::Find::Rule's procedural interface"
---

<p>File::Find::Rule::Procedural – File::Find::Rule's procedural interface</p> <h2>SYNOPSIS</h2>
<pre><code>  use File::Find::Rule;
  # find all .pm files, procedurally
  my @files = find(file =&gt; name =&gt; '*.pm', in =&gt; \@INC);</code></pre><h2>DESCRIPTION</h2>
<p>In addition to the regular object-oriented interface, File::Find::Rule provides two subroutines for you to use.</p>
<dl> 
<dt>find( @clauses )</dt> 
 
<dt>rule( @clauses )</dt> 
<dd>&quot;find&quot; and &quot;rule&quot; can be used to invoke any methods available to the OO version. &quot;rule&quot; is a synonym for &quot;find&quot;</dd>
</dl>
<p>Passing more than one value to a clause is done with an anonymous array:</p>

<pre> my $finder = find( name =&gt; [ '*.mp3', '*.ogg' ] );
</pre>
<p>&quot;find&quot; and &quot;rule&quot; both return a File::Find::Rule instance, unless one of the arguments is &quot;in&quot;, in which case it returns a list of things that match the rule.</p>

<pre> my @files = find( name =&gt; [ '*.mp3', '*.ogg' ], in =&gt; $ENV{HOME} );
</pre>
<p>Please note that &quot;in&quot; will be the last clause evaluated, and so this code will search for mp3s regardless of size.</p>

<pre> my @files = find( name =&gt; '*.mp3', in =&gt; $ENV{HOME}, size =&gt; '&lt;2k' );
                                                    ^
                                                    |
               Clause processing stopped here ------/
</pre>
<p>It is also possible to invert a single rule by prefixing it with &quot;!&quot; like so:</p>

<pre> # large files that aren't videos
 my @files = find( file    =&gt;
                   '!name' =&gt; [ '*.avi', '*.mov' ],
                   size    =&gt; '&gt;20M',
                   in      =&gt; $ENV{HOME} );
</pre> <h2>AUTHOR</h2>
<p>Richard Clamp &lt;richardc@unixbeard.net&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003 Richard Clamp. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>File::Find::Rule</p>
