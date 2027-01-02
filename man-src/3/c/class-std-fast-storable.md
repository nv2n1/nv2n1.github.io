---
title: "Class::Std::Fast::Storable(3)"
name: "class-std-fast-storable"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-std-fast-storable/"
description: "Class::Std::Fast::Storable – Fast Storable InsideOut objects"
---

<p>Class::Std::Fast::Storable – Fast Storable InsideOut objects</p> <h2>VERSION</h2>
<p>This document describes Class::Std::Fast::Storable 0.0.8</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyClass;
    use Class::Std::Fast::Storable;
    1;
    package main;
    use Storable qw(freeze thaw);
    my $thawn = freeze(thaw(MyClass-&gt;new()));</code></pre><h2>DESCRIPTION</h2>
<p>Class::Std::Fast::Storable does the same as Class::Std::Storable does for Class::Std. The API is the same as Class::Std::Storable's, with few exceptions.</p> <h2>SUBROUTINES/METHODS</h2> <h3>STORABLE_freeze</h3>
<p>see method Class::Std::Storable::STORABLE_freeze</p> <h3>STORABLE_thaw</h3>
<p>see method Class::Std::Storable::STORABLE_thaw</p> <h2>DIAGNOSTICS</h2>
<p>see Class::Std</p>
<p>and</p>
<p>see Class::Std::Storable</p>  <h2>DEPENDENCIES</h2>
<ul> <li>version</li> <li>Class::Std</li> <li>Carp</li>
</ul> <h2>INCOMPATIBILITIES</h2>
<p>STORABLE_freeze_pre, STORABLE_freeze_post, STORABLE_thaw_pre and STORABLE_thaw_post must not be implemented as AUTOMETHOD.</p>
<p>see Class::Std and Class::Std::Storable</p> <h2>BUGS AND LIMITATIONS</h2>
<p>see Class::Std and Class::Std::Storable</p> <h2>RCS INFORMATIONS</h2>
<dl> 
<dt>Last changed by</dt> 
<dd>$Author: ac0v $</dd> 
<dt>Id</dt> 
<dd>$Id: Storable.pm 469 2008-05-26 11:26:35Z ac0v $</dd> 
<dt>Revision</dt> 
<dd>$Revision: 469 $</dd> 
<dt>Date</dt> 
<dd>$Date: 2008-05-26 13:26:35 +0200 (Mon, 26 May 2008) $</dd> 
<dt>HeadURL</dt> 
<dd>$HeadURL: file:///var/svn/repos/Hyper/Class-Std-Fast/branches/0.0.8/lib/Class/Std/Fast/Storable.pm $</dd>
</dl> <h2>AUTHOR</h2>
<p>Andreas 'ac0v' Specht &quot;&lt;ACID@cpan.org&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2007, Andreas Specht &quot;&lt;ACID@cpan.org&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
