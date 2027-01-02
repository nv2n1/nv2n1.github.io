---
title: "Validation::Class::Directives(3)"
name: "validation-class-directives"
section: "3"
letter: "v"
url: "/docs/linux/man/3-validation-class-directives/"
description: "Validation::Class::Directives – Validation::Class Core Directives Registry"
---

<p>Validation::Class::Directives – Validation::Class Core Directives Registry</p> <h2>VERSION</h2>
<p>version 7.900059</p> <h2>DESCRIPTION</h2>
<p>Validation::Class::Directives provides a collection of installed Validation::Class directives. This class inherits from Validation::Class::Mapping. Please look at Validation::Class::Directive for information of developing your own directives.</p> <h2>RATIONALE</h2>
<p>The following is a list of core directives that get installed automatically with Validation::Class and can be used to jump-start your data validation initiative. <b>Please Note!</b> The purpose of the core directives is merely to provide a reasonable layer of protection against bad/malformed data, the validators are not very sophisticated and were created using a minimal level of strictness (e.g. the email and hostname directives do not perform a hostname lookup nor does the email directive conform to the RFC specification).</p>
<p>Various applications have varied levels of strictness regarding various types of input (e.g. a hospital API may require a more sophisticated SSN validation than that of a department of education API; likewise; an email service API may require a more sophisticated email validation than that of a file sharing API). Validation::Class does not attempt to provide validators for all levels of strictness and the core directives exist to support typical use-cases with a minimal level of strictness.</p> <h3>alias</h3>
<p>The alias directive is provided by Validation::Class::Directive::Alias and handles parameter aliases.</p> <h3>between</h3>
<p>The between directive is provided by Validation::Class::Directive::Between and handles numeric range validation.</p> <h3>city</h3>
<p>The city directive is provided by Validation::Class::Directive::City and handles city/area validation for cities in the USA.</p> <h3>creditcard</h3>
<p>The creditcard directive is provided by Validation::Class::Directive::Creditcard and handles validation for american express, bankcard, diners card, discover card, electron, enroute, jcb, maestro, mastercard, solo, switch, visa and voyager credit cards.</p> <h3>date</h3>
<p>The date directive is provided by Validation::Class::Directive::Date and handles validation of simple date formats.</p> <h3>decimal</h3>
<p>The decimal directive is provided by Validation::Class::Directive::Decimal and handles validation of floating point integers.</p> <h3>default</h3>
<p>The default directive is provided by Validation::Class::Directive::Default and hold the value which should be used if no parameter is supplied.</p> <h3>depends_on</h3>
<p>The depends_on directive is provided by Validation::Class::Directive::DependsOn and validates the existence of dependent parameters.</p> <h3>email</h3>
<p>The email directive is provided by Validation::Class::Directive::Email and checks the validity of email address specified by the associated parameters within reason. Please note, the email directive does not perform a host lookup nor does it conform to the RFC specification.</p> <h3>error</h3>
<p>The error directive is provided by Validation::Class::Directive::Error and holds the error message that will supersede any other error messages that attempt to register errors at the field-level for the associated field.</p> <h3>errors</h3>
<p>The errors directive is provided by Validation::Class::Directive::Errors and is a container (object) which holds error message registered at the field-level for the associated field.</p> <h3>filtering</h3>
<p>The filtering directive is provided by Validation::Class::Directive::Filtering and specifies whether filtering and sanitation should occur as a pre-process or post-process.</p> <h3>filters</h3>
<p>The filters directive is provided by Validation::Class::Directive::Filters and specifies which filter should be executed on the associated field.</p> <h3>hostname</h3>
<p>The hostname directive is provided by Validation::Class::Directive::Hostname and handles validatation of server hostnames.</p> <h3>label</h3>
<p>The label directive is provided by Validation::Class::Directive::Label and holds a user-friendly string (name) representing the associated field.</p> <h3>length</h3>
<p>The length directive is provided by Validation::Class::Directive::Length and validates the exact length of the associated parameters.</p> <h3>matches</h3>
<p>The matches directive is provided by Validation::Class::Directive::Matches and validates whether the value of the dependent parameters matches that of the associated field.</p> <h3>max_alpha</h3>
<p>The max_alpha directive is provided by Validation::Class::Directive::MaxAlpha and validates the length of alphabetic characters in the associated parameters.</p> <h3>max_digits</h3>
<p>The max_digits directive is provided by Validation::Class::Directive::MaxDigits and validates the length of numeric characters in the associated parameters.</p> <h3>max_length</h3>
<p>The max_length directive is provided by Validation::Class::Directive::MaxLength and validates the length of all characters in the associated parameters.</p> <h3>max_sum</h3>
<p>The max_sum directive is provided by Validation::Class::Directive::MaxSum and validates the numeric value of the associated parameters.</p> <h3>max_symbols</h3>
<p>The max_symbols directive is provided by Validation::Class::Directive::MaxSymbols and validates the length of non-alphanumeric characters in the associated parameters.</p> <h3>messages</h3>
<p>The messages directive is provided by Validation::Class::Directive::Messages and is a container (object) which holds error message which will supersede the default error messages of the associated directives.</p> <h3>min_alpha</h3>
<p>The min_alpha directive is provided by Validation::Class::Directive::MinAlpha and validates the length of alphabetic characters in the associated parameters.</p> <h3>min_digits</h3>
<p>The min_digits directive is provided by Validation::Class::Directive::MinDigits and validates the length of numeric characters in the associated parameters.</p> <h3>min_length</h3>
<p>The min_length directive is provided by Validation::Class::Directive::MinLength and validates the length of all characters in the associated parameters.</p> <h3>min_sum</h3>
<p>The min_sum directive is provided by Validation::Class::Directive::MinSum and validates the numeric value of the associated parameters.</p> <h3>min_symbols</h3>
<p>The min_symbols directive is provided by Validation::Class::Directive::MinSymbols and validates the length of non-alphanumeric characters in the associated parameters.</p> <h3>mixin</h3>
<p>The mixin directive is provided by Validation::Class::Directive::Mixin and determines what directive templates will be merged with the associated field.</p> <h3>mixin_field</h3>
<p>The mixin_field directive is provided by Validation::Class::Directive::MixinField and determines what fields will be used as templates and merged with the associated field.</p> <h3>multiples</h3>
<p>The multiples directive is provided by Validation::Class::Directive::Multiples and validates whether the associated parameters may contain a multi-value (an array of strings).</p> <h3>name</h3>
<p>The name directive is provided by Validation::Class::Directive::Name and merely holds the name of the associated field. This value is populated automatically.</p> <h3>options</h3>
<p>The options directive is provided by Validation::Class::Directive::Options and holds an enumerated list of values to be validated against the associated parameters.</p> <h3>pattern</h3>
<p>The pattern directive is provided by Validation::Class::Directive::Pattern and handles validation of simple patterns and complex regular expressions.</p> <h3>readonly</h3>
<p>The readonly directive is provided by Validation::Class::Directive::Readonly and determines whether the associated parameters should be ignored.</p> <h3>required</h3>
<p>The required directive is provided by Validation::Class::Directive::Required and handles validation of supply and demand.</p> <h3>ssn</h3>
<p>The ssn directive is provided by Validation::Class::Directive::SSN and handles validation of social security numbers in the USA.</p> <h3>state</h3>
<p>The state directive is provided by Validation::Class::Directive::State and handles state validation for states in the USA.</p> <h3>telephone</h3>
<p>The telephone directive is provided by Validation::Class::Directive::Telephone and handles telephone number validation for the USA and North America.</p> <h3>time</h3>
<p>The time directive is provided by Validation::Class::Directive::Time and handles validation for standard time formats.</p> <h3>toggle</h3>
<p>The toggle directive is provided by Validation::Class::Directive::Toggle and used internally to handle validation of per-validation-event requirements.</p> <h3>uuid</h3>
<p>The uuid directive is provided by Validation::Class::Directive::UUID and handles validation of Globally/Universally Unique Identifiers.</p> <h3>validation</h3>
<p>The validation directive is provided by Validation::Class::Directive::Validation and used to execute user-defined validation routines.</p> <h3>value</h3>
<p>The value directive is provided by Validation::Class::Directive::value and hold the absolute value of the associated field.</p> <h3>zipcode</h3>
<p>The zipcode directive is provided by Validation::Class::Directive::Zipcode and handles postal-code validation for areas in the USA and North America.</p> <h2>AUTHOR</h2>
<p>Al Newkirk &lt;anewkirk@ana.io&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Al Newkirk.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
