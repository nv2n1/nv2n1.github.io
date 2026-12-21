---
title: "LWP::MemberMixin(3)"
name: "lwp-membermixin"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lwp-membermixin/"
description: "LWP::MemberMixin – Member access mixin class"
---

<p>LWP::MemberMixin – Member access mixin class</p> <h2>SYNOPSIS</h2>
<pre><code> package Foo;
 use parent qw(LWP::MemberMixin);</code></pre><h2>DESCRIPTION</h2>
<p>A mixin class to get methods that provide easy access to member variables in the %$self. Ideally there should be better Perl language support for this.</p> <h2>METHODS</h2>
<p>There is only one method provided:</p> <h3>_elem</h3>
<pre>    _elem($elem [, $val])
</pre>
<p>Internal method to get/set the value of member variable $elem. If $val is present it is used as the new value for the member variable. If it is not present the current value is not touched. In both cases the previous value of the member variable is returned.</p>
