---
title: "MooseX::Method::Signatures(3)"
name: "moosex-method-signatures"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-method-signatures/"
description: "MooseX::Method::Signatures – (DEPRECATED) Method declarations with type constraints and no source filter"
---

<p>MooseX::Method::Signatures – (DEPRECATED) Method declarations with type constraints and no source filter</p> <h2>VERSION</h2>
<p>version 0.49</p> <h2>SYNOPSIS</h2>
<pre><code>    package Foo;
    use Moose;
    use MooseX::Method::Signatures;
    method morning (Str $name) {
        $self-&gt;say("Good morning ${name}!");
    }
    method hello (Str :$who, Int :$age where { $_ &gt; 0 }) {
        $self-&gt;say("Hello ${who}, I am ${age} years old!");
    }
    method greet (Str $name, Bool :$excited = 0) {
        if ($excited) {
            $self-&gt;say("GREETINGS ${name}!");
        }
        else {
            $self-&gt;say("Hi ${name}!");
        }
    }
    $foo-&gt;morning('Resi');                          # This works.
    $foo-&gt;hello(who =&gt; 'world', age =&gt; 42);         # This too.
    $foo-&gt;greet('Resi', excited =&gt; 1);              # And this as well.
    $foo-&gt;hello(who =&gt; 'world', age =&gt; 'fortytwo'); # This doesn't.
    $foo-&gt;hello(who =&gt; 'world', age =&gt; -23);        # This neither.
    $foo-&gt;morning;                                  # Won't work.
    $foo-&gt;greet;                                    # Will fail.</code></pre><h2>DESCRIPTION</h2>
<p>Provides a proper method keyword, like &quot;sub&quot; but specifically for making methods and validating their arguments against Moose type constraints.</p> <h2>DEPRECATION NOTICE</h2>
<p><b>Warning:</b> MooseX::Method::Signatures and MooseX::Declare are based on Devel::Declare, a giant bag of crack originally implemented by mst with the goal of upsetting the perl core developers so much by its very existence that they implemented proper keyword handling in the core.</p>
<p>As of perl5 version 14, this goal has been achieved, and modules such as Devel::CallParser, Function::Parameters, and Keyword::Simple provide mechanisms to mangle perl syntax that don't require hallucinogenic drugs to interpret the error messages they produce.</p>
<p>If you want to use declarative syntax in new code, please for the love of kittens get yourself a recent perl and look at Moops and core signatures instead.</p> <h2>SIGNATURE SYNTAX</h2>
<p>The signature syntax is heavily based on Perl 6. However not the full Perl 6 signature syntax is supported yet and some of it never will be.</p> <h3>Type Constraints</h3>
<pre>    method foo (             $affe) # no type checking
    method bar (Animal       $affe) # $affe-&gt;isa('Animal')
    method baz (Animal|Human $affe) # $affe-&gt;isa('Animal') || $affe-&gt;isa('Human')
</pre> <h3>Positional vs. Named</h3>
<pre>    method foo ( $a,  $b,  $c) # positional
    method bar (:$a, :$b, :$c) # named
    method baz ( $a,  $b, :$c) # combined
</pre> <h3>Required vs. Optional</h3>
<pre>    method foo ($a , $b!, :$c!, :$d!) # required
    method bar ($a?, $b?, :$c , :$d?) # optional
</pre> <h3>Defaults</h3>
<pre>    method foo ($a = 42) # defaults to 42
</pre> <h3>Constraints</h3>
<pre>    method foo ($foo where { $_ % 2 == 0 }) # only even
</pre> <h3>Invocant</h3>
<pre>    method foo (        $moo) # invocant is called $self and is required
    method bar ($self:  $moo) # same, but explicit
    method baz ($class: $moo) # invocant is called $class
</pre> <h3>Labels</h3>
<pre>    method foo (:     $affe ) # called as $obj-&gt;foo(affe =&gt; $value)
    method bar (:apan($affe)) # called as $obj-&gt;foo(apan =&gt; $value)
</pre> <h3>Traits</h3>
<pre>    method foo (Affe $bar does trait)
    method foo (Affe $bar is trait)
</pre>
<p>The only currently supported trait is &quot;coerce&quot;, which will attempt to coerce the value provided if it doesn't satisfy the requirements of the type constraint.</p> <h3>Placeholders</h3>
<pre>    method foo ($bar, $, $baz)
</pre>
<p>Sometimes you don't care about some parameters you're being called with. Just put the bare sigil instead of a full variable name into the signature to avoid an extra lexical variable to be created.</p> <h3>Complex Example</h3>
<pre>    method foo ( SomeClass $thing where { $_-&gt;can('stuff') }:
                 Str  $bar  = &quot;apan&quot;,
                 Int :$baz! = 42 where { $_ % 2 == 0 } where { $_ &gt; 10 } )
    # the invocant is called $thing, must be an instance of SomeClass and
           has to implement a 'stuff' method
    # $bar is positional, required, must be a string and defaults to &quot;apan&quot;
    # $baz is named, required, must be an integer, defaults to 42 and needs
    #      to be even and greater than 10
