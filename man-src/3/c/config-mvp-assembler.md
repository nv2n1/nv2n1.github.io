---
title: "Config::MVP::Assembler(3)"
name: "config-mvp-assembler"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-mvp-assembler/"
description: "Config::MVP::Assembler – multivalue-property config-loading state machine"
---

<p>Config::MVP::Assembler – multivalue-property config-loading state machine</p> <h2>VERSION</h2>
<p>version 2.200013</p> <h2>DESCRIPTION</h2>
<p>First, you should probably read the example of using Config::MVP. If you already know how it works, keep going.</p>
<p>Config::MVP::Assembler is a helper for constructing a Config::MVP::Sequence object. It's a very simple state machine that lets you signal what kind of events you've encountered while reading configuration.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>sequence_class</h3>
<p>This attribute stores the name of the class to be used for the assembler's sequence. It defaults to Config::MVP::Sequence.</p> <h3>section_class</h3>
<p>This attribute stores the name of the class to be used for sections created by the assembler. It defaults to Config::MVP::Section.</p> <h3>sequence</h3>
<p>This is the sequence that the assembler is assembling. It defaults to a new instance of the assembler's &quot;sequence_class&quot;.</p> <h2>METHODS</h2> <h3>begin_section</h3>
<pre>  $assembler-&gt;begin_section($package_moniker, $name);
  $assembler-&gt;begin_section($package_moniker);
  $assembler-&gt;begin_section( \$package );
</pre>
<p>This method tells the assembler that it should begin work on a new section with the given identifier. If it is already working on a section, an error will be raised. See &quot;change_section&quot; for a method to begin a new section, ending the current one if needed.</p>
<p>The package moniker is expanded by the &quot;expand_package&quot; method. The name, if not given, defaults to the package moniker. These data are used to create a new section and the section is added to the end of the sequence. If the package argument is a reference, it is used as the literal value for the package, and no expansion is performed. If it is a reference to undef, a section with no package is created.</p> <h3>end_section</h3>
<pre>  $assembler-&gt;end_section;
</pre>
<p>This ends the current section. If there is no current section, an exception is raised.</p> <h3>change_section</h3>
<pre>  $assembler-&gt;change_section($package_moniker, $name);
  $assembler-&gt;change_section($package_moniker);
</pre>
<p>This method calls &quot;begin_section&quot;, first calling &quot;end_section&quot; if needed.</p> <h3>add_value</h3>
<pre>  $assembler-&gt;add_value( $name =&gt; $value );
</pre>
<p>This method tells the assembler that it has encountered a named value and should add it to the current section. If there is no current section, an exception is raised. (If this is not the first time we've seen the name in the section and it's not a multivalue property, the section class will raise an exception on its own.)</p> <h3>expand_package</h3>
<p>This method is passed a short identifier for a package and is expected to return the full name of the module to load and package to interrogate. By default it simply returns the name it was passed, meaning that package names must be given whole to the &quot;change_section&quot; method.</p> <h3>current_section</h3>
<p>This returns the section object onto which the assembler is currently adding values. If no section has yet been created, this method will return false.</p> <h2>TYPICAL USE</h2>
<pre>  my $assembler = Config::MVP::Assembler-&gt;new;
  # Maybe you want a starting section:
  my $starting_section = $assembler-&gt;section_class-&gt;new({ name =&gt; '_' });
  $assembler-&gt;sequence-&gt;add_section($section_starting);
  # We'll add some values, which will go to the starting section:
  $assembler-&gt;add_value(x =&gt; 10);
  $assembler-&gt;add_value(y =&gt; 20);
  # Change to a new section...
  $assembler-&gt;change_section($moniker);
  # ...and add values to that section.
  $assembler-&gt;add_value(x =&gt; 100);
  $assembler-&gt;add_value(y =&gt; 200);
</pre>
<p>The code above creates an assembler and populates it step by step. In the end, to get values, you could do something like this:</p>

<pre>  my @output;
  for my $section ($assembler-&gt;sequence-&gt;sections) {
    push @output, [ $section-&gt;name, $section-&gt;package, $section-&gt;payload ];
  }
</pre>
<p>When changing sections, the given section &quot;moniker&quot; is used for the new section name. The result of passing that moniker to the assembler's &quot;expand_package&quot; method is used as the section's package name. (By default, this method does nothing.) The new section's &quot;multivalue_args&quot; and &quot;aliases&quot; are determined by calling the &quot;mvp_multivalue_args&quot; and &quot;mvp_aliases&quot; methods on the package.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
