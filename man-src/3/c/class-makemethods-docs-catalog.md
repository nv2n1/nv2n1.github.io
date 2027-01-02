---
title: "Class::MakeMethods::Docs::Catalog(3)"
name: "class-makemethods-docs-catalog"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-makemethods-docs-catalog/"
description: "Class::MakeMethods::Docs::Catalog – List of Makable Method Types"
---

<p>Class::MakeMethods::Docs::Catalog – List of Makable Method Types</p> <h2>DESCRIPTION</h2>
<p>This document lists the various subclasses of Class::MakeMethods included in this distribution, and the method types each one provides.</p>
<p>See the documentation for each implementation for more details about the features it provides.</p>
<p>For each class, a parenthetical comment indicates whether the methods it generates are applicable to individual blessed objects (Instances), to class data (Global), or both (Any) =head2 Scoping</p>
<p>The final part of the name of a method-generating subclass typically indicates the scope or applicability of the methods it generates</p>
<dl> 
<dt>Hash</dt> 
<dd>For object instances based on blessed hashes with named values.</dd> 
<dt>Array</dt> 
<dd>For object instances based on blessed arrays with positional values.</dd> 
<dt>Scalar</dt> 
<dd>For object instances based on blessed scalars with a single value.</dd> 
<dt>InsideOut</dt> 
<dd>For any object instance regardless of underlying data type.</dd> 
<dt>Ref</dt> 
<dd>For any object instance regardless of underlying data type.</dd> 
<dt>Inheritable</dt> 
<dd>For data which can be set at the class, subclass, or instance level.</dd> 
<dt>Class</dt> 
<dd>For class data shared by all instances but different for each subclass</dd> 
<dt>ClassVar</dt> 
<dd>For class data shared by all instances but different for each subclass</dd> 
<dt>ClassInherit</dt> 
<dd>For class data shared by all instances but different for each subclass</dd> 
<dt>Global</dt> 
<dd>For global data shared by a class and all its instances and subclasses</dd> 
<dt>PackageVar</dt> 
<dd>For global data shared by a class and all its instances and subclasses</dd> 
<dt>Universal</dt> 
<dd># General method types that are widely applicable</dd>
</dl> <h3>Summary Charts</h3>
<p>This table shows which scopes are available in each generator family:</p>

<pre>  SCOPING          Basic      Standard   Evaled     Composite  Template
  Hash               +          +          +          +          +
  Array              +          +                     +          +
  Scalar                                                         +
  InsideOut                                                      +
  Ref                                                            +
  Inheritable                   +                     +          +
  Class                                                          +
  ClassVar                                                       +
  ClassInherit                                                   +
  Global             +          +                     +          +
  PackageVar                                                     +
  Universal                                           +          +
</pre>
<p>This table shows which types of methods are typically available in each generator family:</p>

<pre>  METHOD           Basic      Standard   Evaled     Composite  Template
  new                +          +                     +          +          
  scalar             +          +                     +          +
  string                                                         +
  string_index                                                   +
  number                                                         +
  boolean                                                        +
  boolean_index                                                  +
  bits                                                           +
  array              +          +                     +          +
  struct                                                         +
  hash               +          +                     +          +
  hash_of_arrays                                                 +
  tiedhash                                                       +
  object             +                                +          +
  instance                                                       +
  array_of_objects                                               +
  code                                                           +
  code_or_scalar                                                 +
