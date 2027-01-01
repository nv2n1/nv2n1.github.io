---
title: "HTML::FormHandler::Field::Checkbox(3)"
name: "html-formhandler-field-checkbox"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-field-checkbox/"
description: "HTML::FormHandler::Field::Checkbox – a checkbox field type"
---

<p>HTML::FormHandler::Field::Checkbox – a checkbox field type</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>DESCRIPTION</h2>
<p>This field is very similar to the Boolean Widget except that this field allows other positive values besides 1. Since unselected checkboxes do not return a parameter, fields with Checkbox type will always be set to the 'input_without_param' default if they do not appear in the form.</p> <h3>widget</h3>
<p>checkbox</p> <h3>checkbox_value</h3>
<p>In order to create the HTML for a checkbox, there must be a 'value=&quot;xx&quot;'. This value is specified with the 'checkbox_value' attribute, which defaults to 1.</p> <h3>input_without_param</h3>
<p>If the checkbox is not checked, it will be set to the value of this attribute (the unchecked value). Default = 0. Because unchecked checkboxes do not return anything in the HTTP parameters, the absence of a checkbox key in the parameters hash forces this field to this value. This means that Checkbox fields, unlike other fields, will not be ignored if there is no input. If a particular checkbox should not be processed for a particular form, you must set 'inactive' to 1 instead.</p>
<p>Note that a checkbox is only 'checked' when the 'checkbox_value' is provided. The 'value' for a non-checked checkbox is only really useful for creating form values such as are stored in a database.</p> <h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
