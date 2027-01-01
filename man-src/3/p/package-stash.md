---
title: "Package::Stash(3)"
name: "package-stash"
section: "3"
letter: "p"
url: "/docs/linux/man/3-package-stash/"
description: "Package::Stash – Routines for manipulating stashes"
---

<p>Package::Stash – Routines for manipulating stashes</p> <h2>VERSION</h2>
<p>version 0.40</p> <h2>SYNOPSIS</h2>
<pre><code>  my $stash = Package::Stash-&gt;new('Foo');
  $stash-&gt;add_symbol('%foo', {bar =&gt; 1});
  # $Foo::foo{bar} == 1
  $stash-&gt;has_symbol('$foo') # false
  my $namespace = $stash-&gt;namespace;
  *{ $namespace-&gt;{foo} }{HASH} # {bar =&gt; 1}</code></pre><h2>DESCRIPTION</h2>
<p>Manipulating stashes (Perl's symbol tables) is occasionally necessary, but incredibly messy, and easy to get wrong. This module hides all of that behind a simple API.</p>
<p>NOTE: Most methods in this class require a variable specification that includes a sigil. If this sigil is absent, it is assumed to represent the IO slot.</p>
<p>Due to limitations in the typeglob API available to perl code, and to typeglob manipulation in perl being quite slow, this module provides two implementations - one in pure perl, and one using XS. The XS implementation is to be preferred for most usages; the pure perl one is provided for cases where XS modules are not a possibility. The current implementation in use can be set by setting $ENV{PACKAGE_STASH_IMPLEMENTATION} or $Package::Stash::IMPLEMENTATION before loading Package::Stash (with the environment variable taking precedence), otherwise, it will use the XS implementation if possible, falling back to the pure perl one.</p> <h2>METHODS</h2> <h3>new $package_name</h3>
<p>Creates a new &quot;Package::Stash&quot; object, for the package given as the only argument.</p> <h3>name</h3>
<p>Returns the name of the package that this object represents.</p> <h3>namespace</h3>
<p>Returns the raw stash itself.</p> <h3>add_symbol $variable $value %opts</h3>
<p>Adds a new package symbol, for the symbol given as $variable, and optionally gives it an initial value of $value. $variable should be the name of variable including the sigil, so</p>

<pre>  Package::Stash-&gt;new('Foo')-&gt;add_symbol('%foo')
</pre>
<p>will create %Foo::foo.</p>
<p>Valid options (all optional) are &quot;filename&quot;, &quot;first_line_num&quot;, and &quot;last_line_num&quot;.</p>
<p>$opts{filename}, $opts{first_line_num}, and $opts{last_line_num} can be used to indicate where the symbol should be regarded as having been defined. Currently these values are only used if the symbol is a subroutine ('&quot;&amp;&quot;' sigil) and only if &quot;$^P &amp; 0x10&quot; is true, in which case the special %DB::sub hash is updated to record the values of &quot;filename&quot;, &quot;first_line_num&quot;, and &quot;last_line_num&quot; for the subroutine. If these are not passed, their values are inferred (as much as possible) from &quot;caller&quot; information.</p> <h3>remove_glob $name</h3>
<p>Removes all package variables with the given name, regardless of sigil.</p> <h3>has_symbol $variable</h3>
<p>Returns whether or not the given package variable (including sigil) exists.</p> <h3>get_symbol $variable</h3>
<p>Returns the value of the given package variable (including sigil).</p> <h3>get_or_add_symbol $variable</h3>
<p>Like &quot;get_symbol&quot;, except that it will return an empty hashref or arrayref if the variable doesn't exist.</p> <h3>remove_symbol $variable</h3>
<p>Removes the package variable described by $variable (which includes the sigil); other variables with the same name but different sigils will be untouched.</p> <h3>list_all_symbols $type_filter</h3>
<p>Returns a list of package variable names in the package, without sigils. If a &quot;type_filter&quot; is passed, it is used to select package variables of a given type, where valid types are the slots of a typeglob ('SCALAR', 'CODE', 'HASH', etc). Note that if the package contained any &quot;BEGIN&quot; blocks, perl will leave an empty typeglob in the &quot;BEGIN&quot; slot, so this will show up if no filter is used (and similarly for &quot;INIT&quot;, &quot;END&quot;, etc).</p> <h3>get_all_symbols $type_filter</h3>
<p>Returns a hashref, keyed by the variable names in the package. If $type_filter is passed, the hash will contain every variable of that type in the package as values, otherwise, it will contain the typeglobs corresponding to the variable names (basically, a clone of the stash).</p>
<p>This is especially useful for debuggers and profilers, which use %DB::sub to determine where the source code for a subroutine can be found. See &lt;http://perldoc.perl.org/perldebguts.html#Debugger-Internals&gt; for more information about %DB::sub.</p> <h2>WORKING WITH VARIABLES</h2>
<p>It is important to note, that when working with scalar variables, the default behavior is to <b>copy</b> values.</p>

<pre>  my $stash = Package::Stash-&gt;new('Some::Namespace');
  my $variable = 1;
  # $Some::Namespace::name is a copy of $variable
  $stash-&gt;add_symbol('$name', $variable);
  $variable++
  # $Some::Namespace::name == 1 , $variable == 2
</pre>
<p>This will likely confuse people who expect it to work the same as typeglob assignment, which simply creates new references to existing variables.</p>

<pre>  my $variable = 1;
  {
      no strict 'refs';
      # assign $Package::Stash::name = $variable
      *{'Package::Stash::name'} = \$variable;
  }
  $variable++ # affects both names
</pre>
<p>If this behaviour is desired when working with Package::Stash, simply pass Package::Stash a scalar ref:</p>

<pre>  my $stash = Package::Stash-&gt;new('Some::Namespace');
  my $variable = 1;
  # $Some::Namespace::name is now $variable
  $stash-&gt;add_symbol('$name', \$variable);
  $variable++
  # $Some::Namespace::name == 2 , $variable == 2
</pre>
<p>This will be what you want as well if you're ever working with Readonly variables:</p>

<pre>  use Readonly;
  Readonly my $value, 'hello';
  $stash-&gt;add_symbol('$name', \$value); # reference
  print $Some::Namespace::name; # hello
  # Tries to modify the read-only 'hello' and dies.
  $Some::Namespace::name .= &quot; world&quot;;
  $stash-&gt;add_symbol('$name', $value); # copy
  print $Some::Namespace::name; # hello
  # No problem, modifying a copy, not the original
  $Some::Namespace::name .= &quot; world&quot;;
</pre> <h2>BUGS / CAVEATS</h2>
<ul> <li>Prior to perl 5.10, scalar slots are only considered to exist if they are defined <p>This is due to a shortcoming within perl itself. See &quot;Making References&quot; in perlref point 7 for more information.</p> </li> <li>GLOB and FORMAT variables are not (yet) accessible through this module.</li> <li>Also, see the BUGS section for the specific backends (Package::Stash::XS and Package::Stash::PP)</li>
</ul> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>Class::MOP::Package <p>This module is a factoring out of code that used to live here</p> </dd>
</dl> <h2>HISTORY</h2>
<p>Based on code from Class::MOP::Package, by Stevan Little and the Moose Cabal.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Package-Stash&gt; (or bug-Package-Stash@rt.cpan.org &lt;mailto:bug-Package-Stash@rt.cpan.org&gt;).</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan.little@iinteractive.com&gt;</li> <li>Jesse Luehrs &lt;doy@tozt.net&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Carlos Lima &lt;carlos@multi&gt;</li> <li>Christian Walde &lt;walde.christian@googlemail.com&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Justin Hunter &lt;justin.d.hunter@gmail.com&gt;</li> <li>Kent Fredric &lt;kentfredric@gmail.com&gt;</li> <li>Niko Tyni &lt;ntyni@debian.org&gt;</li> <li>Renee &lt;reb@perl-services.de&gt;</li> <li>Tim Bunce &lt;Tim.Bunce@pobox.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Jesse Luehrs.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