</pre> <h2>BASIC CLASSES</h2> <h3>Basic::Hash (Instances)</h3>
<p>Methods for objects based on blessed hashes. See Class::MakeMethods::Basic::Hash for details.</p>
<ul> <li>new: create and copy instances</li> <li>scalar: get and set scalar values in each instance</li> <li>array: get and set values stored in an array referred to in each instance</li> <li>hash: get and set values in a hash referred to in each instance</li>
</ul> <h3>Basic::Array (Instances)</h3>
<p>Methods for manipulating positional values in arrays. See Class::MakeMethods::Basic::Array for details.</p>
<ul> <li>new: create and copy instances</li> <li>scalar: get and set scalar values in each instance</li> <li>array: get and set values stored in an array referred to in each instance</li> <li>hash: get and set values in a hash referred to in each instance</li>
</ul> <h3>Basic::Global (Global)</h3>
<p>Global methods are not instance-dependent; calling them by class name or from any instance or subclass will consistently access the same value. See Class::MakeMethods::Basic::Global for details.</p>
<ul> <li>scalar: get and set a global scalar value</li> <li>array: get and set values in a global array</li> <li>hash: get and set values in a global hash</li>
</ul> <h2>STANDARD CLASSES</h2> <h3>Standard::Hash (Instances)</h3>
<p>Methods for objects based on blessed hashes. See Class::MakeMethods::Standard::Hash for details.</p>
<ul> <li>new: create and copy instances</li> <li>scalar: get and set scalar values in each instance</li> <li>array: get and set values stored in an array referred to in each instance</li> <li>hash: get and set values in a hash referred to in each instance</li> <li>object: access an object referred to by each instance</li>
</ul> <h3>Standard::Array (Instances)</h3>
<p>Methods for manipulating positional values in arrays. See Class::MakeMethods::Standard::Array for details.</p>
<ul> <li>new: create and copy instances</li> <li>scalar: get and set scalar values in each instance</li> <li>array: get and set values stored in an array referred to in each instance</li> <li>hash: get and set values in a hash referred to in each instance</li> <li>object: access an object referred to by each instance</li>
</ul> <h3>Standard::Global (Global)</h3>
<p>Methods for manipulating global data. See Class::MakeMethods::Standard::Global for details.</p>
<ul> <li>scalar: get and set global scalar</li> <li>array: get and set values stored in a global array</li> <li>hash: get and set values in a global hash</li> <li>object: global access to an object ref</li>
</ul> <h3>Standard::Inheritable (Any)</h3>
<p>Methods for manipulating data which may be overridden per class or instance. Uses external data storage, so it works with objects of any underlying data type. See Class::MakeMethods::Standard::Inheritable for details.</p>
<dl> 
<dt>•</dt> 
<dd>scalar: get and set scalar values for each instance or class</dd>
</dl> <h2>COMPOSITE CLASSES</h2> <h3>Composite::Hash (Instances)</h3>
<p>Methods for objects based on blessed hashes. See Class::MakeMethods::Composite::Hash for details.</p>
<ul> <li>new: create and copy instances</li> <li>scalar: get and set scalar values in each instance</li> <li>array: get and set values stored in an array referred to in each instance</li> <li>hash: get and set values in a hash referred to in each instance</li> <li>object: access an object referred to by each instance</li>
</ul> <h3>Composite::Array (Instances)</h3>
<p>Methods for manipulating positional values in arrays. See Class::MakeMethods::Composite::Array for details.</p>
<ul> <li>new: create and copy instances</li> <li>scalar: get and set scalar values in each instance</li> <li>array: get and set values stored in an array referred to in each instance</li> <li>hash: get and set values in a hash referred to in each instance</li> <li>object: access an object referred to by each instance</li>
</ul> <h3>Composite::Global (Global)</h3>
<p>Methods for manipulating global data. See Class::MakeMethods::Composite::Global for details.</p>
<ul> <li>scalar: get and set global scalar</li> <li>array: get and set values stored in a global array</li> <li>hash: get and set values in a global hash</li> <li>object: global access to an object ref</li>
</ul> <h3>Composite::Inheritable (Any)</h3>
<p>Methods for manipulating data which may be overridden per class or instance. Uses external data storage, so it works with objects of any underlying data type. See Class::MakeMethods::Composite::Inheritable for details.</p>
<ul> <li>scalar: get and set scalar values for each instance or class</li> <li>hook: create a subroutine intended to have operations added to it</li>
</ul> <h3>Composite::Universal (Any)</h3>
<p>Methods for padding pre- and post-conditions to any class. See Class::MakeMethods::Composite::Universal for details.</p>
<dl> 
<dt>•</dt> 
<dd>patch: add pre and post operations to an existing subroutine</dd>
</dl> <h2>TEMPLATE CLASSES</h2> <h3>Template::Universal (Any)</h3>
<p>Meta-methods for any type of object. See Class::MakeMethods::Template::Universal.</p>
<ul> <li>no_op - a method with an empty body</li> <li>croak - a method which will croak if called</li> <li>method_init - calls other methods from a list of method name =&gt; argument pairs</li> <li>forward_methods - delegates to an object provided by another method</li>
</ul> <h3>Template::Ref (Any Instance)</h3>
<p>Methods for deep copies and comparisons. See Class::MakeMethods::Template::Ref.</p>
<ul> <li>clone: make a deep copy of an object instance</li> <li>prototype: make new objects by cloning a typical instance</li> <li>compare: compare one object to another</li>
</ul> <h3>Template::Generic (Abstract)</h3>
<p>The remaining subclasses inherit a similar collection of templates from Template::Generic, and provide a different type of scoping or binding for the functionality defined by the Generic template. See Class::MakeMethods::Template::Generic for details.</p> <h3>Template::Hash (Instances)</h3>
<p>The most commonly used implementation, for objects based on blessed hashes. See Class::MakeMethods::Template::Hash.</p>
<ul> <li>new: create and copy instances</li> <li>scalar: get and set scalar values in each instance</li> <li>string: get and set string values in each instance</li> <li>number: get and set numeric values in each instance</li> <li>boolean: get and set boolean values in each instance</li> <li>bits: get and set boolean values stored in a single value in each instance</li> <li>array: get and set values stored in an array referred to in each instance</li> <li>struct - methods for accessing values which are stored by position in an array</li> <li>hash: get and set values in a hash referred to in each instance</li> <li>tiedhash: get and set values in a tied hash referred to in each instance</li> <li>hash_of_arrays: for references to hashes of arrays contained in each instance</li> <li>object: set or access a reference to an object contained in each instance</li> <li>array_of_objects: manipulate an array of object references within in each instance</li> <li>code: set or call a function reference contained in each instance</li>
</ul> <h3>Template::Array (Instances)</h3>
<p>Methods for manipulating positional values in arrays. See Class::MakeMethods::Template::Array.</p>
<ul> <li>new: create and copy array instances</li> <li>scalar: get and set scalar values in a given array position</li> <li>string: get and set string values in a given array position</li> <li>number: get and set numeric values in a given array position</li> <li>boolean: get and set boolean values in a given array position</li> <li>builtin_isa: generates a wrapper around some builtin function, cacheing the results in the object and providing a by-name interface</li>
</ul> <h3>Template::Scalar (Instances)</h3>
<p>For objects based on blessed scalars. See Class::MakeMethods::Template::Scalar.</p>
<p>Note that these objects can generally only have one value accessor method, as all such accessors will refer to the same value.</p>
<ul> <li>new: create and copy instances</li> <li>scalar: get and set scalar values in each instance</li> <li>string: get and set a string value in each instance</li> <li>number: get and set a numeric value in each instance</li> <li>boolean: get and set a boolean value in each instance</li> <li>bits: get and set boolean values stored in a single value in each instance</li> <li>code: set or call a function reference contained in each instance</li>
</ul> <h3>Template::InsideOut (Instances)</h3>
<p>Stores values for objects in an external location hashed by identity. See Class::MakeMethods::Template::InsideOut.</p>
<p>Note that while the below constructor creates and returns scalar references, accessor methods can be created with this implementation for use with any type of object.</p>
<ul> <li>new: create and copy instances</li> <li>scalar: get and set scalar values associated with each instance</li> <li>string: get and set string values associated with each instance</li> <li>string_index: get and set string values associated with each instance, and maintain an index of instances by value</li> <li>number: get and set numeric values associated with each instance</li> <li>boolean: get and set boolean values associated with each instance</li> <li>boolean_index: get and set boolean values associated with each instance, and maintain a list of items which have the flag set</li> <li>bits: get and set boolean values stored in a single value associated with each instance</li> <li>array: get and set values stored in an array associated with each instance</li> <li>hash: get and set values in a hash associated with each instance</li> <li>code: set or call a function reference associated with each instance</li>
</ul> <h3>Template::Global (Global)</h3>
<p>Global methods are not instance-dependent; calling them by class name or from any instance will consistently access the same value. See Class::MakeMethods::Template::Static.</p>
<ul> <li>scalar: get and set a global scalar value</li> <li>string: get and set a global string value</li> <li>number: get and set a global number value</li> <li>boolean: get and set a global boolean value</li> <li>array: get and set values in a global array</li> <li>hash: get and set values in a global hash</li> <li>tiedhash: get and set values in a global tied hash</li> <li>hash_of_arrays: get and set values in a global hash of arrays</li> <li>object: set and access a global reference to an object</li> <li>instance: set and access a global reference to an object of the declaring class</li> <li>code: set and access a global reference to a subroutine.</li>
</ul> <h3>Template::PackageVar (Global)</h3>
<p>PackageVar methods access a variable in the declaring package. Thus, they have the same effect as Static methods, while keeping their value accessible via the symbol table. See Class::MakeMethods::Template::PackageVar.</p>
<ul> <li>scalar: get and set a global scalar value</li> <li>string: get and set a global string value</li> <li>number: get and set a global number value</li> <li>boolean: get and set a global boolean value</li> <li>array: get and set values in a global array</li> <li>hash: get and set values in a global hash</li>
</ul> <h3>Template::Class (Global)</h3>
<p>Class methods are similar to Static methods, except that each subclass and its instances will access a distinct value. See Class::MakeMethods::Template::Class.</p>
<ul> <li>scalar: get and set a class-specific scalar value</li> <li>string: get and set a class-specific string value</li> <li>number: get and set a class-specific number value</li> <li>boolean: get and set a class-specific boolean value</li> <li>array: get and set values in a class-specific array</li> <li>hash: get and set values in a class-specific hash</li>
</ul> <h3>Template::ClassVar (Global)</h3>
<p>ClassVar methods access a variable in the package on which they are called. Thus, they have the same effect as Class methods, while keeping their value accessible via the symbol table, like PackageVar. See Class::MakeMethods::Template::ClassVar.</p>
<ul> <li>scalar: get and set a class-specific scalar value</li> <li>string: get and set a class-specific string value</li> <li>number: get and set a class-specific number value</li> <li>boolean: get and set a class-specific boolean value</li> <li>array: get and set values in a class-specific array</li> <li>hash: get and set values in a class-specific hash</li>
</ul> <h3>Template::ClassInherit (Global)</h3>
<p>ClassInherit methods are an intermediate point between Static and Class methods; subclasses inherit their superclass's value until they set their own value, after which they become distinct. See Class::MakeMethods::Template::ClassInherit.</p>
<ul> <li>scalar: get and set an inheritable class-specific scalar value</li> <li>string: get and set an inheritable class-specific string value</li> <li>number: get and set an inheritable class-specific number value</li> <li>boolean: get and set an inheritable class-specific boolean value</li> <li>array: get and set values in an inheritable class-specific array</li> <li>hash: get and set values in an inheritable class-specific hash</li>
</ul> <h3>Template::Inheritable (Any)</h3>
<p>Methods for manipulating data which may be overridden per class or instance. Uses external data storage, so it works with objects of any underlying data type. See Class::MakeMethods::Template::Inheritable for details.</p>
<ul> <li>scalar: get and set scalar values for each instance or class</li> <li>string: get and set string values for each instance or class</li> <li>number: get and set numeric values for each instance or class</li> <li>boolean: get and set boolean values for each instance or class</li> <li>hash: get and set values in a hash referred to in each instance</li>
</ul> <h2>SEE ALSO</h2>
<p>See Class::MakeMethods for general information about this distribution.</p>
