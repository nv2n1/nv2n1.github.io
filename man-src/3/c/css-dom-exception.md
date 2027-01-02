---
title: "CSS::DOM::Exception(3)"
name: "css-dom-exception"
section: "3"
letter: "c"
url: "/docs/linux/man/3-css-dom-exception/"
description: "CSS::DOM::Exception – The Exception interface for CSS::DOM"
---

<p>CSS::DOM::Exception – The Exception interface for CSS::DOM</p> <h2>SYNOPSIS</h2>
<pre><code>  use CSS::DOM::Exception 'SYNTAX_ERR';
  eval {
          die new CSS::DOM::Exception
                  SYNTAX_ERR,
                  '1 is not a valid property declaration'
  };
  $@ == SYNTAX_ERR; # true
  print $@;    # prints "1 is not a valid property declaration\n";</code></pre><h2>DESCRIPTION</h2>
<p>This module implementations the W3C's DOMException interface. CSS::DOM::Exception objects stringify to the message passed to the constructer and numify to the error number (see below, under 'EXPORTS').</p> <h2>METHODS</h2>
<dl> 
<dt>new CSS::DOM::Exception $type, $message</dt> 
<dd>This class method creates a new exception object. $type is expected to be an integer (you can use the constants listed under 'EXPORTS'). $message is the error message.</dd>
</dl> <h2>EXPORTS</h2>
<p>The following constants are optionally exported. The descriptions are copied from the DOM spec.</p>
<dl> 
<dt>INDEX_SIZE_ERR (1)</dt> 
<dd>If index or size is negative, or greater than the allowed value</dd> 
<dt>DOMSTRING_SIZE_ERR (2)</dt> 
<dd>If the specified range of text does not fit into a DOMString</dd> 
<dt>HIERARCHY_REQUEST_ERR (3)</dt> 
<dd>If any node is inserted somewhere it doesn't belong</dd> 
<dt>WRONG_DOCUMENT_ERR (4)</dt> 
<dd>If a node is used in a different document than the one that created it (that doesn't support it)</dd> 
<dt>INVALID_CHARACTER_ERR (5)</dt> 
<dd>If an invalid character is specified, such as in a name.</dd> 
<dt>NO_DATA_ALLOWED_ERR (6)</dt> 
<dd>If data is specified for a node which does not support data</dd> 
<dt>NO_MODIFICATION_ALLOWED_ERR (7)</dt> 
<dd>If an attempt is made to modify an object where modifications are not allowed</dd> 
<dt>NOT_FOUND_ERR (8)</dt> 
<dd>If an attempt was made to reference a node in a context where it does not exist</dd> 
<dt>NOT_SUPPORTED_ERR (9)</dt> 
<dd>If the implementation does not support the type of object requested</dd> 
<dt>INUSE_ATTRIBUTE_ERR (10)</dt> 
<dd>If an attempt is made to add an attribute that is already inuse elsewhere</dd> 
<dt>INVALID_STATE_ERR (11)</dt> 
<dd>If an attempt is made to use an object that is not, or is no longer, usable</dd> 
<dt>SYNTAX_ERR (12)</dt> 
<dd>If an invalid or illegal string is specified</dd> 
<dt>INVALID_MODIFICATION_ERR (13)</dt> 
<dd>If an attempt is made to modify the type of the underlying object</dd> 
<dt>NAMESPACE_ERR (14)</dt> 
<dd>If an attempt is made to create or change an object in a way which is incorrect with regard to namespaces</dd> 
<dt>INVALID_ACCESS_ERR (15)</dt> 
<dd>If a parameter or an operation is not supported by the underlying object</dd>
</dl> <h2>SEE ALSO</h2>
<p>CSS::DOM, HTML::DOM::Exception</p>
