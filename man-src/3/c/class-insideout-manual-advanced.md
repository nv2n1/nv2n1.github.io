---
title: "Class::InsideOut::Manual::Advanced(3)"
name: "class-insideout-manual-advanced"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-insideout-manual-advanced/"
description: "Class::InsideOut::Manual::Advanced – guide to advanced usage"
---

<p>Class::InsideOut::Manual::Advanced – guide to advanced usage</p> <h2>VERSION</h2>
<p>version 1.14</p> <h2>DESCRIPTION</h2>
<p>This manual provides further documentation for advanced usage of Class::InsideOut.</p> <h3>Customizing accessors</h3>
<p>&quot;Class::InsideOut&quot; supports custom subroutine hooks to modify the behavior of accessors. Hooks are passed as property options: &quot;set_hook&quot; and &quot;get_hook&quot;.</p>
<p>The &quot;set_hook&quot; is called when the accessor is called with an argument. The hook subroutine receives the entire argument list. Just before the hook is called, $_ is locally aliased to the first argument for convenience. When the &quot;set_hook&quot; returns, the property is set equal to $_. This feature is useful for on-the-fly modification of the value that will be stored.</p>

<pre>  public initials =&gt; my %initials, {
     set_hook =&gt; sub { $_ = uc $_ }
  };
 
  public tags =&gt; my %tags, {
     set_hook =&gt; sub { $_ = [ @_ ] } # stores arguments in a reference
  };
</pre>
<p>If the &quot;set_hook&quot; dies, the error is caught and rethrown with a preamble that includes the name of the accessor. The error should end with a newline to prevent &quot;die&quot; from adding 'at ... filename line N'. The correct location will be added when the error is rethrown with &quot;croak&quot;:</p>

<pre>  public height  =&gt; my %height, {
     set_hook =&gt; sub { /^\d+$/ or die &quot;must be a positive integer&quot; }
  };
 
  # dies with &quot;height() must be a positive integer at ...&quot;
  $person-&gt;height(3.5);
</pre>
<p><i>Note that the return value of the </i><i>&quot;set_hook&quot;</i><i> function is ignored.</i> This simplifies syntax in the case where &quot;die&quot; is used to validate input.</p>
<p>The &quot;get_hook&quot; is called when the accessor is called without an argument. Just before the hook is called, $_ is set equal to the property value of the object for convenience. The hook is called in the same context (i.e. list versus scalar) as the accessor. <i>The return value of the hook is</i> <i>passed through as the return value of the accessor.</i></p>

<pre>  public tags =&gt; my %tags, {
     set_hook =&gt; sub { $_ = [ @_ ] }, # stores arguments in a reference
     get_hook =&gt; sub { @$_ }          # return property as a list
  };
</pre>
<p>Because $_ is a copy, not an alias, of the property value, it can be modified directly, if necessary, without affecting the underlying property.</p>
<p>As with &quot;set_hook&quot;, the &quot;get_hook&quot; can die to indicate an error condition and errors are handled similarly. This could be used as a way to implement a protected property:</p>

<pre>  sub _protected { 
     die &quot;is protected\n&quot; unless caller(2)-&gt;isa(__PACKAGE__)
  }
 
  public hidden =&gt; my %hidden, {
     get_hook =&gt; \&amp;_protected,
     set_hook =&gt; \&amp;_protected,
  }
</pre>
<p>Accessor hooks can be set as a global default with the &quot;options&quot; function, though they may still be overridden with options passed to specific properties.</p> <h3>Black-box inheritance</h3>
<p>Because inside-out objects built with &quot;Class::InsideOut&quot; can use any type of reference for the object, inside-out objects can be built from other objects. This is useful to extend a superclass without needing to know whether it is based on hashes, array, or other types of blessed references.</p>

<pre>  use base 'IO::File';
 
  sub new {
    my ($class, $filename) = @_;
 
    my $self = IO::File-&gt;new( $filename );
 
    register( $self, $class );
  }
</pre>
<p>In the example above, &quot;IO::File&quot; is a superclass. The object is an &quot;IO::File&quot; object, re-blessed into the inside-out class. The resulting object can be used directly anywhere an &quot;IO::File&quot; object would be, without interfering with any of its own inside-out functionality.</p>
<p>Classes using black-box inheritance should consider providing a &quot;DEMOLISH&quot; function that calls the black-box class destructor explicitly.</p> <h3>Serialization</h3>
<p>&quot;Class::InsideOut&quot; automatically imports &quot;STORABLE_freeze&quot; and &quot;STORABLE_thaw&quot; methods to provide serialization support with Storable.Due to limitations of &quot;Storable&quot;, this serialization will only work for objects based on scalars, arrays or hashes.</p>
<p>References to objects within the object being frozen will result in clones upon thawing unless the other references are included in the same freeze operation. (See &quot;Storable&quot; for details.)</p>

