---
title: "Data::Faker(3)"
name: "data-faker"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-faker/"
description: "Data::Faker – Perl extension for generating fake data"
---

<p>Data::Faker – Perl extension for generating fake data</p> <h2>SYNOPSIS</h2>
<pre><code>  use Data::Faker;
  my $faker = Data::Faker-&gt;new();
  print "Name:    ".$faker-&gt;name."\n";
  print "Company: ".$faker-&gt;company."\n";
  print "Address: ".$faker-&gt;street_address."\n";
  print "         ".$faker-&gt;city.", ".$faker-&gt;us_state_abbr." ".$faker-&gt;us_zip_code."\n";</code></pre><h2>DESCRIPTION</h2>
<p>This module creates fake (but reasonable) data that can be used for things such as filling databases with fake information during development of database related applications.</p> <h2>OBJECT METHODS</h2>
<dl> 
<dt><b>new()</b></dt> 
<dd>Object constructor. As a shortcut, you can pass names of plugin modules to load to <b>new()</b>, although this does not actually restrict the functions available to the object, it just causes those plugins to be loaded if they haven't been loaded already. All Data::Faker objects in one interpreter share the plugin data, so that multiple objects don't multiply the memory requirements.</dd> 
<dt><b>methods()</b>;</dt> 
<dd>Return a list of the methods that have been provided by all of the loaded plugins.</dd> 
<dt><b>register_plugin()</b>;</dt> 
<dd>Plugin modules call <b>register_plugin()</b> to provide data methods. See any of the included plugin modules for examples.</dd>
</dl> <h2>LOADING PLUGINS</h2>
<p>You can specify which plugins to load by including just the base part of their name as an argument when loading the module with 'use'. For example if you only wanted to use data from the Data::Faker::Name module, you would load Data::Faker like this:</p>

<pre>  use Data::Faker qw(Name);
</pre>
<p>By default any modules matching Data::Faker::* in any directory in @INC will be loaded. You can also pass plugin names when calling the <b>new()</b> method, and they will be loaded if not already in memory. See <b>new()</b>.</p> <h2>WRITING PLUGINS</h2>
<p>Writing a plugin to provide new kinds of data is easy, all you have to do is create a module named Data::Faker::SomeModuleName that inherits from Data::Faker.</p>
<p>To provide data, the plugin merely needs to call the register_plugin function with one or more pairs of function name and function data, like this:</p>

<pre>  #!/usr/bin/perl -w
  use strict;
  use warnings;
  use Data::Faker;
  my $faker = Data::Faker-&gt;new();
  print &quot;My fake data is &quot;.$faker-&gt;some_data_function.&quot;\n&quot;;
  package Data::Faker::SomeData;
  use base 'Data::Faker';
  __PACKAGE__-&gt;register_plugin(
    some_data_function =&gt; [qw(foo bar baz gazonk)],
    another_data_item =&gt; sub { return '$some_data_function' },
  );
</pre>
<p>The first argument is the method that will be made available to your object, the second is a data source. If the data source is not a reference, it will simply be returned as the data, if it is a reference to an array, a random element from the array will be returned, and if it is a subroutine reference, the subroutine will be run and the results will be returned. The data that your data source provides is checked for two things, tokens (that look like perl variables, starting with a $), and numeric indicators (#). Any tokens found will be replaced with their values, and any numeric indicators will be replaced with random numbers. You can include a literal $ or # by prefacing it with a backslash. If you load more than one module that defines the same function, it has an additive effect, when the function is called one of the data sources provided will be selected at random and then it will be called to get a piece of data.</p>
<p>Some data source examples:</p>

<pre>  __PACKAGE__-&gt;register_plugin(
    age              =&gt; ['#','##'],
    monetary_amount  =&gt; ['\$####.##','\$###.##', '\$##.##', '\$#.##'],
    adult_age        =&gt; sub { int(rand(70)+18) },
  );
</pre>
<p>If your data source is a code reference, it will receive the calling object as an argument so you can build data out of other data if you need to. See Data::Faker::DateTime for some examples of this.</p> <h2>BUGS AND KNOWN ISSUES</h2>
<p>There is no way to selectively remove data sources from a plugin that was loaded, even if you didn't load it.</p> <h2>SEE ALSO</h2>
<p>Text::Lorem</p> <h2>AUTHOR</h2>
<p>Jason Kohles, &lt;email@jasonkohles.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2004-2005 by Jason Kohles</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
