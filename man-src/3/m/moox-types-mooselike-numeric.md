---
title: "MooX::Types::MooseLike::Numeric(3)"
name: "moox-types-mooselike-numeric"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moox-types-mooselike-numeric/"
description: "MooX::Types::MooseLike::Numeric – Moo types for numbers"
---

<p>MooX::Types::MooseLike::Numeric – Moo types for numbers</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyPackage;
  use Moo;
  use MooX::Types::MooseLike::Numeric qw(PositiveInt);
  has "daily_breathes" =&gt; (
    is  =&gt; 'rw',
    isa =&gt; PositiveInt
  );</code></pre><h2>DESCRIPTION</h2>
<p>A set of numeric types to be used in Moo-based classes. Adapted from MooseX::Types::Common::Numeric</p> <h2>TYPES (subroutines)</h2>
<p>Available types are listed below.</p>
<dl> 
<dt>PositiveNum</dt> 
 
<dt>PositiveOrZeroNum</dt> 
 
<dt>PositiveInt</dt> 
 
<dt>PositiveOrZeroInt</dt> 
 
<dt>NegativeNum</dt> 
 
<dt>NegativeOrZeroNum</dt> 
 
<dt>NegativeInt</dt> 
 
<dt>NegativeOrZeroInt</dt> 
 
<dt>SingleDigit</dt> 

</dl> <h2>SEE ALSO</h2>
<p>MooX::Types::MooseLike - a type builder.</p>
<p>MooX::Types::MooseLike::Base - a set of basic types.</p>
<p>MooX::Types::MooseLike::Email, MooX::Types::MooseLike::DateTime</p> <h2>AUTHOR</h2>
<p>mateu - Mateu X. Hunter (cpan:MATEU) &lt;hunter@missoula.org&gt;</p> <h2>CONTRIBUTORS</h2>
<p>amidos - Dmitry Matrosov (cpan:AMIDOS) &lt;amidos@amidos.ru&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2011-2015 the MooX::Types::MooseLike::Numeric &quot;AUTHOR&quot;</p> <h2>LICENSE</h2>
<p>This library is free software and may be distributed under the same terms as perl itself.</p>
