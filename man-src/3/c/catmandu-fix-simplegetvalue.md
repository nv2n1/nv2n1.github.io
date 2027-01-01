---
title: "Catmandu::Fix::SimpleGetValue(3)"
name: "catmandu-fix-simplegetvalue"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-simplegetvalue/"
description: "Catmandu::Fix::SimpleGetValue – helper class for creating emit Fix-es"
---

<p>Catmandu::Fix::SimpleGetValue – helper class for creating emit Fix-es</p> <h2>SYNOPSIS</h2>
<pre><code>    # Create a Rot13 encrypter
    package Catmandu::Fix::rot13;
    use Catmandu::Sane;
    use Moo;
    use Catmandu::Fix::Has;
    has path =&gt; (fix_arg =&gt; 1);
    with 'Catmandu::Fix::SimpleGetValue';
    sub emit_value {
        my ($self, $var, $fixer) = @_;
        "${var} =~ y/A-Za-z/N-ZA-Mn-za-m/ if is_string(${var});";
    }
    # Now you can use this Fix in your scripts
    rot13(my.deep.nested.path)
    rot13(authors.*)</code></pre><h2>DESCRIPTION</h2>
<p>Catmandu::Fix::SimpleGetValue eases the creation of emit Fixes that transform values on a JSON path. A Fix package implementing Catmandu::Fix::SimpleGetValue needs to implement a method &quot;emit_value&quot; which accepts the variable name on which the Fix operates and an instance of Catmandu::Fix. The method should return a string containing the Perl code to transform values on a JSON path.</p>
<p>It is not possible to inspect in an emit Fix the actual value on which this Fix runs: $var contains a variable name not the actual value. The real values are only available at run time. Emit Fixes are used to compile Perl code into Fix modules which do the actual transformation.</p>
<p>For more examples look at the source code of:</p>
<dl> 
<dt>Catmandu::Fix::append;</dt> 
 
<dt>Catmandu::Fix::replace_all</dt> 
 
<dt>Catmandu::Fix::upcase</dt> 

</dl> <h2>SEE ALSO</h2>
<p>Catmandu::Fix</p>
