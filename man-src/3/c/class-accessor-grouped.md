---
title: "Class::Accessor::Grouped(3)"
name: "class-accessor-grouped"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-accessor-grouped/"
description: "Class::Accessor::Grouped – Lets you build groups of accessors"
---

<p>Class::Accessor::Grouped – Lets you build groups of accessors</p> <h2>SYNOPSIS</h2>
<pre><code> use base 'Class::Accessor::Grouped';
 # make basic accessors for objects
 __PACKAGE__-&gt;mk_group_accessors(simple =&gt; qw(id name email));
 # make accessor that works for objects and classes
 __PACKAGE__-&gt;mk_group_accessors(inherited =&gt; 'awesome_level');
 # make an accessor which calls a custom pair of getters/setters
 sub get_column { ... this will be called when you do $obj-&gt;name() ... }
 sub set_column { ... this will be called when you do $obj-&gt;name('foo') ... }
 __PACKAGE__-&gt;mk_group_accessors(column =&gt; 'name');</code></pre><h2>DESCRIPTION</h2>
<p>This class lets you build groups of accessors that will call different getters and setters. The documentation of this module still requires a lot of work (<b>volunteers welcome &gt;.&gt;</b>), but in the meantime you can refer to this post &lt;http://lo-f.at/glahn/2009/08/WritingPowerfulAccessorsForPerlClasses.html&gt; for more information.</p> <h3>Notes on accessor names</h3>
<p>In general method names in Perl are considered identifiers, and as such need to conform to the identifier specification of &quot;qr/\A[A-Z_a-z][0-9A-Z_a-z]*\z/&quot;. While it is rather easy to invoke methods with non-standard names (&quot;$obj-&gt;${\&quot;anything goes&quot;}&quot;), it is not possible to properly declare such methods without the use of Sub::Name. Since this module must be able to function identically with and without its optional dependencies, starting with version 0.10008 attempting to declare an accessor with a non-standard name is a fatal error (such operations would silently succeed since version 0.08004, as long as Sub::Name is present, or otherwise would result in a syntax error during a string eval).</p>
<p>Unfortunately in the years since 0.08004 a rather large body of code accumulated in the wild that does attempt to declare accessors with funny names. One notable perpetrator is DBIx::Class::Schema::Loader, which under certain conditions could create accessors of the &quot;column&quot; group which start with numbers and/or some other punctuation (the proper way would be to declare columns with the &quot;accessor&quot; attribute set to &quot;undef&quot;).</p>
<p>Therefore an escape mechanism is provided via the environment variable &quot;CAG_ILLEGAL_ACCESSOR_NAME_OK&quot;. When set to a true value, one warning is issued <b>per class</b> on attempts to declare an accessor with a non-conforming name, and as long as Sub::Name is available all accessors will be properly created. Regardless of this setting, accessor names containing nulls &quot;\0&quot; are disallowed, due to various deficiencies in perl itself.</p>
<p>If your code base has too many instances of illegal accessor declarations, and a fix is not feasible due to time constraints, it is possible to disable the warnings altogether by setting $ENV{CAG_ILLEGAL_ACCESSOR_NAME_OK} to &quot;DO_NOT_WARN&quot; (observe capitalization).</p> <h2>METHODS</h2> <h3>mk_group_accessors</h3>
<pre> __PACKAGE__-&gt;mk_group_accessors(simple =&gt; 'hair_length', [ hair_color =&gt; 'hc' ]);
</pre>
<dl> 
<dt>Arguments: $group, @fieldspec</dt> 
<dd>Returns: none</dd>
</dl>
<p>Creates a set of accessors in a given group.</p>
<p>$group is the name of the accessor group for the generated accessors; they will call get_$group($field) on get and set_$group($field, $value) on set.</p>
<p>If you want to mimic Class::Accessor's mk_accessors $group has to be 'simple' to tell Class::Accessor::Grouped to use its own get_simple and set_simple methods.</p>
<p>@fieldspec is a list of field/accessor names; if a fieldspec is a scalar this is used as both field and accessor name, if a listref it is expected to be of the form [ $accessor, $field ].</p> <h3>mk_group_ro_accessors</h3>
<pre> __PACKAGE__-&gt;mk_group_ro_accessors(simple =&gt; 'birthdate', [ social_security_number =&gt; 'ssn' ]);
</pre>
<dl> 
<dt>Arguments: $group, @fieldspec</dt> 
<dd>Returns: none</dd>
</dl>
<p>Creates a set of read only accessors in a given group. Identical to &quot;mk_group_accessors&quot; but accessors will throw an error if passed a value rather than setting the value.</p> <h3>mk_group_wo_accessors</h3>
<pre> __PACKAGE__-&gt;mk_group_wo_accessors(simple =&gt; 'lie', [ subject =&gt; 'subj' ]);
</pre>
<dl> 
<dt>Arguments: $group, @fieldspec</dt> 
<dd>Returns: none</dd>
</dl>
<p>Creates a set of write only accessors in a given group. Identical to &quot;mk_group_accessors&quot; but accessors will throw an error if not passed a value rather than getting the value.</p> <h3>get_simple</h3>
<dl> 
<dt>Arguments: $field</dt> 
<dd>Returns: $value</dd>
</dl>
<p>Simple getter for hash-based objects which returns the value for the field name passed as an argument.</p> <h3>set_simple</h3>
<dl> 
<dt>Arguments: $field, $new_value</dt> 
<dd>Returns: $new_value</dd>
</dl>
<p>Simple setter for hash-based objects which sets and then returns the value for the field name passed as an argument.</p> <h3>get_inherited</h3>
<dl> 
<dt>Arguments: $field</dt> 
<dd>Returns: $value</dd>
</dl>
<p>Simple getter for Classes and hash-based objects which returns the value for the field name passed as an argument. This behaves much like Class::Data::Accessor where the field can be set in a base class, inherited and changed in subclasses, and inherited and changed for object instances.</p> <h3>set_inherited</h3>
<dl> 
<dt>Arguments: $field, $new_value</dt> 
<dd>Returns: $new_value</dd>
</dl>
<p>Simple setter for Classes and hash-based objects which sets and then returns the value for the field name passed as an argument. When called on a hash-based object it will set the appropriate hash key value. When called on a class, it will set a class level variable.</p>
<p><b>Note:</b>: This method will die if you try to set an object variable on a non hash-based object.</p> <h3>get_component_class</h3>
<dl> 
<dt>Arguments: $field</dt> 
<dd>Returns: $value</dd>
</dl>
<p>Gets the value of the specified component class.</p>

