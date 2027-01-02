---
title: "CSS::Squish(3)"
name: "css-squish"
section: "3"
letter: "c"
url: "/docs/linux/man/3-css-squish/"
description: "CSS::Squish – Compact many CSS files into one big file"
---

<p>CSS::Squish – Compact many CSS files into one big file</p> <h2>SYNOPSIS</h2>
<pre><code>  use CSS::Squish;
  my $concatenated = CSS::Squish-&gt;concatenate(@files);
  my $squisher = CSS::Squish-&gt;new( roots =&gt; ['/root1', '/root2'] );
  my $concatenated = $squisher-&gt;concatenate(@files);</code></pre><h2>DESCRIPTION</h2>
<p>This module takes a list of CSS files and concatenates them, making sure to honor any valid @import statements included in the files.</p>
<p>The benefit of this is that you get to keep your CSS as individual files, but can serve it to users in one big file, saving the overhead of possibly dozens of HTTP requests.</p>
<p>Following the CSS 2.1 spec, @import statements must be the first rules in a CSS file. Media-specific @import statements will be honored by enclosing the included file in an @media rule. This has the side effect of actually <i>improving</i> compatibility in Internet Explorer, which ignores media-specific @import rules but understands @media rules.</p>
<p>It is possible that future versions will include methods to compact whitespace and other parts of the CSS itself, but this functionality is not supported at the current time.</p> <h2>COMMON METHODS</h2> <h3>new( [roots=&gt;[...]] )</h3>
<p>A constructor. For backward compatibility with versions prior to 0.06 you can still call everything as a class method, but should remember that roots are shared between all callers in this case.</p>
<p>if you're using persistent environment (like mod_perl) then it's very recomended to use objects.</p> <h3>concatenate( @files )</h3>
<p>Takes a list of files to concatenate and returns the results as one big scalar.</p> <h3>concatenate_to( $dest, @files )</h3>
<p>Takes a filehandle to print to and a list of files to concatenate. &quot;concatenate&quot; uses this method with an &quot;open&quot;ed scalar.</p> <h2>RESOLVING METHODS</h2>
<p>The following methods help map URIs to files and find them on the disk.</p>
<p>In common situation you control CSS and can adopt it to use imports with relative URIs and most probably only have to set root(s).</p>
<p>However, you can subclass these methods to parse css files before submitting, implement advanced mapping of URIs to file system and other things.</p>
<p>Mapping works in the following way. When you call concatenate method we get content of file using file_handle method which as well lookup files in roots. If roots are not defined then files are treated as absolute paths or relative to the current directory. Using of absolute paths is not recommended as unhide server dirrectory layout to clients in css comments and as well don't allow to handle @import commands with absolute URIs. When files is found we parse its content for @import commands. On each URI we call resolve_uri method that convert absolute and relative URIs into file paths.</p>
<p>Here is example of processing:</p>

<pre>    roots: /www/overlay/, /www/shared/
    $squisher-&gt;concatenate('/css/main.css');
    
    -&gt;file_handle('/css/main.css');
        -&gt;resolve_file('/css/main.css');
        &lt;- '/www/shared/css/main.css';
    &lt;- handle;
    content parsing
    find '@import url(nav.css)'
    -&gt; resolve_uri('nav.css', '/css/main.css');
    &lt;- '/css/nav.css';
        ... recursivly process file
    find '@import url(/css/another.css)'
    -&gt; resolve_uri('/css/another.css', '/css/main.css');
    &lt;- '/css/another.css'
    ...
</pre> <h3>roots( @dirs )</h3>
<p>A getter/setter for paths to search when looking for files.</p>
<p>The paths specified here are searched for files. This is useful if your server has multiple document roots or document root doesn't match the current dir.</p>
<p>See also 'resolve_file' below.</p> <h3>file_handle( $file )</h3>
<p>Takes a path to a file, resolves (see resolve_file) it and returns a handle.</p>
<p>Returns undef if file couldn't be resolved or it's impossible to open file.</p>
<p>You can subclass it to filter content, process it with templating system or generate it on the fly:</p>

<pre>    package My::CSS::Squish;
    use base qw(CSS::Squish);
    sub file_handle {
        my $self = shift;
        my $file = shift;
        
        my $content = $self-&gt;my_prepare_content($file);
        return undef unless defined $content;
        open my $fh, &quot;&lt;&quot;, \$content or warn &quot;Couldn't open handle: $!&quot;;
        return $fh;
    }
</pre>
<p><b>Note</b> that the file is not resolved yet and is relative to the root(s), so you have to resolve it yourself or call resolve_file method.</p> <h3>resolve_file( $file )</h3>
<p>Lookup file in the root(s) and returns first path it found or undef.</p>
<p>When roots are not set just checks if file exists.</p> <h3>_resolve_file( $file, @roots )</h3>
<p>DEPRECATED. This private method is deprecated and do nothing useful except maintaining backwards compatibility. If you were using it then most probably to find files in roots before submitting them into concatenate method. Now, it's not required and this method returns back file path without changes.</p> <h3>resolve_uri( $uri_string, $base_file )</h3>
<p>Takes an URI and base file path and transforms it into new file path.</p> <h2>BUGS AND SHORTCOMINGS</h2>
<p>At the current time, comments are not skipped. This means comments happening before @import statements at the top of a file will cause the @import rules to not be parsed. Make sure the @import rules are the very first thing in the file (and only one per line). Processing of @import rules stops as soon as the first line that doesn't match an @import rule is encountered.</p>
<p>All other bugs should be reported via &lt;http://rt.cpan.org/Public/Dist/Display.html?Name=CSS-Squish&gt; or bug-CSS-Squish@rt.cpan.org.</p> <h2>AUTHOR</h2>
<p>Thomas Sibley &lt;trs@bestpractical.com&gt;, Ruslan Zakirov &lt;ruz@bestpractical.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2006.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.3 or, at your option, any later version of Perl 5 you may have available.</p>
