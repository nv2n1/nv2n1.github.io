---
title: "Mixin::ExtraFields(3)"
name: "mixin-extrafields"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mixin-extrafields/"
description: "Mixin::ExtraFields – add extra stashes of data to your objects"
---

<p>Mixin::ExtraFields – add extra stashes of data to your objects</p> <h2>VERSION</h2>
<p>version 0.140003</p> <h2>SYNOPSIS</h2>
<p>If you use the ExtraFields mixin in your class:</p><pre><code>  package Corporate::WorkOrder;
  use Mixin::ExtraFields -fields =&gt; {
    id      =&gt; 'workorder_id',
    moniker =&gt; 'note',
    driver  =&gt; { HashGuts =&gt; { hash_key =&gt; '_notes' } }
  };</code></pre><p>...your objects will then have methods for manipulating their extra fields:</p><pre><code>  my $workorder = Corporate::WorkOrder-&gt;retrieve(1234);
  if ($workorder-&gt;note_exists('debug_next')) {
    warn $workorder-&gt;note_get('debug_next');
    $workorder-&gt;note_delete('debug_next');
  }
  if ($workorder-&gt;note_get('time_bomb')) {
    $workorder-&gt;note_delete_all;
    $workorder-&gt;note_set(
      last_explosion  =&gt; time,
      explosion_cause =&gt; 'time bomb',
    );
  }</code></pre><h2>DESCRIPTION</h2>
<p>Sometimes your well-defined object needs a way to tack on arbirary extra fields. This might be a set of session-specific ephemeral data, a stash of settings that need to be easy to grow over time, or any sort of name-and-value parameters. Adding more and more methods can be cumbersome, and may not be helpful if the names vary greatly. Accessing an object's guts directly is simple, but is difficult to control when subclassing, and can make altering your object's structure difficult.</p>
<p>Mixin::ExtraFields provides a simple way to add an arbitrary number of stashes for named data. These data can be stored in the object, in a database, or anywhere else. The storage mechanism is abstracted away from the provided interface, so one storage mechanism can be easily swapped for another. Multiple ExtraFields stashes can be mixed into one class, using one or many storage mechanisms.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>MIXING IN</h2>
<p>To create a stash of extra fields, just &quot;use&quot; Mixin::ExtraFields and import the &quot;fields&quot; group like this:</p>

<pre>  use Mixin::ExtraFields -fields =&gt; { driver =&gt; 'SomeDriver' };
</pre>
<p>The only argument required for the group is &quot;driver&quot;, which names the driver (storage mechanism) to use. For more information, see &quot;Specifying a Driver&quot;, below.</p>
<p>Other valid arguments are:</p>

<pre>  id - the name of the method to call on objects to get their unique identifier
       default: id; an explicit undef will use each object's reference addr
  moniker - the name to use in forming mixed-in method names
            default: extra
</pre> <h3>Specifying a Driver</h3>
<p>The &quot;driver&quot; argument can be given as either a driver identifier or a reference to a hash of options. If given as a hash reference, one of the entries in the hash must be &quot;class&quot;, giving the driver identifier for the driver.</p>
<p>A driver identifier must be either:</p>
<ul> <li>an object of a class descended from the driver base class</li> <li>a partial class name, to follow the driver base class name</li> <li>a full class name, prepended with +</li>
</ul>
<p>The driver base class is provided by the &quot;driver_base_class&quot; method. In almost all cases, it will be &quot;Mixin::ExtraFields::Driver&quot;.</p> <h2>GENERATED METHODS</h2>
<p>The default implementation of Mixin::ExtraFields provides a number of methods for accessing the extras.</p>
<p>Wherever &quot;extra&quot; appears in the following method names, the &quot;moniker&quot; argument given to the &quot;fields&quot; group will be used instead. For example, if the use statement looked like this:</p>

<pre> use Mixin::ExtraFields -fields =&gt; { moniker =&gt; 'info', driver =&gt; 'HashGuts' };
</pre>
<p>...then a method called &quot;exists_info&quot; would be generated, rather than &quot;exists_extra&quot;. The &quot;fields&quot; group also respects renaming options documented in Sub::Exporter.</p> <h3>exists_extra</h3>
<pre>  if ($obj-&gt;exists_extra($name)) { ... }
</pre>
<p>This method returns true if there is an entry in the extras for the given name.</p> <h3>get_extra</h3> <h3>get_detailed_extra</h3>
<pre>  my $value = $obj-&gt;get_extra($name);
  my $value_hash = $obj-&gt;get_detailed_extra($name);
