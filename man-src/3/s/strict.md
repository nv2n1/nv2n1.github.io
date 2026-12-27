---
title: "strict(3)"
name: "strict"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strict/"
description: "strict – Perl pragma to restrict unsafe constructs"
---

<p>strict – Perl pragma to restrict unsafe constructs</p> <h2>SYNOPSIS</h2>
<pre><code>    use strict;
    use strict "vars";
    use strict "refs";
    use strict "subs";
    use strict;
    no strict "vars";</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;strict&quot; pragma disables certain Perl expressions that could behave unexpectedly or are difficult to debug, turning them into errors. The effect of this pragma is limited to the current file or scope block.</p>
<p>If no import list is supplied, all possible restrictions are assumed. (This is the safest mode to operate in, but is sometimes too strict for casual programming.) Currently, there are three possible things to be strict about: &quot;subs&quot;, &quot;vars&quot;, and &quot;refs&quot;.</p>
<dl> 
<dt>&quot;strict refs&quot;</dt> 
<dd>This generates a runtime error if you use symbolic references (see perlref).  <pre>    use strict 'refs';
    $ref = \$foo;
    print $$ref;        # ok
    $ref = &quot;foo&quot;;
    print $$ref;        # runtime error; normally ok
    $file = &quot;STDOUT&quot;;
    print $file &quot;Hi!&quot;;  # error; note: no comma after $file
    </pre> <p>There is one exception to this rule:</p>  <pre>    $bar = \&amp;{'foo'};
    &amp;$bar;
    </pre> <p>is allowed so that &quot;goto &amp;$AUTOLOAD&quot; would not break under stricture.</p> </dd> 
<dt>&quot;strict vars&quot;</dt> 
<dd>This generates a compile-time error if you access a variable that was neither explicitly declared (using any of &quot;my&quot;, &quot;our&quot;, &quot;state&quot;, or &quot;use vars&quot;) nor fully qualified. (Because this is to avoid variable suicide problems and subtle dynamic scoping issues, a merely &quot;local&quot; variable isn't good enough.) See &quot;my&quot; in perlfunc, &quot;our&quot; in perlfunc, &quot;state&quot; in perlfunc, &quot;local&quot; in perlfunc, and vars.  <pre>    use strict 'vars';
    $X::foo = 1;         # ok, fully qualified
    my $foo = 10;        # ok, my() var
    local $baz = 9;      # blows up, $baz not declared before
    package Cinna;
    our $bar;                   # Declares $bar in current package
    $bar = 'HgS';               # ok, global declared via pragma
    </pre> <p>The <b>local()</b> generated a compile-time error because you just touched a global name without fully qualifying it.</p> <p>Because of their special use by <b>sort()</b>, the variables $a and $b are exempted from this check.</p> </dd> 
<dt>&quot;strict subs&quot;</dt> 
<dd>This disables the poetry optimization, generating a compile-time error if you try to use a bareword identifier that's not a subroutine, unless it is a simple identifier (no colons) and that it appears in curly braces, on the left hand side of the &quot;=&gt;&quot; symbol, or has the unary minus operator applied to it.  <pre>    use strict 'subs';
    $SIG{PIPE} = Plumber;   # blows up
    $SIG{PIPE} = &quot;Plumber&quot;; # fine: quoted string is always ok
    $SIG{PIPE} = \&amp;Plumber; # preferred form
    </pre> </dd>
</dl>
<p>See &quot;Pragmatic Modules&quot; in perlmodlib.</p> <h2>HISTORY</h2>
<p>&quot;strict 'subs'&quot;, with Perl 5.6.1, erroneously permitted to use an unquoted compound identifier (e.g. &quot;Foo::Bar&quot;) as a hash key (before &quot;=&gt;&quot; or inside curlies), but without forcing it always to a literal string.</p>
<p>Starting with Perl 5.8.1 strict is strict about its restrictions: if unknown restrictions are used, the strict pragma will abort with</p>

<pre>    Unknown 'strict' tag(s) '...'
</pre>
<p>As of version 1.04 (Perl 5.10), strict verifies that it is used as &quot;strict&quot; to avoid the dreaded Strict trap on case insensitive file systems.</p>
<p>Beginning with Perl 5.12, use of &quot;use VERSION&quot; (where VERSION &gt;= 5.11.0) now lexically enables strictures just like &quot;use strict&quot; (in addition to the normal &quot;use VERSION&quot; effects and features.) In other words, &quot;use v5.011&quot; or higher now implies &quot;use strict&quot; automatically, as noted in &quot;Implicit strictures&quot; in perl5120delta and &quot;use VERSION&quot;.</p>
