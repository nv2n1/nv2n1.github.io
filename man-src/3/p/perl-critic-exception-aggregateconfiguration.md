---
title: "Perl::Critic::Exception::AggregateConfiguration(3)"
name: "perl-critic-exception-aggregateconfiguration"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-exception-aggregateconfiguration/"
description: "Perl::Critic::Exception::AggregateConfiguration – A collection of a set of problems found in the configuration and/or command-line options."
---

<p>Perl::Critic::Exception::AggregateConfiguration – A collection of a set of problems found in the configuration and/or command-line options.</p> <h2>DESCRIPTION</h2>
<p>A set of configuration settings can have multiple problems. This is an object for collecting all the problems found so that the user can see them in one run.</p> <h2>INTERFACE SUPPORT</h2>
<p>This is considered to be a public class. Any changes to its interface will go through a deprecation cycle.</p> <h2>METHODS</h2>
<dl> 
<dt>add_exception( $exception )</dt> 
<dd>Accumulate the parameter with rest of the exceptions.</dd> 
<dt>add_exceptions_from( $aggregate )</dt> 
<dd>Accumulate the exceptions from another instance of this class.</dd> 
<dt>exceptions()</dt> 
<dd>Returns a reference to an array of the collected exceptions.</dd> 
<dt>add_exception_or_rethrow( $eval_error )</dt> 
<dd>If the parameter is an instance of Perl::Critic::Exception::Configuration or Perl::Critic::Exception::AggregateConfiguration, add it. Otherwise, &quot;die&quot; with the parameter, if it is a reference, or &quot;confess&quot; with it. If the parameter is false, simply returns.</dd> 
<dt>has_exceptions()</dt> 
<dd>Answer whether any configuration problems have been found.</dd> 
<dt>full_message()</dt> 
<dd>Concatenate the exception messages. See &quot;full_message&quot; in Exception::Class.</dd>
</dl> <h2>AUTHOR</h2>
<p>Elliot Shank &lt;perl@galumph.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007-2023 Elliot Shank</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