</pre>
<p>These methods return the entry for the given name. If none exists, the method returns undef. The detailed version of this method will return a hashref describing all information available about the entry. While this information is driver-specific, it is required to have an entry for the key &quot;entry&quot;, providing the value that would have been returned by &quot;get_extra&quot;.</p> <h3>get_all_extra</h3> <h3>get_all_detailed_extra</h3>
<pre>  my %extra = $obj-&gt;get_all_extra;
  my %extra_hash = $obj-&gt;get_all_detailed_extra;
</pre>
<p>These methods return a list of name/value pairs. The values are in the same form as those returned by the get-by-name methods, above.</p> <h3>get_all_extra_names</h3>
<pre>  my @names = $obj-&gt;get_all_extra_names;
</pre>
<p>This method returns the names of all existing extras.</p> <h3>set_extra</h3>
<pre>  $obj-&gt;set_extra($name =&gt; $value);
</pre>
<p>This method sets the given extra. If no entry existed before, one is created. If one existed for this name, it is replaced.</p> <h3>delete_extra</h3>
<pre>  $obj-&gt;delete_extra($name);
</pre>
<p>This method deletes the named entry. After deletion, no entry will exist for that name.</p> <h3>delete_all_extra</h3>
<pre>  $obj-&gt;delete_all_extra;
</pre>
<p>This method deletes all entries for the object.</p> <h2>SUBCLASSING</h2>
<p>Mixin::ExtraFields can be subclassed to produce different methods, provide different names, or behave differently in other ways. Subclassing Mixin::ExtraFields can produce many distinct and powerful tools.</p>
<p>None of the generated methods, above, are implemented in Mixin::ExtraFields. The methods below are its actual methods, which work together to build and export the methods that are mixed in. These are the methods you should override when subclassing Mixin::ExtraFields.</p>
<p>For information on writing drivers, see Mixin::ExtraFields::Driver.</p> <h3>default_moniker</h3>
<p>This method returns the default moniker. The default default moniker defaults to the default &quot;extra&quot;.</p> <h3>methods</h3>
<p>This method returns a list of base method names to construct and install. These method names will be transformed into the installed method names via &quot;method_name&quot;.</p>

<pre>  my @methods = Mixin::ExtraFields-&gt;methods;
</pre> <h3>method_name</h3>
<pre>  my $method_name = Mixin::ExtraFields-&gt;method_name($method_base, $moniker);
</pre>
<p>This method returns the method name that will be installed into the importing class. Its default behavior is to join the method base (which comes from the &quot;methods&quot; method) and the moniker with an underscore, more or less.</p> <h3>driver_method_name</h3>
<p>This method returns the name of the driver method used to implement the given method name. This is primarily useful in the default implementation of MixinExtraFields, where there is a one-to-one correspondence between installed methods and driver methods.</p>
<p>Changing this method could very easily cause incompatibility with standard driver classes, and should only be done by the wise, brave, or reckless.</p> <h3>gen_fields_group</h3>
<pre>  my $sub_href = Mixin::ExtraFields-&gt;gen_fields_group($name, \%arg, \%col);
</pre>
<p>This method is a group generator, as used by Sub::Exporter and described in its documentation. It is the method you are least likely to subclass.</p> <h3>build_method</h3>
<pre>  my $code = Mixin::ExtraFields-&gt;build_method($method_name, \%arg);
</pre>
<p>This routine builds the requested method. It is passed a method name in the form returned by the &quot;methods&quot; method and a hashref of the following data:</p>

<pre>  id_method - the method to call on objects to get their unique id
  driver    - the storage driver
  moniker   - the moniker of the set of extras being built
</pre>
<p><b>Note!</b> The values for the above arguments are references to the values you'd expect. That is, if the id method is &quot;foo&quot; you will be given an reference to the string foo. (This reduces the copies of common values that will be enclosed into generated code.)</p> <h3>default_driver_arg</h3>
<pre>  my $arg = Mixin::ExtraFields-&gt;default_driver_arg;
</pre>
<p>This method a default value for the &quot;driver&quot; argument to the fields group generator. By default, this method will croak if called.</p> <h3>build_driver</h3>
<pre>  my $driver = Mixin::ExtraFields-&gt;build_driver($arg);
</pre>
<p>This method constructs and returns the driver object to be used by the generated methods. It is passed the &quot;driver&quot; argument given in the importing code's &quot;use&quot; statement.</p> <h3>driver_base_class</h3>
<p>This is the name of the name of the class which drivers are expected to subclass. By default it returns &quot;Mixin::ExtraFields::Driver&quot;.</p> <h2>TODO</h2>
<dl> 
<dt>•</dt> 
<dd>handle invocants without ids (classes) and drivers that don't need ids</dd>
</dl> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Ricardo SIGNES &lt;rjbs@codesimply.com&gt;</li> <li>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
