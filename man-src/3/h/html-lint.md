---
title: "HTML::Lint(3)"
name: "html-lint"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-lint/"
description: "HTML::Lint – check for HTML errors in a string or file"
---

<p>HTML::Lint – check for HTML errors in a string or file</p> <h2>VERSION</h2>
<p>Version 2.32</p> <h2>SYNOPSIS</h2>
<pre><code>    my $lint = HTML::Lint-&gt;new;
    $lint-&gt;only_types( HTML::Lint::Error::STRUCTURE );
    # Parse lines of data.
    $lint-&gt;newfile( $filename );
    while ( my $line = &lt;&gt; ) {
        $lint-&gt;parse( $line );
    }
    $lint-&gt;eof();
    # Or, parse an entire file at once.
    $lint-&gt;parse_file( $filename );
    # Fetch the errors that the linter found.
    my $error_count = $lint-&gt;errors;
    foreach my $error ( $lint-&gt;errors ) {
        print $error-&gt;as_string, "\n";
    }</code></pre><p>HTML::Lint also comes with a wrapper program called weblint that handles linting from the command line:</p><pre><code>    $ weblint http://www.cnn.com/
    http://www.cnn.com/ (395:83) &lt;IMG SRC="spacer.gif"&gt; tag has no HEIGHT and WIDTH attributes.
    http://www.cnn.com/ (395:83) &lt;IMG SRC="goofus.gif"&gt; does not have ALT text defined
    http://www.cnn.com/ (396:217) Unknown element &lt;nobr&gt;
    http://www.cnn.com/ (396:241) &lt;/nobr&gt; with no opening &lt;nobr&gt;
    http://www.cnn.com/ (842:7) target attribute in &lt;a&gt; is repeated</code></pre><p>And finally, you can also get Apache::HTML::Lint that passes any mod_perl-generated code through HTML::Lint and get it dumped into your Apache error_log.</p><pre><code>    [Mon Jun  3 14:03:31 2002] [warn] /foo.pl (1:45) &lt;/p&gt; with no opening &lt;p&gt;
    [Mon Jun  3 14:03:31 2002] [warn] /foo.pl (1:49) Unknown element &lt;gronk&gt;
    [Mon Jun  3 14:03:31 2002] [warn] /foo.pl (1:56) Unknown attribute "x" for tag &lt;table&gt;</code></pre><h2>METHODS</h2>
<p>NOTE: Some of these methods mirror HTML::Parser's methods, but HTML::Lint is not a subclass of HTML::Parser.</p> <h3><b>new()</b></h3>
<p>Create an HTML::Lint object, which inherits from HTML::Parser. You may pass the types of errors you want to check for in the &quot;only_types&quot; parm.</p>

<pre>    my $lint = HTML::Lint-&gt;new( only_types =&gt; HTML::Lint::Error::STRUCTURE );
</pre>
<p>If you want more than one, you must pass an arrayref:</p>

<pre>    my $lint = HTML::Lint-&gt;new(
        only_types =&gt; [HTML::Lint::Error::STRUCTURE, HTML::Lint::Error::FLUFF] );
