---
title: "HTML::FormHandler::Types(3)"
name: "html-formhandler-types"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-types/"
description: "HTML::FormHandler::Types – Moose type constraints"
---

<p>HTML::FormHandler::Types – Moose type constraints</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>SYNOPSIS</h2>
<p>These types are provided by MooseX::Types. These types must not be quoted when they are used:</p><pre><code>  has 'posint' =&gt; ( is =&gt; 'rw', isa =&gt; PositiveInt);
  has_field 'email' =&gt; ( apply =&gt; [ Email ] );</code></pre><p>Types declared using Moose::Util::TypeConstraints, on the other hand, must be quoted:</p><pre><code>  has_field 'text_both' =&gt; ( apply =&gt; [ PositiveInt, 'GreaterThan10' ] );</code></pre><p>To import these types into your forms, you must either specify (':all') or list the types you want to use:</p><pre><code>   use HTML::FormHandler::Types (':all');</code></pre><p>or:</p><pre><code>   use HTML::FormHandler::Types ('Email', 'PositiveInt');</code></pre><h2>DESCRIPTION</h2>
<p>It would be possible to import the MooseX types (Common, etc), but for now we'll just re-implement them here in order to be able to change the messages and keep control of what types we provide.</p>
<p>From MooseX::Types::Common:</p>

<pre>  'PositiveNum', 'PositiveInt', 'NegativeNum', 'NegativeInt', 'SingleDigit',
  'SimpleStr', 'NonEmptySimpleStr', 'Password', 'StrongPassword', 'NonEmptyStr',
</pre> <h2>Type Constraints</h2>
<p>These types check the value and issue an error message.</p>
<dl> 
<dt>Email</dt> 
<dd>Uses Email::Valid</dd> 
<dt>State</dt> 
<dd>Checks that the state is in a list of two uppercase letters.</dd> 
<dt>Zip</dt> 
 
<dt>IPAddress</dt> 
<dd>Must be a valid IPv4 address.</dd> 
<dt>NoSpaces</dt> 
<dd>No spaces in string allowed.</dd> 
<dt>WordChars</dt> 
<dd>Must be made up of letters, digits, and underscores.</dd> 
<dt>NotAllDigits</dt> 
<dd>Might be useful for passwords.</dd> 
<dt>Printable</dt> 
<dd>Must not contain non-printable characters.</dd> 
<dt>SingleWord</dt> 
<dd>Contains a single word.</dd>
</dl> <h3>Type Coercions</h3>
<p>These types will transform the value without an error message;</p>
<dl> 
<dt>Collapse</dt> 
<dd>Replaces multiple spaces with a single space</dd> 
<dt>Upper</dt> 
<dd>Makes the string all upper case</dd> 
<dt>Lower</dt> 
<dd>Makes the string all lower case</dd> 
<dt>Trim</dt> 
<dd>Trims the string of starting and ending spaces</dd>
</dl> <h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