</pre> <h2>CAVEATS AND NOTES</h2>
<p>This module is as stable now, but this is not to say that it is entirely bug free. If you notice any odd behaviour (messages not being as good as they could for example) then please raise a bug.</p> <h3>Fancy signatures</h3>
<p>Parse::Method::Signatures is used to parse the signatures. However, some signatures that can be parsed by it aren't supported by this module (yet).</p> <h3>No source filter</h3>
<p>While this module does rely on the hairy black magic of Devel::Declare it does not depend on a source filter. As such, it doesn't try to parse and rewrite your source code and there should be no weird side effects.</p>
<p>Devel::Declare only effects compilation. After that, it's a normal subroutine. As such, for all that hairy magic, this module is surprisingly stable.</p> <h3>What about regular subroutines?</h3>
<p>Devel::Declare cannot yet change the way &quot;sub&quot; behaves. However, the signatures module can. Right now it only provides very basic signatures, but it's extendable enough that plugging MooseX::Method::Signatures signatures into that should be quite possible.</p> <h3>What about the return value?</h3>
<p>Type constraints for return values can be declared using</p>

<pre>  method foo (Int $x, Str $y) returns (Bool) { ... }
</pre>
<p>however, this feature only works with scalar return values and is still considered to be experimental.</p> <h3>Interaction with Moose::Role</h3>
<p><i>Methods not seen by a role's </i><i>&quot;requires&quot;</i><i></i></p>
<p>Because the processing of the MooseX::Method::Signatures &quot;method&quot; and the Moose &quot;with&quot; keywords are both done at runtime, it can happen that a role will require a method before it is declared (which will cause Moose to complain very loudly and abort the program).</p>
<p>For example, the following will not work:</p>

<pre>    # in file Canine.pm
    package Canine;
    use Moose;
    use MooseX::Method::Signatures;
    with 'Watchdog';
    method bark { print &quot;Woof!\n&quot;; }
    1;
    # in file Watchdog.pm
    package Watchdog;
    use Moose::Role;
    requires 'bark';  # will assert! evaluated before 'method' is processed
    sub warn_intruder {
        my $self = shift;
        my $intruder = shift;
        $self-&gt;bark until $intruder-&gt;gone;
    }
    1;
</pre>
<p>A workaround for this problem is to use &quot;with&quot; only after the methods have been defined. To take our previous example, <b>Canine</b> could be reworked thus:</p>

<pre>    package Canine;
    use Moose;
    use MooseX::Method::Signatures;
    method bark { print &quot;Woof!\n&quot;; }
    with 'Watchdog';
    1;
</pre>
<p>A better solution is to use MooseX::Declare instead of plain MooseX::Method::Signatures. It defers application of roles until the end of the class definition. With it, our example would becomes:</p>

<pre>    # in file Canine.pm
    use MooseX::Declare;
    class Canine with Watchdog {
        method bark { print &quot;Woof!\n&quot;; }
    }
    1;
    # in file Watchdog.pm
    use MooseX::Declare;
    role Watchdog {
        requires 'bark';
        method warn_intruder ( $intruder ) {
            $self-&gt;bark until $intruder-&gt;gone;
        }
    }
    1;
</pre>
<p><i></i><i>Subroutine redefined</i><i> warnings</i></p>
<p>When composing a Moose::Role into a class that uses MooseX::Method::Signatures, you may get a &quot;Subroutine redefined&quot; warning. This happens when both the role and the class define a method/subroutine of the same name. (The way roles work, the one defined in the class takes precedence.) To eliminate this warning, make sure that your &quot;with&quot; declaration happens after any method/subroutine declarations that may have the same name as a method/subroutine within a role.</p> <h2>SEE ALSO</h2>
<ul> <li>MooseX::Declare</li> <li>Method::Signatures::Simple</li> <li>Method::Signatures</li> <li>Devel::Declare</li> <li>Parse::Method::Signatures</li> <li>Moose</li> <li>signatures</li>
</ul> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Method-Signatures&gt; (or bug-MooseX-Method-Signatures@rt.cpan.org &lt;mailto:bug-MooseX-Method-Signatures@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at irc://irc.perl.org/#moose.</p>
<p>I am also usually active on irc, as 'ether' at &quot;irc.perl.org&quot;.</p> <h2>AUTHOR</h2>
<p>Florian Ragwitz &lt;rafl@debian.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Ash Berlin &lt;ash@cpan.org&gt;</li> <li>Daniel Ruoso &lt;daniel@ruoso.com&gt;</li> <li>Justin Hunter &lt;justin.d.hunter@gmail.com&gt;</li> <li>Nicholas Perez &lt;nperez@cpan.org&gt;</li> <li>Dagfinn Ilmari Mannsaaker &lt;ilmari@ilmari.org&gt;</li> <li>Rhesa Rozendaal &lt;rhesa@cpan.org&gt;</li> <li>Yanick Champoux &lt;yanick@babyl.dyndns.org&gt;</li> <li>Cory Watson &lt;gphat@cpan.org&gt;</li> <li>Kent Fredric &lt;kentfredric@gmail.com&gt;</li> <li>Lukas Mai &lt;l.mai@web.de&gt;</li> <li>Matt Kraai &lt;kraai@ftbfs.org&gt;</li> <li>Jonathan Scott Duff &lt;duff@pobox.com&gt;</li> <li>Jesse Luehrs &lt;doy@tozt.net&gt;</li> <li>Hakim Cassimally &lt;osfameron@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Ricardo SIGNES &lt;rjbs@cpan.org&gt;</li> <li>Sebastian Willert &lt;willert@cpan.org&gt;</li> <li>Steffen Schwigon &lt;ss5@renormalist.net&gt;</li>
</ul> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2008 by Florian Ragwitz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