<pre> __PACKAGE__-&gt;mk_group_accessors('component_class' =&gt; 'result_class');
 $self-&gt;result_class-&gt;method();
 ## same as
 $self-&gt;get_component_class('result_class')-&gt;method();
</pre> <h3>set_component_class</h3>
<dl> 
<dt>Arguments: $field, $class</dt> 
<dd>Returns: $new_value</dd>
</dl>
<p>Inherited accessor that automatically loads the specified class before setting it. This method will die if the specified class could not be loaded.</p>

<pre> __PACKAGE__-&gt;mk_group_accessors('component_class' =&gt; 'result_class');
 __PACKAGE__-&gt;result_class('MyClass');
 $self-&gt;result_class-&gt;method();
</pre> <h2>INTERNAL METHODS</h2>
<p>These methods are documented for clarity, but are never meant to be called directly, and are not really meant for overriding either.</p> <h3>get_super_paths</h3>
<p>Returns a list of 'parent' or 'super' class names that the current class inherited from. This is what drives the traversal done by &quot;get_inherited&quot;.</p> <h3>make_group_accessor</h3>
<pre> __PACKAGE__-&gt;make_group_accessor('simple', 'hair_length', 'hair_length');
 __PACKAGE__-&gt;make_group_accessor('simple', 'hc', 'hair_color');
