---
title: "Class::Gomor(3)"
name: "class-gomor"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-gomor/"
description: "Class::Gomor – another class and object builder"
---

<p>Class::Gomor – another class and object builder</p> <h2>DESCRIPTION</h2>
<p>This module is yet another class builder. This one adds parameter checking in <b>new</b> constructor, that is to check for attributes existence, and definedness.</p>
<p>In order to validate parameters, the module needs to find attributes, and that is the reason for declaring attributes in global variables named <b></b><b>@AS</b><b></b>, <b></b><b>@AA</b><b></b>, <b></b><b>@AO</b><b></b>. They respectively state for Attributes Scalar, Attributes Array and Attributes Other. The last one is used to avoid autocreation of accessors, that is to let you declare your own ones.</p>
<p>Attribute validation is performed by looking at classes hierarchy, by following @ISA tree inheritance.</p>
<p>The loss in speed by validating all attributes is quite negligeable on a decent machine (Pentium IV, 2.4 GHz) with Perl 5.8.x. But if you want to avoid checking, you can do it, see below.</p>
<p>This class is the base class for <b>Class::Gomor::Array</b> and <b>Class::Gomor::Hash</b>, so they will inherite the following methods.</p> <h2>GLOBAL VARIABLES</h2>
<dl> 
<dt><b></b><b>$NoCheck</b><b></b></dt> 
<dd>Import it in your namespace like this: <p>use Class::Gomor qw($NoCheck);</p> <p>If you want to disable <b>cgCheckParams</b> to improve speed once your program is frozen, you can use this variable. Set it to 1 to disable parameter checking.</p> </dd> 
<dt><b></b><b>$Debug</b><b></b></dt> 
<dd>Import it in your namespace like this: <p>use Class::Gomor qw($Debug);</p> <p>This variable is used by the <b>cgDebugPrint</b> method.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt><b>cgCheckParams</b> (hash ref, array ref)</dt> 
<dd>The attribute checking method takes two arguments, the first is user passed attributes (as a hash reference), the second is the list of valid attributes, gathered via <b>cgGetAttributes</b> method (as an array ref). A message is displayed if passed parameters are not valid.</dd> 
<dt><b>cgGetIsaTree</b> (array ref)</dt> 
<dd>A recursive method. You pass a class in an array reference as an argument, and then the @ISA array is browsed, recursively. The array reference passed as an argument is increased with new classes, pushed into it. It returns nothing, result is stored in the array ref.</dd> 
<dt><b>cgGetAttributes</b></dt> 
<dd>This method returns available attributes for caller's object class. It uses <b>cgGetIsaTree</b> to search recursively in class hierarchy. It then returns an array reference with all possible attributes.</dd> 
<dt><b>cgBuildAccessorsScalar</b> (array ref)</dt> 
<dd>Accessor creation method. Takes an array reference containing all scalar attributes to create. Scalar accessors are stored in a global variable names <b></b><b>@AS</b><b></b>. So you call this method at the beginning of your class like that: <p>__PACKAGE__-&gt;cgBuildAccessorsScalar(\@AS);</p> </dd> 
<dt><b>cgBuildAccessorsArray</b> (array ref)</dt> 
<dd>Accessor creation method. Takes an array reference containing all array attributes to create. Array accessors are stored in a global variable names <b></b><b>@AA</b><b></b>. So you call this method at the beginning of your class like that: <p>__PACKAGE__-&gt;cgBuildAccessorsArray(\@AA);</p> </dd> 
<dt><b>cgClone</b> [ (scalar) ]</dt> 
<dd>You can clone one of your objects by calling this method. An optional parameter may be used to create multiple clones. Cloning will occure only on the first level attributes, that is, if you have attributes containing other objects, they will not be cloned.</dd> 
<dt><b>cgFullClone</b> [ (scalar) ]</dt> 
<dd>This method is the same as <b>cgClone</b>, but will clone all attributes recursively, but only if they are subclassed from <b>Class::Gomor</b>. So, objects created with other modules than <b>Class::Gomor::Array</b> or <b>Class::Gomor::Hash</b> will not be cloned. <p>Another thing to note, there is no catch for cycling references (when you link two objects with each others). You have been warned.</p> </dd> 
<dt><b>cgDebugPrint</b> (scalar, scalar)</dt> 
<dd>First argument is a debug level. It is compared with global <b></b><b>$Debug</b><b></b>, and if it is less than it, the second argument (a message string) is displayed. This method exists because I use it, maybe you will not like it.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Class::Gomor::Array, Class::Gomor::Hash</p> <h2>AUTHOR</h2>
<p>Patrice &lt;GomoR&gt; Auffret</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2004-2015, Patrice &lt;GomoR&gt; Auffret</p>
<p>You may distribute this module under the terms of the Artistic license. See LICENSE.Artistic file in the source distribution archive.</p>
