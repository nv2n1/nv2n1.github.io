---
title: "Data::Phrasebook::Generic(3)"
name: "data-phrasebook-generic"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-phrasebook-generic/"
description: "Data::Phrasebook::Generic – Base class for Phrasebook Models"
---

<p>Data::Phrasebook::Generic – Base class for Phrasebook Models</p> <h2>SYNOPSIS</h2>
<pre><code>    use Data::Phrasebook;
    my $q = Data::Phrasebook-&gt;new(
        class  =&gt; 'Fnerk',
        loader =&gt; 'XML',
        file   =&gt; 'phrases.xml',
        dict   =&gt; 'English',
    );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a base class for phrasebook implementations.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<p>&quot;new&quot; takes an optional hash of arguments. Each value in the hash is given as an argument to a method of the same name as the key.</p>
<p>This constructor should <b>never</b> need to be called directly as Phrasebook creation should go through the Data::Phrasebook factory.</p>
<p>Subclasses should provide at least an accessor method to retrieve values for a named key. Further methods can be overloaded, but must retain a standard API to the overloaded method.</p>
<p>All, or at least <i>most</i>, phrasebook implementations should inherit from <b>this</b> class.</p> <h2>METHODS</h2> <h3>loader</h3>
<p>Set, or get, the loader class. Uses a default if none have been specified. See Data::Phrasebook::Loader.</p> <h3>unload</h3>
<p>Called by the <b>file()</b> and <b>dict()</b> methods when a fresh file or dictionary is specified, and reloading is required.</p> <h3>loaded</h3>
<p>Accessor to determine whether the current dictionary has been loaded</p> <h3>file</h3>
<p>A description of a file that is passed to the loader. In most cases, this is a file. A loader that gets its data from a database could conceivably have this as a hash like thus:</p>

<pre>   $q-&gt;file( {
       dsn =&gt; &quot;dbi:SQLite:dbname=bookdb&quot;,
       table =&gt; 'phrases',
   } );
</pre>
<p>That is, which loader you use determines what your &quot;file&quot; looks like.</p>
<p>The default loader takes just an ordinary filename.</p> <h3>dict</h3>
<p>Accessor to store the dictionary to be used.</p> <h3>dicts</h3>
<p>Having instantiated the &quot;Data::Phrasebook&quot; object class, and using the &quot;file&quot; attribute as a directory path, the object can return a list of the current dictionaries available (provided the plugin supports it) as:</p>

<pre>  my $pb = Data::Phrasebook-&gt;new(
    loader =&gt; 'Text',
    file   =&gt; '/tmp/phrasebooks',
  );
  my @dicts = $pb-&gt;dicts;
</pre>
<p>or</p>

<pre>  my @dicts = $pb-&gt;dicts( $path );
</pre> <h3>keywords</h3>
<p>Having instantiated the &quot;Data::Phrasebook&quot; object class, using the &quot;dict&quot; attribute as required, the object can return a list of the current keywords available (provided the plugin supports it) as:</p>

<pre>  my $pb = Data::Phrasebook-&gt;new(
    loader =&gt; 'Text',
    file   =&gt; '/tmp/phrasebooks',
    dict   =&gt; 'TEST',
  );
  my @keywords = $pb-&gt;keywords;
</pre>
<p>or</p>

<pre>  my @keywords = $pb-&gt;keywords( $dict );
</pre>
<p>Note the list will be a combination of the default and any named dictionary. However, not all Loader plugins may support the second usage.</p> <h3>data</h3>
<p>Loads the data source, if not already loaded, and returns the data block associated with the given key.</p>

<pre>    my $data = $self-&gt;data($key);
</pre>
<p>This is typically only used internally by implementations, not the end user.</p> <h3>delimiters</h3>
<p>Returns or sets the current delimiters for substitution variables. Must be a regular expression with at least one capture group.</p>
<p>The example below shows the default ':variable' style regex.</p>

<pre>   $q-&gt;delimiters( qr{ :(\w+) }x );
</pre>
<p>The example below shows a Template Toolkit style regex.</p>

<pre>   $q-&gt;delimiters( qr{ \[% \s* (\w+) \s* %\] }x );
</pre>
<p>In addition to the delimiter pattern, an optional setting to suppress missing value errors can be passed after the pattern. If set to a true value, will turn any unmatched delimiter patterns to an empty string.</p> <h2>SEE ALSO</h2>
<p>Data::Phrasebook, Data::Phrasebook::Loader.</p> <h2>SUPPORT</h2>
<p>Please see the README file.</p> <h2>AUTHOR</h2>
<pre>  Original author: Iain Campbell Truskett (16.07.1979 - 29.12.2003)
  Maintainer: Barbie &lt;barbie@cpan.org&gt; since January 2004.
  for Miss Barbell Productions &lt;http://www.missbarbell.co.uk&gt;.
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<pre>  Copyright (C) 2003 Iain Truskett.
  Copyright (C) 2004-2013 Barbie for Miss Barbell Productions.
  This distribution is free software; you can redistribute it and/or
  modify it under the Artistic License v2.
</pre>