</pre>
<dl> 
<dt>Arguments: $group, $field, $accessor</dt> 
<dd>Returns: \&amp;accessor_coderef ?</dd>
</dl>
<p>Called by mk_group_accessors for each entry in @fieldspec. Either returns a coderef which will be installed at &quot;&amp;__PACKAGE__::$accessor&quot;, or returns &quot;undef&quot; if it elects to install the coderef on its own.</p> <h3>make_group_ro_accessor</h3>
<pre> __PACKAGE__-&gt;make_group_ro_accessor('simple', 'birthdate', 'birthdate');
 __PACKAGE__-&gt;make_group_ro_accessor('simple', 'ssn', 'social_security_number');
</pre>
<dl> 
<dt>Arguments: $group, $field, $accessor</dt> 
<dd>Returns: \&amp;accessor_coderef ?</dd>
</dl>
<p>Called by mk_group_ro_accessors for each entry in @fieldspec. Either returns a coderef which will be installed at &quot;&amp;__PACKAGE__::$accessor&quot;, or returns &quot;undef&quot; if it elects to install the coderef on its own.</p> <h3>make_group_wo_accessor</h3>
<pre> __PACKAGE__-&gt;make_group_wo_accessor('simple', 'lie', 'lie');
 __PACKAGE__-&gt;make_group_wo_accessor('simple', 'subj', 'subject');
</pre>
<dl> 
<dt>Arguments: $group, $field, $accessor</dt> 
<dd>Returns: \&amp;accessor_coderef ?</dd>
</dl>
<p>Called by mk_group_wo_accessors for each entry in @fieldspec. Either returns a coderef which will be installed at &quot;&amp;__PACKAGE__::$accessor&quot;, or returns &quot;undef&quot; if it elects to install the coderef on its own.</p> <h2>PERFORMANCE</h2>
<p>To provide total flexibility Class::Accessor::Grouped calls methods internally while performing get/set actions, which makes it noticeably slower than similar modules. To compensate, this module will automatically use the insanely fast Class::XSAccessor to generate the &quot;simple&quot;-group accessors if this module is available on your system.</p> <h3>Benchmark</h3>
<p>This is the benchmark of 200 get/get/set/get/set cycles on perl 5.16.2 with thread support, showcasing how this modules simple (CAG_S), inherited (CAG_INH) and inherited with parent-class data (CAG_INHP) accessors stack up against most popular accessor builders: Moose, Moo, Mo, Mouse (both pure-perl and XS variant), Object::Tiny::RW (OTRW), Class::Accessor (CA), Class::Accessor::Lite (CAL), Class::Accessor::Fast (CAF), Class::Accessor::Fast::XS (CAF_XS) and Class::XSAccessor (XSA)</p>

