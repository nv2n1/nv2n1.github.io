---
title: "Method::Signatures::Simple(3)"
name: "method-signatures-simple"
section: "3"
letter: "m"
url: "/docs/linux/man/3-method-signatures-simple/"
description: "Method::Signatures::Simple – Basic method declarations with signatures, without source filters"
---

<p>Method::Signatures::Simple – Basic method declarations with signatures, without source filters</p> <h2>VERSION</h2>
<p>version 1.07</p> <h2>SYNOPSIS</h2>
<pre><code>    # -- a basic class -- #
    package User;
    use Method::Signatures::Simple;
    method new ($class: $name, $email) {
        my $user = {
            id    =&gt; new_id(42),
            name  =&gt; $name,
            email =&gt; $email,
        };
        bless $user, $class;
    }
    func new_id ($seed) {
        state $id = $seed;
        $id++;
    }
    method name  { $self-&gt;{name};  }
    method email { $self-&gt;{email}; }
    1;
    # -- other features -- #
    # attributes
    method foo : lvalue { $self-&gt;{foo} }
    # change invocant name
    use Method::Signatures::Simple invocant =&gt; '$this';
    method foo ($bar) { $this-&gt;bar($bar) }
    method bar ($class: $bar) { $class-&gt;baz($bar) }
    # use a different function keyword
    use Method::Signatures::Simple function_keyword =&gt; 'fun';
    fun triple ($num) { 3 * $num }
    # use a different method keyword
    use Method::Signatures::Simple method_keyword =&gt; 'action';
    action foo { $self-&gt;bar }</code></pre><h2>RATIONALE</h2>
<p>This module provides basic &quot;method&quot; and &quot;func&quot; keywords with simple signatures. It's intentionally simple, and is supposed to be a stepping stone for its bigger brothers MooseX::Method::Signatures and Method::Signatures. It only has a small benefit over regular subs, so if you want more features, look at those modules. But if you're looking for a small amount of syntactic sugar, this might just be enough.</p> <h2>FEATURES</h2>
<ul> <li>invocant <p>The &quot;method&quot; keyword automatically injects the annoying &quot;my $self = shift;&quot; for you. You can rename the invocant with the first argument, followed by a colon:</p>  <pre>    method ($this:) {}
    method ($this: $that) {}
    </pre> <p>The &quot;func&quot; keyword doesn't inject an invocant, but does do the signature processing below:</p>  <pre>    func ($that) {}
    </pre> </li> <li>signature <p>The signature &quot;($sig)&quot; is transformed into &quot;my ($sig) = \@_;&quot;. That way, we mimic perl's usual argument handling.</p>  <pre>    method foo ($bar, $baz, %opts) {
    func xyzzy ($plugh, @zorkmid) {
    # becomes
    sub foo {
        my $self = shift;
        my ($bar, $baz, %opts) = @_;
    sub xyzzy {
        my ($plugh, @zorkmid) = @_;
    </pre> </li>
</ul> <h2>ADVANCED CONFIGURATION</h2>
<p>Since this module subclasses Devel::Declare::MethodInstaller::Simple, you can change the keywords and the default invocant with import arguments. These changes affect the current scope.</p>
<ul> <li>change the invocant name  <pre>    use Method::Signatures::Simple invocant =&gt; '$this';
    method x { $this-&gt;{x} }
    method y { $this-&gt;{y} }
    # and this of course still works:
    method z ($self:) { $self-&gt;{z} }
    </pre> </li> <li>change the keywords <p>You can install a different keyword (instead of the default 'method' and 'func'), by passing names to the &quot;use&quot; line:</p>  <pre>    use Method::Signatures::Simple method_keyword   =&gt; 'action',
                                   function_keyword =&gt; 'thing';
    action foo ($some, $args) { ... }
    thing bar ($whatever) { ... }
    </pre> <p>One benefit of this is that you can use this module together with e.g. MooseX::Declare:</p>  <pre>    # untested
    use MooseX::Declare;
    class Foo {
        use Method::Signatures::Simple method_keyword =&gt; 'routine';
        method x (Int $x) { ... }    # from MooseX::Method::Signatures
        routine y ($y) { ... }       # from this module
    }
    </pre> <p>If you specify neither &quot;method_keyword&quot; nor &quot;function_keyword&quot;, then we default to injecting &quot;method&quot; and &quot;func&quot;. If you only specify one of these options, then we only inject that one keyword into your scope.</p> <p>Examples:</p>  <pre>    # injects 'method' and 'func'
    use Method::Signatures::Simple;
    # only injects 'action'
    use Method::Signatures::Simple method_keyword =&gt; 'action';
    # only injects 'procedure'
    use Method::Signatures::Simple function_keyword =&gt; 'procedure';
    # injects 'action' and 'function'
    use Method::Signatures::Simple method_keyword   =&gt; 'action',
                                   function_keyword =&gt; 'function';
    </pre> </li> <li>install several keywords <p>You're not limited to a single &quot;use&quot; line, so you can install several keywords with the same semantics as 'method' into the current scope:</p>  <pre>    use Method::Signatures::Simple; # provides 'method' and 'func'
    use Method::Signatures::Simple method_keyword =&gt; 'action';
    method x { ... }
    func y { ... }
    action z { ... }
    </pre> </li>
</ul> <h2>AUTHOR</h2>
<p>Rhesa Rozendaal, &quot;&lt;rhesa at cpan.org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-method-signatures-simple at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Method-Signatures-Simple&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Method::Signatures::Simple
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Method-Signatures-Simple&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/Method-Signatures-Simple&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/Method-Signatures-Simple&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/Method-Signatures-Simple&gt;</p> </li>
</ul> <h2>ACKNOWLEDGEMENTS</h2>
<ul> <li>MSTROUT <p>For writing Devel::Declare and providing the core concepts.</p> </li> <li>MSCHWERN <p>For writing Method::Signatures and publishing about it. This is what got my attention.</p> </li> <li>FLORA <p>For helping me abstracting the Devel::Declare bits and suggesting improvements.</p> </li> <li>CHIPS <p>For suggesting we add a 'func' keyword.</p> </li>
</ul> <h2>SEE ALSO</h2>
<p>Devel::Declare, Method::Signatures, MooseX::Method::Signatures.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2011 Rhesa Rozendaal, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
