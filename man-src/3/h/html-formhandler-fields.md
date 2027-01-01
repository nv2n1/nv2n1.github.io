---
title: "HTML::FormHandler::Fields(3)"
name: "html-formhandler-fields"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-fields/"
description: "HTML::FormHandler::Fields – internal role for form and compound fields"
---

<p>HTML::FormHandler::Fields – internal role for form and compound fields</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>SYNOPSIS</h2>
<p>A role to implement field attributes, accessors, etc. To be applied to HTML::FormHandler and HTML::FormHandler::Field::Compound.</p><h3>fields</h3><p>The field definitions as built from the field_list and the 'has_field' declarations. This provides clear_fields, add_field, remove_last_field, num_fields, has_fields, and set_field_at methods.</p><h3>field( $full_name )</h3><p>Return the field object with the full_name passed. Will return undef if the field is not found, or will die if passed a second parameter.</p><h3>field_index</h3><pre><code>Convenience function for use with 'set_field_at'. Pass in 'name' of field (not full_name)</code></pre><h3>sorted_fields</h3><p>Calls fields and returns them in sorted order by their "order" value. Non-sorted fields are retrieved with 'fields'.</p><h3>clear methods</h3><pre><code>  clear_data
  clear_fields
  clear_error_fields</code></pre><h3>Dump information</h3><pre><code>   dump - turn verbose flag on to get this output
   dump_validated - shorter version</code></pre><h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
