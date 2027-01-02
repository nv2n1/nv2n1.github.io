---
title: "RT::Client::REST::Forms(3)"
name: "rt-client-rest-forms"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rt-client-rest-forms/"
description: "RT::Client::REST::Forms – This package provides functions from RT::Interface::REST, because we don't want to depend on rt being installed. Derived from rt 3.4.5."
---

<p>RT::Client::REST::Forms – This package provides functions from RT::Interface::REST, because we don't want to depend on rt being installed. Derived from rt 3.4.5.</p> <h2>VERSION</h2>
<p>version 0.73</p> <h3>METHODS</h3>
<dl> 
<dt>expand_list</dt> 
<dd>Expands a list, splitting on commas and stuff.</dd> 
<dt>form_parse</dt> 
<dd>Returns a reference to an array of parsed forms.</dd> 
<dt>form_compose</dt> 
<dd>Returns text representing a set of forms.</dd> 
<dt>vpush</dt> 
<dd>Add a value to a (possibly multi-valued) hash key.</dd> 
<dt>vsplit</dt> 
<dd>&quot;Normalize&quot; a hash key that's known to be multi-valued.</dd>
</dl>
<p>1;</p> <h2>AUTHOR</h2>
<p>Dean Hamstead &lt;dean@fragfest.com.au&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026, 2020 by Dmitri Tikhonov.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
