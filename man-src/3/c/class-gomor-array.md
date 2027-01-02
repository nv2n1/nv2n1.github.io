---
title: "Class::Gomor::Array(3)"
name: "class-gomor-array"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-gomor-array/"
description: "Class::Gomor::Array – class and object builder, array version"
---

<p>Class::Gomor::Array – class and object builder, array version</p> <h2>SYNPOSIS</h2>
<pre>   # Create a base class in BaseClass.pm
   package My::BaseClass;
   require Class::Gomor::Array;
   our @ISA = qw(Class::Gomor::Array);
   our @AS = qw(attribute1 attribute2);
   our @AA = qw(attribute3 attribute4);
   our @AO = qw(other);
   # You should initialize yourself array attributes
   sub new { shift-&gt;SUPER::new(attribute3 =&gt; [], attribute4 =&gt; [], @_) }
   # Create indices and accessors
   My::BaseClass-&gt;cgBuildIndices;
   My::BaseClass-&gt;cgBuildAccessorsScalar(\@AS);
   My::BaseClass-&gt;cgBuildAccessorsArray(\@AA);
   sub other {
      my $self = shift;
      @_ ? $self-&gt;[$self-&gt;cgGetIndice('other')] = [ split(/\n/, shift) ]
         : @{$self-&gt;[$self-&gt;cgGetIndice('other')]};
   }
   1;
   # Create a subclass in SubClass.pm
   package My::SubClass;
   require My::BaseClass;
   our @ISA = qw(My::BaseClass);
   our @AS = qw(subclassAttribute);
   My::SubClass-&gt;cgBuildIndices;
   My::SubClass-&gt;cgBuildAccessorsScalar(\@AS);
   sub new {
      shift-&gt;SUPER::new(
         attribute1 =&gt; 'val1',
         attribute2 =&gt; 'val2',
         attribute3 =&gt; [ 'val3', ],
         attribute4 =&gt; [ 'val4', ],
         other      =&gt; [ 'none', ],
         subclassAttribute =&gt; 'subVal',
      );
   }
   1;
   # A program using those classes
   my $new = My::SubClass-&gt;new;
   my $val1     = $new-&gt;attribute1;
   my @values3  = $new-&gt;attribute3;
   my @otherOld = $new-&gt;other;
   $new-&gt;other(&quot;str1\nstr2\nstr3&quot;);
   my @otherNew = $new-&gt;other;
   print &quot;@otherNew\n&quot;;
   $new-&gt;attribute2('newValue');
   $new-&gt;attribute4([ 'newVal1', 'newVal2', ]);
</pre> <h2>DESCRIPTION</h2>
<p>This class is a subclass from <b>Class::Gomor</b>. It implements objects as array references, and inherits methods from <b>Class::Gomor</b>.</p> <h2>GLOBAL VARIABLES</h2>
<p>See <b>Class::Gomor</b>.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new</b> (hash)</dt> 
<dd>Object constructor. This is where user passed attributes (hash argument) are checked against valid attributes (gathered by <b>cgGetAttributes</b> method). Valid attributes are those that exists (doh!), and have not an undef value. The default is to check this, you can avoid it by setting <b></b><b>$NoCheck</b><b></b> global variable (see perldoc <b>Class::Gomor</b>).</dd> 
<dt><b>cgBuildIndices</b></dt> 
<dd>You MUST call this method one time at the beginning of your classes, and all subclasses (even if you do not add new attributes). It will build the matching between object attributes and their indices inside the array object. Global variables will be created in your class, with the following format: <b></b><b>$_</b><b>_attributeName</b>.</dd> 
<dt><b>cgBuildAccessorsScalar</b> (array ref)</dt> 
 
<dt><b>cgBuildAccessorsArray</b> (array ref)</dt> 
<dd>See <b>Class::Gomor</b>.</dd> 
<dt><b>cgGetIndice</b> (scalar)</dt> 
<dd>Returns the array indice of specified attribute passed as a parameter. You can use it in your programs to avoid calling directly the global variable giving indice information concerning requesting object, thus avoiding using `no strict 'vars';'. This method is usually used when you build your own accessors (those using attributes defined in <b></b><b>@AO</b><b></b>).</dd> 
<dt><b>cgClone</b> [ (scalar) ]</dt> 
<dd>You can clone one of your objects by calling this method. An optional parameter may be used to create multiple clones. Cloning will occure only on the first level attributes, that is, if you have attributes containing other objects, they will not be cloned.</dd> 
<dt><b>cgFullClone</b> [ (scalar) ]</dt> 
<dd>This method is the same as <b>cgClone</b>, but will clone all attributes recursively, but only if they are subclassed from <b>Class::Gomor</b>. So, objects created with other modules than <b>Class::Gomor::Array</b> or <b>Class::Gomor::Hash</b> will not be cloned. <p>Another thing to note, there is no catch for cycling references (when you link two objects with each others). You have been warned.</p> </dd> 
<dt><b>cgDumper</b></dt> 
<dd>Will return a string as with <b>Data::Dumper</b> Dumper method. This is useful for debugging purposes, because an arrayref object does not include attributes names.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Class::Gomor</p> <h2>AUTHOR</h2>
<p>Patrice &lt;GomoR&gt; Auffret</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2004-2015, Patrice &lt;GomoR&gt; Auffret</p>
<p>You may distribute this module under the terms of the Artistic license. See LICENSE.Artistic file in the source distribution archive.</p>