<pre>   # assume $alice and $bob are objects
   $alice-&gt;friends( $bob );
   $bob-&gt;friends( $alice );
 
   $alice2 = Storable::dclone( $alice );
 
   # $bob was cloned, too, thanks to the reference
   die if $alice2-&gt;has_friend( $bob ); # doesn't die
 
   # get alice2's friend
   ($bob2) = $alice2-&gt;friends();
 
   # preserved relationship between bob2 and alice2
   die unless $bob2-&gt;has_friend( $alice2 ); # doesn't die
</pre>
<p>&quot;Class::InsideOut&quot; also allows customizing freeze and thaw hooks. When an object is frozen, if its class or any superclass provides a &quot;FREEZE&quot; method, they are each called with the object as an argument <i>prior</i> to the rest of the freezing process. This allows for custom preparation for freezing, such as writing a cache to disk, closing network connections, or disconnecting database handles.</p>
<p>Likewise, when a serialized object is thawed, if its class or any superclass provides a &quot;THAW&quot; method, they are each called <i>after</i> the object has been thawed with the thawed object as an argument.</p>
<p>&quot;Class::InsideOut&quot; also supports serialization of singleton objects for recent versions of &quot;Storable&quot; (2.14 or later) that support &quot;STORABLE_attach&quot;. Users must signal that &quot;STORABLE_attach&quot; should be used instead of &quot;STORABLE_thaw&quot; by adding &quot;:singleton&quot; to their import line as follows:</p>

<pre>   use Class::InsideOut qw( :std :singleton );
</pre>
<p>When attaching, the singleton object will be recreated in one of two ways:</p>
<p>1. If the singleton class contains an &quot;ATTACH&quot; method, it will be called with three arguments: the class name, a flag for whether this is part of a dclone, and a data structure representing the object:</p>

<pre>     $data = {
         class =&gt; ref $obj,              # class name
         type =&gt; $type,                  # object reference type
         contents =&gt; $contents,          # object reference contents
         properties =&gt; \%property_vals,  # HoH of classes and properties
     }
</pre>
<p>&quot;contents&quot; is a reference of the same type as &quot;type&quot;. &quot;properties&quot; is a multi-level hash, with the names of the class and any superclasses as top-level keys and property labels as second-level keys. This data may be used to reconstruct or reattach to the singleton. The &quot;ATTACH&quot; method should return the singleton.</p>
<p>2. If no &quot;ATTACH&quot; routine is found, but the class has or inherits a &quot;new&quot; method, then &quot;new&quot; will be called with no arguments and the result will be returned as the singleton.</p> <h3>Thread-safety</h3>
<p>Because &quot;Class::InsideOut&quot; uses memory addresses as indices to object properties, special handling is necessary for use with threads. When a new thread is created, the Perl interpreter is cloned, and all objects in the new thread will have new memory addresses. Starting with Perl 5.8, if a &quot;CLONE&quot; function exists in a package, it will be called when a thread is created to provide custom responses to thread cloning. (See perlmod for details.) To avoid bugs in the implementation of threading, Perl 5.8.5 or later is strongly recommended.</p>
<p>&quot;Class::InsideOut&quot; itself has a &quot;CLONE&quot; function that automatically fixes up properties in a new thread to reflect the new memory addresses for all classes created with &quot;Class::InsideOut&quot;. &quot;register&quot; must be called on all newly constructed inside-out objects to register them for use in &quot;Class::InsideOut::CLONE&quot;.</p>
<p>Users are strongly encouraged not to define their own &quot;CLONE&quot; functions as they may interfere with the operation of &quot;Class::InsideOut::CLONE&quot; and leave objects in an undefined state. Future versions may support a user-defined CLONE hook, depending on demand.</p>
<p><b>Limitations:</b></p>
<p>&quot;fork&quot; on Perl for Win32 is emulated using threads since Perl 5.6. (See perlfork.) As Perl 5.6 did not support &quot;CLONE&quot;, inside-out objects that use memory addresses (e.g. &quot;Class::InsideOut&quot;) are not fork-safe for Win32 on Perl 5.6. Win32 Perl 5.8 &quot;fork&quot; is supported.</p>
<p>The technique for thread-safety requires creating weak references using &quot;Scalar::Util::weaken()&quot;, which is implemented in XS. If the XS-version of Scalar::Util is not installed or if run on an older version of Perl without support for weak references, &quot;Class::InsideOut&quot; will issue a warning and continue without thread-safety. Also, objects will leak memory unless manually deregistered with a private function:</p>

<pre>  # destroying an object when weaken() isn't availalbe
  Class::InsideOut::_deregister( $obj );
  undef $obj;
</pre> <h2>SEE ALSO</h2>
<ul> <li>Class::InsideOut</li> <li>Class::InsideOut::Manual::About</li>
</ul> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2006 by David A. Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
