---
title: "CPANPLUS::Module::Author(3)"
name: "cpanplus-module-author"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpanplus-module-author/"
description: "CPANPLUS::Module::Author – CPAN author object for CPANPLUS"
---

<p>CPANPLUS::Module::Author – CPAN author object for CPANPLUS</p> <h2>SYNOPSIS</h2>
<pre><code>    my $author = CPANPLUS::Module::Author-&gt;new(
                    author  =&gt; 'Jack Ashton',
                    cpanid  =&gt; 'JACKASH',
                    _id     =&gt; INTERNALS_OBJECT_ID,
                );
    $author-&gt;cpanid;
    $author-&gt;author;
    $author-&gt;email;
    @dists  = $author-&gt;distributions;
    @mods   = $author-&gt;modules;
    @accessors = CPANPLUS::Module::Author-&gt;accessors;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;CPANPLUS::Module::Author&quot; creates objects from the information in the source files. These can then be used to query on.</p>
<p>These objects should only be created internally. For &quot;fake&quot; objects, there's the &quot;CPANPLUS::Module::Author::Fake&quot; class.</p> <h2>ACCESSORS</h2>
<p>An objects of this class has the following accessors:</p>
<dl> 
<dt>author</dt> 
<dd>Name of the author.</dd> 
<dt>cpanid</dt> 
<dd>The CPAN id of the author.</dd> 
<dt>email</dt> 
<dd>The email address of the author, which defaults to '' if not provided.</dd> 
<dt>parent</dt> 
<dd>The &quot;CPANPLUS::Internals::Object&quot; that spawned this module object.</dd>
</dl> <h2>METHODS</h2> <h3>$auth = CPANPLUS::Module::Author-&gt;new( author =&gt; AUTHOR_NAME, cpanid =&gt; CPAN_ID, _id =&gt; INTERNALS_ID [, email =&gt; AUTHOR_EMAIL] )</h3>
<p>This method returns a &quot;CPANPLUS::Module::Author&quot; object, based on the given parameters.</p>
<p>Returns false on failure.</p> <h3>@mod_objs = $auth-&gt;<b>modules()</b></h3>
<p>Return a list of module objects this author has released.</p> <h3>@dists = $auth-&gt;<b>distributions()</b></h3>
<p>Returns a list of module objects representing all the distributions this author has released.</p> <h2>CLASS METHODS</h2> <h3>accessors ()</h3>
<p>Returns a list of all accessor methods to the object</p>
