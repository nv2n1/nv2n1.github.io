---
title: "aliased(3)"
name: "aliased"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aliased/"
description: "aliased – Use shorter versions of class names."
---

<p>aliased – Use shorter versions of class names.</p> <h2>VERSION</h2>
<p>version 0.34</p> <h2>SYNOPSIS</h2>
<pre><code>  # Class name interface
  use aliased 'My::Company::Namespace::Customer';
  my $cust = Customer-&gt;new;
  use aliased 'My::Company::Namespace::Preferred::Customer' =&gt; 'Preferred';
  my $pref = Preferred-&gt;new;
  # Variable interface
  use aliased;
  my $Customer  = alias "My::Other::Namespace::Customer";
  my $cust      = $Customer-&gt;new;
  my $Preferred = alias "My::Other::Namespace::Preferred::Customer";
  my $pref      = $Preferred-&gt;new;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;aliased&quot; is simple in concept but is a rather handy module. It loads the class you specify and exports into your namespace a subroutine that returns the class name. You can explicitly alias the class to another name or, if you prefer, you can do so implicitly. In the latter case, the name of the subroutine is the last part of the class name. Thus, it does something similar to the following:</p>

<pre>  #use aliased 'Some::Annoyingly::Long::Module::Name::Customer';
  use Some::Annoyingly::Long::Module::Name::Customer;
  sub Customer {
    return 'Some::Annoyingly::Long::Module::Name::Customer';
  }
  my $cust = Customer-&gt;new;
</pre>
<p>This module is useful if you prefer a shorter name for a class. It's also handy if a class has been renamed.</p>
<p>(Some may object to the term &quot;aliasing&quot; because we're not aliasing one namespace to another, but it's a handy term. Just keep in mind that this is done with a subroutine and not with typeglobs and weird namespace munging.)</p>
<p>Note that this is <b>only</b> for &quot;use&quot;ing OO modules. You cannot use this to load procedural modules. See the &quot;Why OO Only?&quot; section. Also, don't let the version number fool you. This code is ridiculously simple and is just fine for most use.</p> <h3>Implicit Aliasing</h3>
<p>The most common use of this module is:</p>

<pre>  use aliased 'Some::Module::name';
</pre>
<p>&quot;aliased&quot; will allow you to reference the class by the last part of the class name. Thus, &quot;Really::Long::Name&quot; becomes &quot;Name&quot;. It does this by exporting a subroutine into your namespace with the same name as the aliased name. This subroutine returns the original class name.</p>
<p>For example:</p>

<pre>  use aliased &quot;Acme::Company::Customer&quot;;
  my $cust = Customer-&gt;find($id);
</pre>
<p>Note that any class method can be called on the shorter version of the class name, not just the constructor.</p> <h3>Explicit Aliasing</h3>
<p>Sometimes two class names can cause a conflict (they both end with &quot;Customer&quot; for example), or you already have a subroutine with the same name as the aliased name. In that case, you can make an explicit alias by stating the name you wish to alias to:</p>

<pre>  use aliased 'Original::Module::Name' =&gt; 'NewName';
</pre>
<p>Here's how we use &quot;aliased&quot; to avoid conflicts:</p>

<pre>  use aliased &quot;Really::Long::Name&quot;;
  use aliased &quot;Another::Really::Long::Name&quot; =&gt; &quot;Aname&quot;;
  my $name  = Name-&gt;new;
  my $aname = Aname-&gt;new;
</pre>
<p>You can even alias to a different package:</p>

<pre>  use aliased &quot;Another::Really::Long::Name&quot; =&gt; &quot;Another::Name&quot;;
  my $aname = Another::Name-&gt;new;
</pre>
<p>Messing around with different namespaces is a really bad idea and you probably don't want to do this. However, it might prove handy if the module you are using has been renamed. If the interface has not changed, this allows you to use the new module by only changing one line of code.</p>

<pre>  use aliased &quot;New::Module::Name&quot; =&gt; &quot;Old::Module::Name&quot;;
  my $thing = Old::Module::Name-&gt;new;
</pre> <h3>Import Lists</h3>
<p>Sometimes, even with an OO module, you need to specify extra arguments when using the module. When this happens, simply use &quot;Explicit Aliasing&quot; followed by the import list:</p>
<p>Snippet 1:</p>

<pre>  use Some::Module::Name qw/foo bar/;
  my $o = Some::Module::Name-&gt;some_class_method;
