---
title: "Tie::Scalar(3)"
name: "tie-scalar"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tie-scalar/"
description: "Tie::Scalar, Tie::StdScalar – base class definitions for tied scalars"
---

<p>Tie::Scalar, Tie::StdScalar – base class definitions for tied scalars</p> <h2>SYNOPSIS</h2>
<pre><code>    package NewScalar;
    require Tie::Scalar;
    @ISA = qw(Tie::Scalar);
    sub FETCH { ... }           # Provide a needed method
    sub TIESCALAR { ... }       # Overrides inherited method
    package NewStdScalar;
    require Tie::Scalar;
    @ISA = qw(Tie::StdScalar);
    # All methods provided by default, so define
    # only what needs be overridden
    sub FETCH { ... }
    package main;
    tie $new_scalar, 'NewScalar';
    tie $new_std_scalar, 'NewStdScalar';</code></pre><h2>DESCRIPTION</h2>
<p>This module provides some skeletal methods for scalar-tying classes. See perltie for a list of the functions required in tying a scalar to a package. The basic <b>Tie::Scalar</b> package provides a &quot;new&quot; method, as well as methods &quot;TIESCALAR&quot;, &quot;FETCH&quot; and &quot;STORE&quot;. The <b>Tie::StdScalar</b> package provides all the methods specified in perltie. It inherits from <b>Tie::Scalar</b> and causes scalars tied to it to behave exactly like the built-in scalars, allowing for selective overloading of methods. The &quot;new&quot; method is provided as a means of legacy support for classes that forget to provide their own &quot;TIESCALAR&quot; method.</p>
<p>For developers wishing to write their own tied-scalar classes, the methods are summarized below. The perltie section not only documents these, but has sample code as well:</p>
<dl> 
<dt>TIESCALAR classname, LIST</dt> 
<dd>The method invoked by the command &quot;tie $scalar, classname&quot;. Associates a new scalar instance with the specified class. &quot;LIST&quot; would represent additional arguments (along the lines of AnyDBM_File and compatriots) needed to complete the association.</dd> 
<dt>FETCH this</dt> 
<dd>Retrieve the value of the tied scalar referenced by <i>this</i>.</dd> 
<dt>STORE this, value</dt> 
<dd>Store data <i>value</i> in the tied scalar referenced by <i>this</i>.</dd> 
<dt>DESTROY this</dt> 
<dd>Free the storage associated with the tied scalar referenced by <i>this</i>. This is rarely needed, as Perl manages its memory quite well. But the option exists, should a class wish to perform specific actions upon the destruction of an instance.</dd>
</dl> <h3>Tie::Scalar vs Tie::StdScalar</h3>
<p>&quot;Tie::Scalar&quot; provides all the necessary methods, but one should realize they do not do anything useful. Calling &quot;Tie::Scalar::FETCH&quot; or &quot;Tie::Scalar::STORE&quot; results in a (trappable) croak. And if you inherit from &quot;Tie::Scalar&quot;, you <i>must</i> provide either a &quot;new&quot; or a &quot;TIESCALAR&quot; method.</p>
<p>If you are looking for a class that does everything for you that you don't define yourself, use the &quot;Tie::StdScalar&quot; class, not the &quot;Tie::Scalar&quot; one.</p> <h2>MORE INFORMATION</h2>
<p>The perltie section uses a good example of tying scalars by associating process IDs with priority.</p>
