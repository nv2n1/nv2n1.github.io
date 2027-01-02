---
title: "Data::Munge(3)"
name: "data-munge"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-munge/"
description: "Data::Munge – various utility functions"
---

<p>Data::Munge – various utility functions</p> <h2>SYNOPSIS</h2>
<pre><code>    use Data::Munge;
    my $re = list2re qw/f ba foo bar baz/;
    # $re = qr/bar|baz|foo|ba|f/;
    print byval { s/foo/bar/ } $text;
    # print do { my $tmp = $text; $tmp =~ s/foo/bar/; $tmp };
    foo(mapval { chomp } @lines);
    # foo(map { my $tmp = $_; chomp $tmp; $tmp } @lines);
    print replace('Apples are round, and apples are juicy.', qr/apples/i, 'oranges', 'g');
    # "oranges are round, and oranges are juicy."
    print replace('John Smith', qr/(\w+)\s+(\w+)/, '$2, $1');
    # "Smith, John"
    my $trimmed = trim "  a b c ";
    # "a b c"
    my $x = 'bar';
    if (elem $x, [qw(foo bar baz)]) { ... }
    # executes: $x is an element of the arrayref
    my $contents = slurp $fh;  # or: slurp *STDIN
    # reads all data from a filehandle into a scalar
    my $t = is_callable(sub {});   # true
    my $f = is_callable("hello");  # false
    eval_string('print "hello world\\n"');  # says hello
    eval_string('die');  # dies
    eval_string('{');    # throws a syntax error
    my $fac = rec {
      my ($rec, $n) = @_;
      $n &lt; 2 ? 1 : $n * $rec-&gt;($n - 1)
    };
    print $fac-&gt;(5);  # 120
    if ("hello, world!" =~ /(\w+), (\w+)/) {
      my @captured = submatches;
      # @captured = ("hello", "world")
    }</code></pre><h2>DESCRIPTION</h2>
<p>This module defines a few generally useful utility functions. I got tired of redefining or working around them, so I wrote this module.</p> <h3>Functions</h3>
<dl> 
<dt>list2re LIST</dt> 
<dd>Converts a list of strings to a regex that matches any of the strings. Especially useful in combination with &quot;keys&quot;. Example:  <pre>    my $re = list2re keys %hash;
    $str =~ s/($re)/$hash{$1}/g;
    </pre> <p>This function takes special care to get several edge cases right:</p> </dd>
</dl> <ul> <li>Empty list: An empty argument list results in a regex that doesn't match anything.</li> <li>Empty string: An argument list consisting of a single empty string results in a regex that matches the empty string (and nothing else).</li> <li>Prefixes: The input strings are sorted by descending length to ensure longer matches are tried before shorter matches. Otherwise &quot;list2re('ab', 'abcd')&quot; would generate &quot;qr/ab|abcd/&quot;, which (on its own) can never match &quot;abcd&quot; (because &quot;ab&quot; is tried first, and it always succeeds where &quot;abcd&quot; could).</li>
</ul> 
<dl> 
<dt>byval BLOCK SCALAR</dt> 
<dd>Takes a code block and a value, runs the block with $_ set to that value, and returns the final value of $_. The global value of $_ is not affected. $_ isn't aliased to the input value either, so modifying $_ in the block will not affect the passed in value. Example:  <pre>    foo(byval { s/!/?/g } $str);
    # Calls foo() with the value of $str, but all '!' have been replaced by '?'.
    # $str itself is not modified.
    </pre> <p>Since perl 5.14 you can also use the &quot;/r&quot; flag:</p>  <pre>    foo($str =~ s/!/?/gr);
    </pre> <p>But &quot;byval&quot; works on all versions of perl and is not limited to &quot;s///&quot;.</p> </dd> 
<dt>mapval BLOCK LIST</dt> 
<dd>Works like a combination of &quot;map&quot; and &quot;byval&quot;; i.e. it behaves like &quot;map&quot;, but $_ is a copy, not aliased to the current element, and the return value is taken from $_ again (it ignores the value returned by the block). Example:  <pre>    my @foo = mapval { chomp } @bar;
    # @foo contains a copy of @bar where all elements have been chomp'd.
    # This could also be written as chomp(my @foo = @bar); but that's not
    # always possible.
    </pre> </dd> 
<dt>submatches</dt> 
<dd>Returns a list of the strings captured by the last successful pattern match. Normally you don't need this function because this is exactly what &quot;m//&quot; returns in list context. However, &quot;submatches&quot; also works in other contexts such as the RHS of &quot;s//.../e&quot;.</dd> 
<dt>replace STRING, REGEX, REPLACEMENT, FLAG</dt> 
 