<pre>                      Rate CAG_INHP CAG_INH     CA  CAG_S    CAF  moOse   OTRW    CAL     mo  moUse HANDMADE    moo CAF_XS moUse_XS    XSA
 CAG_INHP  287.021+-0.02/s       --   -0.3% -10.0% -37.1% -53.1% -53.6% -53.7% -54.1% -56.9% -59.0%   -59.6% -59.8% -78.7%   -81.9% -83.5%
 CAG_INH  288.025+-0.031/s     0.3%      --  -9.7% -36.9% -52.9% -53.5% -53.5% -53.9% -56.7% -58.8%   -59.5% -59.7% -78.6%   -81.9% -83.5%
 CA       318.967+-0.047/s    11.1%   10.7%     -- -30.1% -47.9% -48.5% -48.5% -49.0% -52.1% -54.4%   -55.1% -55.3% -76.3%   -79.9% -81.7%
 CAG_S    456.107+-0.054/s    58.9%   58.4%  43.0%     -- -25.4% -26.3% -26.4% -27.0% -31.5% -34.8%   -35.8% -36.1% -66.1%   -71.3% -73.9%
 CAF      611.745+-0.099/s   113.1%  112.4%  91.8%  34.1%     --  -1.2%  -1.2%  -2.1%  -8.1% -12.6%   -14.0% -14.3% -54.5%   -61.5% -64.9%
 moOse    619.051+-0.059/s   115.7%  114.9%  94.1%  35.7%   1.2%     --  -0.1%  -1.0%  -7.0% -11.6%   -12.9% -13.3% -54.0%   -61.0% -64.5%
 OTRW       619.475+-0.1/s   115.8%  115.1%  94.2%  35.8%   1.3%   0.1%     --  -0.9%  -6.9% -11.5%   -12.9% -13.2% -54.0%   -61.0% -64.5%
 CAL      625.106+-0.085/s   117.8%  117.0%  96.0%  37.1%   2.2%   1.0%   0.9%     --  -6.1% -10.7%   -12.1% -12.5% -53.5%   -60.6% -64.2%
 mo         665.44+-0.12/s   131.8%  131.0% 108.6%  45.9%   8.8%   7.5%   7.4%   6.5%     --  -4.9%    -6.4%  -6.8% -50.5%   -58.1% -61.9%
 moUse       699.9+-0.15/s   143.9%  143.0% 119.4%  53.5%  14.4%  13.1%  13.0%  12.0%   5.2%     --    -1.6%  -2.0% -48.0%   -55.9% -59.9%
 HANDMADE   710.98+-0.16/s   147.7%  146.8% 122.9%  55.9%  16.2%  14.9%  14.8%  13.7%   6.8%   1.6%       --  -0.4% -47.2%   -55.2% -59.2%
 moo        714.04+-0.13/s   148.8%  147.9% 123.9%  56.6%  16.7%  15.3%  15.3%  14.2%   7.3%   2.0%     0.4%     -- -46.9%   -55.0% -59.1%
 CAF_XS   1345.55+-0.051/s   368.8%  367.2% 321.8% 195.0% 120.0% 117.4% 117.2% 115.3% 102.2%  92.2%    89.3%  88.4%     --   -15.3% -22.9%
 moUse_XS    1588+-0.036/s   453.3%  451.3% 397.9% 248.2% 159.6% 156.5% 156.3% 154.0% 138.6% 126.9%   123.4% 122.4%  18.0%       --  -9.0%
 XSA      1744.67+-0.052/s   507.9%  505.7% 447.0% 282.5% 185.2% 181.8% 181.6% 179.1% 162.2% 149.3%   145.4% 144.3%  29.7%     9.9%     --
</pre>
<p>Benchmarking program is available in the root of the repository &lt;http://search.cpan.org/dist/Class-Accessor-Grouped/&gt;:</p> <h3>Notes on Class::XSAccessor</h3>
<p>You can force (or disable) the use of Class::XSAccessor before creating a particular &quot;simple&quot; accessor by either manipulating the global variable $Class::Accessor::Grouped::USE_XS to true or false (preferably with localization, or you can do so before runtime via the &quot;CAG_USE_XS&quot; environment variable.</p>
<p>Since Class::XSAccessor has no knowledge of &quot;get_simple&quot; and &quot;set_simple&quot; this module does its best to detect if you are overriding one of these methods and will fall back to using the perl version of the accessor in order to maintain consistency. However be aware that if you enable use of &quot;Class::XSAccessor&quot; (automatically or explicitly), create an object, invoke a simple accessor on that object, and <b>then</b> manipulate the symbol table to install a &quot;get/set_simple&quot; override - you get to keep all the pieces.</p> <h2>AUTHORS</h2>
<p>Matt S. Trout &lt;mst@shadowcatsystems.co.uk&gt;</p>
<p>Christopher H. Laco &lt;claco@chrislaco.com&gt;</p> <h2>CONTRIBUTORS</h2>
<p>Caelum: Rafael Kitover &lt;rkitover@cpan.org&gt;</p>
<p>frew: Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux@gmail.com&gt;</p>
<p>groditi: Guillermo Roditi &lt;groditi@cpan.org&gt;</p>
<p>Jason Plum &lt;jason.plum@bmmsi.com&gt;</p>
<p>ribasushi: Peter Rabbitson &lt;ribasushi@cpan.org&gt;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) 2006-2010 Matt S. Trout &lt;mst@shadowcatsystems.co.uk&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as perl itself.</p>
