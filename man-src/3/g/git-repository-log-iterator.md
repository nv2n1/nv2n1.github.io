---
title: "Git::Repository::Log::Iterator(3)"
name: "git-repository-log-iterator"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-repository-log-iterator/"
description: "Git::Repository::Log::Iterator – Split a git log stream into records"
---

<p>Git::Repository::Log::Iterator – Split a git log stream into records</p> <h2>SYNOPSIS</h2>
<pre><code>    use Git::Repository::Log::Iterator;
    # use a default Git::Repository context
    my $iter = Git::Repository::Log::Iterator-&gt;new('HEAD~10..');
    # or provide an existing instance
    my $iter = Git::Repository::Log::Iterator-&gt;new( $r, 'HEAD~10..' );
    # get the next log record
    while ( my $log = $iter-&gt;next ) {
        ...;
    }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Git::Repository::Log::Iterator&quot; initiates a <b>git log</b> command from a list of paramaters and parses its output to produce Git::Repository::Log objects represening each log item.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    my $iter = Git::Repository::Log::Iterator-&gt;new( @args );
</pre>
<p>Create a new <b>git log</b> stream from the parameter list in @args and return a iterator on it.</p>
<p>&quot;new()&quot; will happily accept any parameters, but note that &quot;Git::Repository::Log::Iterator&quot; expects the output to look like that of &quot;--pretty=raw&quot;, and so will force the the &quot;--pretty&quot; option (in case &quot;format.pretty&quot; is defined in the Git configuration). It will also forcibly remove colored output (using &quot;--color=never&quot;).</p>
<p>Extra output (like patches) will be stored in the &quot;extra&quot; parameter of the Git::Repository::Log object. Decorations will be lost.</p>
<p>When unsupported options are recognized in the parameter list, &quot;new()&quot; will &quot;croak()&quot; with a message advising to use &quot;run( 'log' =&gt; ... )&quot; to parse the output yourself.</p>
<p>The object is really a blessed hash reference, with only two keys:</p>
<dl> 
<dt>cmd</dt> 
<dd>The Git::Repository::Command object running the actual <b>git log</b> command. It might not be defined in some cases (see below &quot;new_from_fh&quot; and &quot;new_from_file&quot;).</dd> 
<dt>fh</dt> 
<dd>The filehandle from which the output of <b>git log</b> is actually read. This is the only attribute needed to run the &quot;next&quot; method.</dd>
</dl> <h3>new_from_fh</h3>
<p>This constructor makes it possible to provide the filehandle directly.</p>
<p>The &quot;cmd&quot; key is not defined when using this constructor.</p> <h3>new_from_file</h3>
<p>This constructor makes it possible to provide a filename that will be &quot;open()&quot;ed to produce a filehandle to read the log stream from.</p>
<p>The &quot;cmd&quot; key is not defined when using this constructor.</p> <h3>next</h3>
<pre>    my $log = $iter-&gt;next;
</pre>
<p>Return the next log item as a Git::Repository::Log object, or nothing if the stream has ended.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2010-2016 Philippe Bruhat (BooK), all rights reserved.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