</pre>
<p>Snippet 2 (equivalent to snippet 1):</p>

<pre>  use aliased 'Some::Module::Name' =&gt; 'Name', qw/foo bar/;
  my $o = Name-&gt;some_class_method;
</pre>
<p><b>Note</b>: remember, you cannot use import lists with &quot;Implicit Aliasing&quot;. As a result, you may simply prefer to only use &quot;Explicit Aliasing&quot; as a matter of style.</p> <h3><b>alias()</b></h3>
<p>This function is only exported if you specify &quot;use aliased&quot; with no import list.</p>

<pre>    use aliased;
    my $alias = alias($class);
    my $alias = alias($class, @imports);
</pre>
<p>&quot;alias()&quot; is an alternative to &quot;use aliased ...&quot; which uses less magic and avoids some of the ambiguities.</p>
<p>Like &quot;use aliased&quot; it &quot;use&quot;s the $class (pass in @imports, if given) but instead of providing an &quot;Alias&quot; constant it simply returns a scalar set to the $class name.</p>

<pre>    my $thing = alias(&quot;Some::Thing::With::A::Long::Name&quot;);
    # Just like Some::Thing::With::A::Long::Name-&gt;method
    $thing-&gt;method;
</pre>
<p>The use of a scalar instead of a constant avoids any possible ambiguity when aliasing two similar names:</p>

<pre>    # No ambiguity despite the fact that they both end with &quot;Name&quot;
    my $thing = alias(&quot;Some::Thing::With::A::Long::Name&quot;);
    my $other = alias(&quot;Some::Other::Thing::With::A::Long::Name&quot;);
</pre>
<p>and there is no magic constant exported into your namespace.</p>
<p>The only caveat is loading of the $class happens at run time. If $class exports anything you might want to ensure it is loaded at compile time with:</p>

<pre>    my $thing;
    BEGIN { $thing = alias(&quot;Some::Thing&quot;); }
</pre>
<p>However, since OO classes rarely export this should not be necessary.</p> <h3><b>prefix()</b> (experimental)</h3>
<p>This function is only exported if you specify &quot;use aliased&quot; with no import list.</p>

<pre>    use aliased;
</pre>
<p>Sometimes you find you have a ton of packages in the same top-level namespace and you want to alias them, but only use them on demand. For example:</p>

<pre>    # instead of:
    MailVerwaltung::Client::Exception::REST::Response-&gt;throw()
    my $error = prefix('MailVerwaltung::Client::Exception');
    $error-&gt;('REST::Response')-&gt;throw();   # same as above
    $error-&gt;()-&gt;throw; # same as MailVerwaltung::Client::Exception-&gt;throw
</pre> <h3>Why OO Only?</h3>
<p>Some people have asked why this code only support object-oriented modules (OO). If I were to support normal subroutines, I would have to allow the following syntax:</p>

<pre>  use aliased 'Some::Really::Long::Module::Name';
  my $data = Name::data();
</pre>
<p>That causes a serious problem. The only (reasonable) way it can be done is to handle the aliasing via typeglobs. Thus, instead of a subroutine that provides the class name, we alias one package to another (as the namespace module does.) However, we really don't want to simply alias one package to another and wipe out namespaces willy-nilly. By merely exporting a single subroutine to a namespace, we minimize the issue.</p>
<p>Fortunately, this doesn't seem to be that much of a problem. Non-OO modules generally support exporting of the functions you need and this eliminates the need for a module such as this.</p> <h2>EXPORT</h2>
<p>This modules exports a subroutine with the same name as the &quot;aliased&quot; name.</p> <h2>SEE ALSO</h2>
<p>The namespace module.</p> <h2>THANKS</h2>
<p>Many thanks to Rentrak, Inc. (http://www.rentrak.com/) for graciously allowing me to replicate the functionality of some of their internal code.</p> <h2>AUTHOR</h2>
<p>Curtis &quot;Ovid&quot; Poe &lt;ovid@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2005 by Curtis &quot;Ovid&quot; Poe.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Curtis Poe &lt;ovid@cpan.org&gt;</li> <li>Ovid &lt;curtis_ovid_poe@yahoo.com&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Grzegorz RoXniecki &lt;xaerxess@gmail.com&gt;</li> <li>Father Chrysostomos &lt;sprout@cpan.org&gt;</li> <li>Belden Lyman &lt;belden@shutterstock.com&gt;</li> <li>Olivier Mengue &lt;dolmen@cpan.org&gt;</li>
</ul>