<dt>replace STRING, REGEX, REPLACEMENT</dt> 
<dd>A clone of javascript's &quot;String.prototype.replace&quot;. It works almost the same as &quot;byval { s/REGEX/REPLACEMENT/FLAG } STRING&quot;, but with a few important differences. REGEX can be a string or a compiled &quot;qr//&quot; object. REPLACEMENT can be a string or a subroutine reference. If it's a string, it can contain the following replacement patterns:</dd>
</dl> <dl> 
<dt>$$</dt> 
<dd>Inserts a '$'.</dd> 
<dt>$&amp;</dt> 
<dd>Inserts the matched substring.</dd> 
<dt>&quot;$`&quot;</dt> 
<dd>Inserts the substring preceding the match.</dd> 
<dt>&quot;$'&quot;</dt> 
<dd>Inserts the substring following the match.</dd> 
<dt>$N (where <i>N</i> is a digit)</dt> 
<dd>Inserts the substring matched by the <i>N</i>th capturing group.</dd> 
<dt>&quot;${N}&quot; (where <i>N</i> is one or more digits)</dt> 
<dd>Inserts the substring matched by the <i>N</i>th capturing group.</dd>
</dl> <p>Note that these aren't variables; they're character sequences interpreted by &quot;replace&quot;.</p>
<p>If REPLACEMENT is a subroutine reference, it's called with the following arguments: First the matched substring (like $&amp; above), then the contents of the capture buffers (as returned by &quot;submatches&quot;), then the offset where the pattern matched (like &quot;$-[0]&quot;, see &quot;@-&quot; in perlvar), then the STRING. The return value will be inserted in place of the matched substring.</p>
<p>Normally only the first occurrence of REGEX is replaced. If FLAG is present, it must be 'g' and causes all occurrences to be replaced.</p> <dl> 
<dt>trim STRING</dt> 
<dd>Returns <i>STRING</i> with all leading and trailing whitespace removed. Like &quot;length&quot; it returns &quot;undef&quot; if the input is &quot;undef&quot;.</dd> 
<dt>elem SCALAR, ARRAYREF</dt> 
<dd>Returns a boolean value telling you whether <i>SCALAR</i> is an element of <i>ARRAYREF</i> or not. Two scalars are considered equal if they're both &quot;undef&quot;, if they're both references to the same thing, or if they're both not references and &quot;eq&quot; to each other. <p>This is implemented as a linear search through <i>ARRAYREF</i> that terminates early if a match is found (i.e. &quot;elem 'A', ['A', 1 .. 9999]&quot; won't even look at elements &quot;1 .. 9999&quot;).</p> </dd> 
<dt>is_callable SCALAR</dt> 
<dd>Returns a boolean value telling you whether <i>SCALAR</i> can be called as a function. This is the case if <i>SCALAR</i> is either a reference to a subroutine (such as &quot;\&amp;foo&quot; or &quot;sub { ... }&quot;) or an object with an overloaded '&amp;{}' operator (see &quot;* <i>Dereferencing</i>&quot; in overload).</dd> 
<dt>eval_string STRING</dt> 
<dd>Evals <i>STRING</i> just like &quot;eval&quot; but doesn't catch exceptions. Caveat: Unlike with &quot;eval&quot; the code runs in an empty lexical scope:  <pre>    my $foo = &quot;Hello, world!\n&quot;;
    eval_string 'print $foo';
    # Dies: Global symbol &quot;$foo&quot; requires explicit package name
    </pre> <p>That is, the eval'd code can't see variables from the scope of the &quot;eval_string&quot; call.</p> </dd> 
<dt>slurp FILEHANDLE</dt> 
<dd>Reads and returns all remaining data from <i>FILEHANDLE</i> as a string, or &quot;undef&quot; if it hits end-of-file. (Interaction with non-blocking filehandles is currently not well defined.) <p>&quot;slurp $handle&quot; is equivalent to &quot;do { local $/; scalar readline $handle }&quot;.</p> </dd> 
<dt>rec BLOCK</dt> 
<dd>Creates an anonymous sub as &quot;sub BLOCK&quot; would, but supplies the called sub with an extra argument that can be used to recurse:  <pre>    my $code = rec {
      my ($rec, $n) = @_;
      $rec-&gt;($n - 1) if $n &gt; 0;
      print $n, &quot;\n&quot;;
    };
    $code-&gt;(4);
    </pre> <p>That is, when the sub is called, an implicit first argument is passed in $_[0] (all normal arguments are moved one up). This first argument is a reference to the sub itself. This reference could be used to recurse directly or to register the sub as a handler in an event system, for example.</p> <p>A note on defining recursive anonymous functions: Doing this right is more complicated than it may at first appear. The most straightforward solution using a lexical variable and a closure leaks memory because it creates a reference cycle. Starting with perl 5.16 there is a &quot;__SUB__&quot; constant that is equivalent to $rec above, and this is indeed what this module uses (if available).</p> <p>However, this module works even on older perls by falling back to either weak references (if available) or a &quot;fake recursion&quot; scheme that dynamically instantiates a new sub for each call instead of creating a cycle. This last resort is slower than weak references but works everywhere.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Lukas Mai, &quot;&lt;l.mai at web.de&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009-2011, 2013-2015, 2023-2024 Lukas Mai.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See &lt;https://dev.perl.org/licenses/&gt; for more information.</p>
