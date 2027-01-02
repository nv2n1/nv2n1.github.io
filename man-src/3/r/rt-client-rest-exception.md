---
title: "RT::Client::REST::Exception(3)"
name: "rt-client-rest-exception"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rt-client-rest-exception/"
description: "RT::Client::REST::Exception – Exceptions thrown by RT::Client::REST"
---

<p>RT::Client::REST::Exception – Exceptions thrown by RT::Client::REST</p> <h2>VERSION</h2>
<p>version 0.73</p> <h2>DESCRIPTION</h2>
<p>These are exceptions that are thrown by various RT::Client::REST methods.</p> <h2>EXCEPTION HIERARCHY</h2>
<dl> 
<dt><b>RT::Client::REST::Exception</b></dt> 
<dd>This exception is virtual -- it is never thrown. It is used to group all the exceptions in this category.</dd>
</dl> <dl> 
<dt><b>RT::Client::REST::OddNumberOfArgumentsException</b></dt> 
<dd>This means that the method you called wants key-value pairs.</dd> 
<dt><b>RT::Client::REST::InvalidObjectTypeException</b></dt> 
<dd>Thrown when you specify an invalid type to show(), edit(), or search() methods.</dd> 
<dt><b>RT::Client::REST::RequiredAttributeUnsetException</b></dt> 
<dd>An operation failed because a required attribute was not set in the object.</dd> 
<dt><b>RT::Client::REST::MalformedRTResponseException</b></dt> 
<dd>RT server sent response that we cannot parse. This may very well mean a bug in this client, so if you get this exception, some debug information mailed to the author would be appreciated.</dd> 
<dt><b>RT::Client::REST::InvalidParameterValueException</b></dt> 
<dd>Invalid value for comments, link types, object IDs, etc.</dd> 
<dt><b>RT::Client::REST::CannotReadAttachmentException</b></dt> 
<dd>Cannot read attachment (thrown from methods &quot;<b>comment()</b>&quot; and &quot;correspond&quot;).</dd> 
<dt><b>RT::Client::REST::RTException</b></dt> 
<dd>This is a virtual exception and is never thrown. It is used to group exceptions thrown because RT server returns an error.</dd>
</dl> <dl> 
<dt><b>RT::Client::REST::ObjectNotFoundException</b></dt> 
<dd>One or more of the specified objects was not found.</dd> 
<dt><b>RT::Client::REST::AuthenticationFailureException</b></dt> 
<dd>Incorrect username or password.</dd> 
<dt><b>RT::Client::REST::UpdateException</b></dt> 
<dd>This is a virtual exception. It is used to group exceptions thrown when RT server returns an error trying to update an object.</dd>
</dl> <dl> 
<dt><b>RT::Client::REST::CouldNotSetAttributeException</b></dt> 
<dd>For one or another reason, attribute could not be updated with the new value.</dd> 
<dt><b>RT::Client::REST::InvalidEmailAddressException</b></dt> 
<dd>Invalid e-mail address specified.</dd> 
<dt><b>RT::Client::REST::AlreadyCurrentValueException</b></dt> 
<dd>The attribute you are trying to update already has this value. I do not know why RT insists on treating this as an exception, but since it does so, so should the client. You can probably safely catch and throw away this exception in your code.</dd> 
<dt><b>RT::Client::REST::ImmutableFieldException</b></dt> 
<dd>Trying to update an immutable field (such as &quot;last_updated&quot;, for example).</dd> 
<dt><b>RT::Client::REST::IllegalValueException</b></dt> 
<dd>Illegal value for attribute was specified.</dd>
</dl> 
<dl> 
<dt><b>RT::Client::REST::UnknownCustomFieldException</b></dt> 
<dd>Unknown custom field was specified in the request.</dd> 
<dt><b>RT::Client::REST::InvalidQueryException</b></dt> 
<dd>Server could not parse the search query.</dd> 
<dt><b>RT::Client::REST::UnauthorizedActionException</b></dt> 
<dd>You are not authorized to perform this action.</dd> 
<dt><b>RT::Client::REST::AlreadyTicketOwnerException</b></dt> 
<dd>The owner you are trying to assign to a ticket is already the owner. This exception is usually thrown by methods take(), &quot;untake&quot;, and &quot;steal&quot;, if the operation is a noop.</dd> 
<dt><b>RT::Client::REST::RequestTimedOutException</b></dt> 
<dd>Request timed out.</dd> 
<dt><b>RT::Client::REST::UnknownRTException</b></dt> 
<dd>Some other RT exception that the driver cannot recognize.</dd>
</dl>   <h2>METHODS</h2>
<dl> 
<dt><b>_get_exception_class</b></dt> 
<dd>Figure out exception class based on content returned by RT.</dd> 
<dt><b>_rt_content_to_exception</b></dt> 
<dd>Translate error string returned by RT server into an exception object ready to be thrown.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Exception::Class, RT::Client::REST.</p> <h2>AUTHOR</h2>
<p>Dean Hamstead &lt;dean@fragfest.com.au&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026, 2020 by Dmitri Tikhonov.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