</pre> <h3>$lint-&gt;<b>parser()</b></h3>
<p>Returns the parser object for this object, creating one if necessary.</p> <h3>$lint-&gt;parse( $text )</h3> <h3>$lint-&gt;parse( $code_ref )</h3>
<p>Passes in a chunk of HTML to be linted, either as a piece of text, or a code reference. See HTML::Parser's &quot;parse_file&quot; method for details.</p> <h3>$lint-&gt;parse_file( $file )</h3>
<p>Analyzes HTML directly from a file. The $file argument can be a filename, an open file handle, or a reference to an open file handle. See HTML::Parser's &quot;parse_file&quot; method for details.</p> <h3>$lint-&gt;<b>eof()</b></h3>
<p>Signals the end of a block of text getting passed in. This must be called to make sure that all parsing is complete before looking at errors.</p>
<p>Any parameters (and there shouldn't be any) are passed through to HTML::Parser's <b>eof()</b> method.</p> <h3>$lint-&gt;<b>errors()</b></h3>
<p>In list context, &quot;errors&quot; returns all of the errors found in the parsed text. Each error is an object of the type HTML::Lint::Error.</p>
<p>In scalar context, it returns the number of errors found.</p> <h3>$lint-&gt;<b>clear_errors()</b></h3>
<p>Clears the list of errors, in case you want to print and clear, print and clear.</p> <h3>$lint-&gt;only_types( $type1[, $type2...] )</h3>
<p>Specifies to only want errors of a certain type.</p>

<pre>    $lint-&gt;only_types( HTML::Lint::Error::STRUCTURE );
</pre>
<p>Calling this without parameters makes the object return all possible errors.</p>
<p>The error types are &quot;STRUCTURE&quot;, &quot;HELPER&quot; and &quot;FLUFF&quot;. See HTML::Lint::Error for details on these types.</p> <h3>$lint-&gt;gripe( $errcode, [$key1=&gt;$val1, ...] )</h3>
<p>Adds an error message, in the form of an HTML::Lint::Error object, to the list of error messages for the current object. The file, line and column are automatically passed to the HTML::Lint::Error constructor, as well as whatever other key value pairs are passed.</p>
<p>For example:</p>

<pre>    $lint-&gt;gripe( 'attr-repeated', tag =&gt; $tag, attr =&gt; $attr );
</pre>
<p>Usually, the user of the object won't call this directly, but just in case, here you go.</p> <h3>$lint-&gt;newfile( $filename )</h3>
<p>Call &quot;newfile()&quot; whenever you switch to another file in a batch of linting. Otherwise, the object thinks everything is from the same file. Note that the list of errors is NOT cleared.</p>
<p>Note that <i></i><i>$filename</i><i></i> does NOT need to match what's put into &quot;parse()&quot; or &quot;parse_file()&quot;. It can be a description, a URL, or whatever.</p>
<p>You should call &quot;newfile()&quot; even if you are only validating one file. If you do not call &quot;newfile()&quot; then your errors will not have a filename attached to them.</p> <h2>MODIFYING HTML::LINT'S BEHAVIOR</h2>
<p>Sometimes you'll have HTML that for some reason cannot conform to HTML::Lint's expectations. For those instances, you can use HTML comments to modify HTML::Lint's behavior.</p>
<p>Say you have an image where for whatever reason you can't get dimensions for the image. This HTML snippet:</p>

<pre>    &lt;img src=&quot;logo.png&quot; height=&quot;120&quot; width=&quot;50&quot; alt=&quot;Company logo&quot;&gt;
    &lt;img src=&quot;that.png&quot;&gt;
</pre>
<p>causes this error:</p>

<pre>    foo.html (14:20) &lt;img src=&quot;that.png&quot;&gt; tag has no HEIGHT and WIDTH attributes
</pre>
<p>But if for some reason you can't get those dimensions when you build the page, you can at least stop HTML::Lint complaining about it.</p>

<pre>    &lt;img src=&quot;this.png&quot; height=&quot;120&quot; width=&quot;50&quot; alt=&quot;Company logo&quot;&gt;
    &lt;!-- html-lint elem-img-sizes-missing: off, elem-img-alt-missing: off --&gt;
    &lt;img src=&quot;that.png&quot;&gt;
    &lt;!-- html-lint elem-img-sizes-missing: on, elem-img-alt-missing: off --&gt;
</pre>
<p>If you want to turn off all HTML::Lint warnings for a block of code, use</p>

<pre>    &lt;!-- html-lint all: off --&gt;
</pre>
<p>And turn them back on with</p>

<pre>    &lt;!-- html-lint all: on --&gt;
</pre>
<p>You don't have to use &quot;on&quot; and &quot;off&quot;. For &quot;on&quot;, you can use &quot;true&quot; or &quot;1&quot;. For &quot;off&quot;, you can use &quot;0&quot; or &quot;false&quot;.</p>
<p>For a list of possible errors and their codes, see HTML::Lint::Error, or run <i>perldoc HTML::Lint::Error</i>.</p> <h2>BUGS, WISHES AND CORRESPONDENCE</h2>
<p>All bugs and requests are now being handled through GitHub.</p>

<pre>    https://github.com/petdance/html-lint/issues
</pre>
<p>DO NOT send bug reports to http://rt.cpan.org/ or http://code.google.com/</p> <h2>TODO</h2>
<ul> <li>Check for attributes that require values</li> <li>&lt;TABLE&gt;s that have no rows.</li> <li>Form fields that aren't in a FORM</li> <li>DIVs with nothing in them.</li> <li>HEIGHT= that have percents in them.</li> <li>Check for goofy stuff like:  <pre>    &lt;b&gt;&lt;li&gt;&lt;/b&gt;&lt;b&gt;Hello Reader - Spanish Level 1 (K-3)&lt;/b&gt;
    </pre> </li>
</ul> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2005-2018 Andy Lester.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the Artistic License v2.0.</p>
<p>http://www.opensource.org/licenses/Artistic-2.0</p>
<p>Please note that these modules are not products of or supported by the employers of the various contributors to the code.</p> <h2>AUTHOR</h2>
<p>Andy Lester, andy at petdance.com</p>
