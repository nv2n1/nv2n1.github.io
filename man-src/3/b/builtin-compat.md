---
title: "builtin::compat(3)"
name: "builtin-compat"
section: "3"
letter: "b"
url: "/docs/linux/man/3-builtin-compat/"
description: "builtin::compat – Provide builtin functions for older perl versions"
---

<p>builtin::compat – Provide builtin functions for older perl versions</p> <h2>SYNOPSIS</h2>
<pre><code>  use builtin::compat qw(
    true
    false
    is_bool
    inf
    nan
    weaken
    unweaken
    is_weak
    blessed
    refaddr
    reftype
    created_as_string
    created_as_number
    stringify
    ceil
    floor
    trim
    indexed
    load_module
  );</code></pre><h2>DESCRIPTION</h2>
<p>Provides builtin functions for perl versions that do not include the builtin module.</p>
<p>No functions are exported by default.</p>
<p>This module does its best to behave similar to builtin, which creates its exported functions as lexicals. The functions will be created in the currently compiling scope, not the immediate caller of &quot;builtin::compat-&gt;import&quot;. The functions will also be removed at the end of the compilation scope using namespace::clean.</p>
<p>The builtin functions will be used directly when they are available.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>true</dt> 
<dd>See &quot;true&quot; in builtin.</dd> 
<dt>false</dt> 
<dd>See &quot;false&quot; in builtin.</dd> 
<dt>is_bool</dt> 
<dd>See &quot;is_bool&quot; in builtin. <p>Prior to perl 5.36, it was not possible to track boolean values fully accurately. This function will not be perfectly accurate on earlier perl versions.</p> </dd> 
<dt>inf</dt> 
<dd>See &quot;inf&quot; in builtin.</dd> 
<dt>nan</dt> 
<dd>See &quot;nan&quot; in builtin.</dd> 
<dt>weaken</dt> 
<dd>See &quot;weaken&quot; in builtin.</dd> 
<dt>unweaken</dt> 
<dd>See &quot;unweaken&quot; in builtin.</dd> 
<dt>is_weak</dt> 
<dd>See &quot;is_weak&quot; in builtin.</dd> 
<dt>blessed</dt> 
<dd>See &quot;blessed&quot; in builtin.</dd> 
<dt>refaddr</dt> 
<dd>See &quot;refaddr&quot; in builtin.</dd> 
<dt>reftype</dt> 
<dd>See &quot;reftype&quot; in builtin.</dd> 
<dt>created_as_string</dt> 
<dd>See &quot;created_as_string&quot; in builtin. <p>Prior to perl 5.36, it was not possible to check if a scalar value was created as a number or as a string fully accurately. This function will not be entirely accurate before then, but should be as accurate as is possible on these perl versions. In particular, a string like &quot;12345&quot; that has been used as a number will cause &quot;create_as_string&quot; to return false and &quot;created_as_number&quot; to return true.</p> </dd> 
<dt>created_as_number</dt> 
<dd>See &quot;created_as_number&quot; in builtin. <p>Has the same caveats as &quot;created_as_string&quot;.</p> </dd> 
<dt>stringify</dt> 
<dd>See &quot;stringify&quot; in builtin.</dd> 
<dt>ceil</dt> 
<dd>See &quot;ceil&quot; in builtin.</dd> 
<dt>floor</dt> 
<dd>See &quot;floor&quot; in builtin.</dd> 
<dt>trim</dt> 
<dd>See &quot;trim&quot; in builtin.</dd> 
<dt>indexed</dt> 
<dd>See &quot;indexed&quot; in builtin.</dd> 
<dt>load_module</dt> 
<dd>See &quot;load_module&quot; in builtin.</dd>
</dl> <h2>AUTHOR</h2>
<p>haarg - Graham Knop (cpan:HAARG) &lt;haarg@haarg.org&gt;</p> <h2>CONTRIBUTORS</h2>
<p>None so far.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2022 the builtin::compat &quot;AUTHOR&quot; and &quot;CONTRIBUTORS&quot; as listed above.</p> <h2>LICENSE</h2>
<p>This library is free software and may be distributed under the same terms as perl itself. See &lt;https://dev.perl.org/licenses/&gt;.</p>
