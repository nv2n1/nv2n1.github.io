---
title: "Tie::Array(3)"
name: "tie-array"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tie-array/"
description: "Tie::Array – base class for tied arrays"
---

<p>Tie::Array – base class for tied arrays</p> <h2>SYNOPSIS</h2>
<pre><code>    package Tie::NewArray;
    use Tie::Array;
    @ISA = ('Tie::Array');
    # mandatory methods
    sub TIEARRAY { ... }
    sub FETCH { ... }
    sub FETCHSIZE { ... }
    sub STORE { ... }       # mandatory if elements writeable
    sub STORESIZE { ... }   # mandatory if elements can be added/deleted
    sub EXISTS { ... }      # mandatory if exists() expected to work
    sub DELETE { ... }      # mandatory if delete() expected to work
    # optional methods - for efficiency
    sub CLEAR { ... }
    sub PUSH { ... }
    sub POP { ... }
    sub SHIFT { ... }
    sub UNSHIFT { ... }
    sub SPLICE { ... }
    sub EXTEND { ... }
    sub DESTROY { ... }
    package Tie::NewStdArray;
    use Tie::Array;
    @ISA = ('Tie::StdArray');
    # all methods provided by default
    package main;
    $object = tie @somearray,'Tie::NewArray';
    $object = tie @somearray,'Tie::StdArray';
    $object = tie @somearray,'Tie::NewStdArray';</code></pre><h2>DESCRIPTION</h2>
<p>This module provides methods for array-tying classes. See perltie for a list of the functions required in order to tie an array to a package. The basic <b>Tie::Array</b> package provides stub &quot;DESTROY&quot;, and &quot;EXTEND&quot; methods that do nothing, stub &quot;DELETE&quot; and &quot;EXISTS&quot; methods that <b>croak()</b> if the <b>delete()</b> or <b>exists()</b> builtins are ever called on the tied array, and implementations of &quot;PUSH&quot;, &quot;POP&quot;, &quot;SHIFT&quot;, &quot;UNSHIFT&quot;, &quot;SPLICE&quot; and &quot;CLEAR&quot; in terms of basic &quot;FETCH&quot;, &quot;STORE&quot;, &quot;FETCHSIZE&quot;, &quot;STORESIZE&quot;.</p>
<p>The <b>Tie::StdArray</b> package provides efficient methods required for tied arrays which are implemented as blessed references to an &quot;inner&quot; perl array. It inherits from <b>Tie::Array</b>, and should cause tied arrays to behave exactly like standard arrays, allowing for selective overloading of methods.</p>
<p>For developers wishing to write their own tied arrays, the required methods are briefly defined below. See the perltie section for more detailed descriptive, as well as example code:</p>
<dl> 
<dt>TIEARRAY classname, LIST</dt> 
<dd>The class method is invoked by the command &quot;tie @array, classname&quot;. Associates an array instance with the specified class. &quot;LIST&quot; would represent additional arguments (along the lines of AnyDBM_File and compatriots) needed to complete the association. The method should return an object of a class which provides the methods below.</dd> 
<dt>STORE this, index, value</dt> 
<dd>Store datum <i>value</i> into <i>index</i> for the tied array associated with object <i>this</i>. If this makes the array larger then class's mapping of &quot;undef&quot; should be returned for new positions.</dd> 
<dt>FETCH this, index</dt> 
<dd>Retrieve the datum in <i>index</i> for the tied array associated with object <i>this</i>.</dd> 
<dt>FETCHSIZE this</dt> 
<dd>Returns the total number of items in the tied array associated with object <i>this</i>. (Equivalent to scalar(@array)).</dd> 
<dt>STORESIZE this, count</dt> 
<dd>Sets the total number of items in the tied array associated with object <i>this</i> to be <i>count</i>. If this makes the array larger then class's mapping of &quot;undef&quot; should be returned for new positions. If the array becomes smaller then entries beyond count should be deleted.</dd> 
<dt>EXTEND this, count</dt> 
<dd>Informative call that array is likely to grow to have <i>count</i> entries. Can be used to optimize allocation. This method need do nothing.</dd> 
<dt>EXISTS this, key</dt> 
<dd>Verify that the element at index <i>key</i> exists in the tied array <i>this</i>. <p>The <b>Tie::Array</b> implementation is a stub that simply croaks.</p> </dd> 
<dt>DELETE this, key</dt> 
<dd>Delete the element at index <i>key</i> from the tied array <i>this</i>. <p>The <b>Tie::Array</b> implementation is a stub that simply croaks.</p> </dd> 
<dt>CLEAR this</dt> 
<dd>Clear (remove, delete, ...) all values from the tied array associated with object <i>this</i>.</dd> 
<dt>DESTROY this</dt> 
<dd>Normal object destructor method.</dd> 
<dt>PUSH this, LIST</dt> 
<dd>Append elements of LIST to the array.</dd> 
<dt>POP this</dt> 
<dd>Remove last element of the array and return it.</dd> 
<dt>SHIFT this</dt> 
<dd>Remove the first element of the array (shifting other elements down) and return it.</dd> 
<dt>UNSHIFT this, LIST</dt> 
<dd>Insert LIST elements at the beginning of the array, moving existing elements up to make room.</dd> 
<dt>SPLICE this, offset, length, LIST</dt> 
<dd>Perform the equivalent of &quot;splice&quot; on the array. <p><i>offset</i> is optional and defaults to zero, negative values count back from the end of the array.</p> <p><i>length</i> is optional and defaults to rest of the array.</p> <p><i>LIST</i> may be empty.</p> <p>Returns a list of the original <i>length</i> elements at <i>offset</i>.</p> </dd>
</dl> <h2>CAVEATS</h2>
<p>There is no support at present for tied @ISA. There is a potential conflict between magic entries needed to notice setting of @ISA, and those needed to implement 'tie'.</p> <h2>AUTHOR</h2>
<p>Nick Ing-Simmons &lt;nik@tiuk.ti.com&gt;</p>
