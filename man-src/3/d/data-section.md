---
title: "Data::Section(3)"
name: "data-section"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-section/"
description: "Data::Section – read multiple hunks of data out of your DATA section"
---

<p>Data::Section – read multiple hunks of data out of your DATA section</p> <h2>VERSION</h2>
<p>version 0.200008</p> <h2>SYNOPSIS</h2>
<pre><code>  package Letter::Resignation;
  use Data::Section -setup;
  sub quit {
    my ($class, $angry, %arg) = @_;
    my $template = $class-&gt;section_data(
      ($angry ? "angry_" : "professional_") . "letter"
    );
    return fill_in($$template, \%arg);
  }
  __DATA__
  __[ angry_letter ]__
  Dear jerks,
    I quit!
  -- 
  {{ $name }}
  __[ professional_letter ]__
  Dear {{ $boss }},
    I quit, jerks!
  -- 
  {{ $name }}</code></pre><h2>DESCRIPTION</h2>
<p>Data::Section provides an easy way to access multiple named chunks of line-oriented data in your module's DATA section. It was written to allow modules to store their own templates, but probably has other uses.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>WARNING</h2>
<p>You will need to use &quot;__DATA__&quot; sections and not &quot;__END__&quot; sections. Yes, it matters. Who knew!</p> <h2>EXPORTS</h2>
<p>To get the methods exported by Data::Section, you must import like this:</p>

<pre>  use Data::Section -setup;
</pre>
<p>Optional arguments may be given to Data::Section like this:</p>

<pre>  use Data::Section -setup =&gt; { ... };
</pre>
<p>Valid arguments are:</p>

<pre>  encoding     - if given, gives the encoding needed to decode bytes in
                 data sections; default; UTF-8
                 the special value &quot;bytes&quot; will leave the bytes in the string
                 verbatim
  inherit      - if true, allow packages to inherit the data of the packages
                 from which they inherit; default: true
  header_re    - if given, changes the regex used to find section headers
                 in the data section; it should leave the section name in $1
  default_name - if given, allows the first section to has no header and set
                 its name
</pre>
<p>Three methods are exported by Data::Section:</p> <h3>section_data</h3>
<pre>  my $string_ref = $pkg-&gt;section_data($name);
</pre>
<p>This method returns a reference to a string containing the data from the name section, either in the invocant's &quot;DATA&quot; section or in that of one of its ancestors. (The ancestor must also derive from the class that imported Data::Section.)</p>
<p>By default, named sections are delimited by lines that look like this:</p>

<pre>  __[ name ]__
</pre>
<p>You can use as many underscores as you want, and the space around the name is optional. This pattern can be configured with the &quot;header_re&quot; option (see above). If present, a single leading &quot;\&quot; is removed, so that sections can encode lines that look like section delimiters.</p>
<p>When a line containing only &quot;__END__&quot; is reached, all processing of sections ends.</p> <h3>section_data_names</h3>
<pre>  my @names = $pkg-&gt;section_data_names;
</pre>
<p>This returns a list of all the names that will be recognized by the &quot;section_data&quot; method.</p> <h3>merged_section_data</h3>
<pre>  my $data = $pkg-&gt;merged_section_data;
</pre>
<p>This method returns a hashref containing all the data extracted from the package data for all the classes from which the invocant inherits -- as long as those classes also inherit from the package into which Data::Section was imported.</p>
<p>In other words, given this inheritance tree:</p>

<pre>  A
   \
    B   C
     \ /
      D
</pre>
<p>...if Data::Section was imported by A, then when D's &quot;merged_section_data&quot; is invoked, C's data section will not be considered. (This prevents the read position of C's data handle from being altered unexpectedly.)</p>
<p>The keys in the returned hashref are the section names, and the values are <b>references to</b> the strings extracted from the data sections.</p> <h3>merged_section_data_names</h3>
<pre>  my @names = $pkg-&gt;merged_section_data_names;
</pre>
<p>This returns a list of all the names that will be recognized by the &quot;merged_section_data&quot; method.</p> <h3>local_section_data</h3>
<pre>  my $data = $pkg-&gt;local_section_data;
</pre>
<p>This method returns a hashref containing all the data extracted from the package on which the method was invoked. If called on an object, it will operate on the package into which the object was blessed.</p>
<p>This method needs to be used carefully, because it's weird. It returns only the data for the package on which it was invoked. If the package on which it was invoked has no data sections, it returns an empty hashref.</p> <h3>local_section_data_names</h3>
<pre>  my @names = $pkg-&gt;local_section_data_names;
</pre>
<p>This returns a list of all the names that will be recognized by the &quot;local_section_data&quot; method.</p> <h2>TIPS AND TRICKS</h2> <h3>MooseX::Declare and namespace::autoclean</h3>
<p>The namespace::autoclean library automatically cleans foreign routines from a class, including those imported by Data::Section.</p>
<p>MooseX::Declare does the same thing, and can also cause your &quot;__DATA__&quot; section to appear outside your class's package.</p>
<p>These are easy to address. The Sub::Exporter::ForMethods library provides an installer that will cause installed methods to appear to come from the class and avoid autocleaning. Using an explicit &quot;package&quot; statement will keep the data section in the correct package.</p>

<pre>   package Foo;
   use MooseX::Declare;
   class Foo {
     # Utility to tell Sub::Exporter modules to export methods.
     use Sub::Exporter::ForMethods qw( method_installer );
     # method_installer returns a sub.
     use Data::Section { installer =&gt; method_installer }, -setup;
     method my_method {
        my $content_ref = $self-&gt;section_data('SectionA');
        print $$content_ref;
     }
   }
   __DATA__
   __[ SectionA ]__
   Hello, world.
</pre> <h2>SEE ALSO</h2>
<ul> <li>article for RJBS Advent 2009 &lt;http://advent.rjbs.manxome.org/2009/2009-12-09.html&gt;</li> <li>Inline::Files does something that is at first look similar, <p>but it works with source filters, and contains the warning:</p>  <pre>  It is possible that this module may overwrite the source code in files that
  use it. To protect yourself against this possibility, you are strongly
  advised to use the -backup option described in &quot;Safety first&quot;.
    </pre> <p>Enough said.</p> </li>
</ul> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Christian Walde &lt;walde.christian@googlemail.com&gt;</li> <li>Dan Kogai &lt;dankogai+github@gmail.com&gt;</li> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>David Steinbrunner &lt;dsteinbrunner@pobox.com&gt;</li> <li>Graham Ollis &lt;plicease@cpan.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Kenichi Ishigaki &lt;ishigaki@cpan.org&gt;</li> <li>kentfredric &lt;kentfredric+gravitar@gmail.com&gt;</li> <li>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</li> <li>Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
