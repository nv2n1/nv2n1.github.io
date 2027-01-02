---
title: "Badger::Class::Vars(3)"
name: "badger-class-vars"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-class-vars/"
description: "Badger::Class::Vars – class module for defining package variables"
---

<p>Badger::Class::Vars – class module for defining package variables</p> <h2>SYNOPSIS</h2>
<pre><code>    package My::Module;
    
    # simple pre-declaration of variables
    use Badger::Class::Vars '$FOO @BAR %BAZ';
    
    # pre-declaration with values
    use Badger::Class::Vars 
        '$FOO' =&gt; 10,
        '@BAR' =&gt; [20, 30, 40],
        '%BAZ' =&gt; { x =&gt; 100, y =&gt; 200 };
    
    # via Badger::Class
    use Badger::Class
        vars =&gt; '$FOO @BAR %BAZ';
    
    # via Badger::Class with values
    use Badger::Class
        vars =&gt; { 
            '$FOO' =&gt; 10,
            '@BAR' =&gt; [20, 30, 40],
            '%BAZ' =&gt; { x =&gt; 100, y =&gt; 200 },
        };</code></pre><h2>DESCRIPTION</h2>
<p>This module allows you to pre-declare and optionally, define values for package variables. It can be used directly, or via the vars export hook in Badger::Class.</p>

<pre>    # using the module directly
    use Badger::Class::Vars 
        '$FOO @BAR %BAZ';
    # using it via Badger::Class
    use Badger::Class
        vars =&gt; '$FOO @BAR %BAZ';
</pre>
<p>In the simple case, it works just like the &quot;vars.pm&quot; module in pre-declaring the variables named.</p>
<p>Unlike &quot;vars.pm&quot;, this method will <i>only</i> define scalar, list and hash package variables (e.g. $SOMETHING, @SOMETHING or %SOMETHING).</p>
<p>If you want to define subroutines/methods then you can use the Badger::Class::Methods module, or the methods import hook or <b>methods()</b> method in Badger::Class. If you want to define a glob reference then you're already operating in <i>Wizard Mode</i> and you don't need our help.</p>
<p>If you don't specify a leading sigil (i.e. &quot;$&quot;, &quot;@&quot; or &quot;%&quot;) then it will default to &quot;$&quot; and create a scalar variable.</p>

<pre>    use Badger::Class
        vars =&gt; 'FOO BAR BAZ';      # declares $FOO, $BAR and $BAZ
</pre>
<p>You can also use a reference to a hash array to define values for variables.</p>

<pre>    use Badger::Class
        vars =&gt; {                           # Equivalent code:
            '$FOO' =&gt; 42,                   #   our $FOO = 25
            '@WIZ' =&gt; [100, 200, 300],      #   our @WIZ = (100, 200, 300)
            '%WOZ' =&gt; {ping =&gt; 'pong'},     #   our %QOZ = (ping =&gt; 'pong')
        };
</pre>
<p>Scalar package variables can be assigned any scalar value or a reference to some other data type. Again, the leading &quot;$&quot; is optional on the variable names. Note the difference in the equivalent code - this time we end up with scalar variables and references exclusively.</p>

<pre>    use Badger::Class
        vars =&gt; {                           # Equivalent code:
            FOO =&gt; 42,                      #   our $FOO = 42
            BAR =&gt; [100, 200, 300],         #   our $BAR = [100, 200, 300]
            BAZ =&gt; {ping =&gt; 'pong'},        #   our $BAZ = {ping =&gt; 'pong'}
            HAI =&gt; sub {                    #   our $HAI = sub { ... }
                'Hello ' . (shift || 'World') 
            },
        };
</pre>
<p>You can also assign any kind of data to a package list variable. If it's not already a list reference then the value will be treated as a single item list.</p>

<pre>    use Badger::Class
        vars =&gt; {                           # Equivalent code:
            '@FOO' =&gt; 42,                   #   our @FOO = (42)
        };
</pre> <h2>METHODS</h2> <h3>vars($target,$vars)</h3>
<p>This method defines variable in the $target package. It is usually called automatically when the module is loaded via &quot;use&quot;.</p>
<p>The $vars can be specified as a single text string of whitespace delimited symbols or by reference to a list of individual symbols. The variables will be declared but undefined.</p>

<pre>    # single string
    Badger::Class::Vars-&gt;vars(
        'My::Package',
        '$FOO, @BAR, %BAZ'
    );
    # list reference
    Badger::Class::Vars-&gt;vars(
        'My::Package',
        ['$FOO', '@BAR', '%BAZ']
    );
</pre>
<p>Use a reference to a hash array if you want to provide values for the variables.</p>

<pre>    # hash reference
    Badger::Class::Vars-&gt;vars(
        'My::Package',
        {
            '$FOO'  =&gt; 10,
            '@BAR' =&gt; [20, 30, 40],
            '%BAZ' =&gt; { x =&gt; 100, y =&gt; 200 },
        }
    );
</pre> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2008-2009 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
