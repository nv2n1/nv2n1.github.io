---
title: "XML::Validate::Base(3)"
name: "xml-validate-base"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-validate-base/"
description: "XML::Validate::Base – Abstract base class to be used by XML::Validate modules"
---

<p>XML::Validate::Base – Abstract base class to be used by XML::Validate modules</p> <h2>SYNOPSIS</h2>
<pre><code>  use XML::Validate::Base;
  
  sub new {
    ... override new ...
  }
  
  sub validate {
    ... override validate ...
  }</code></pre><h2>DESCRIPTION</h2>
<p>XML::Validate::Base provides a base class with helpful subs for real XML::Validate modules.</p> <h2>METHODS</h2>
<dl> 
<dt>new(%options)</dt> 
<dd>Constructs a new validator. This method must be overridden.</dd> 
<dt>validate($xml)</dt> 
<dd>Parses and validates $xml. Returns a true value on success, undef on failure. This method must be overridden.</dd> 
<dt>options</dt> 
<dd>An accessor for the options hashref.</dd> 
<dt>set_options($supplied_options,$valid_options)</dt> 
<dd>Sets the options for the validator. $supplied_options and $valid_options are hash refs containing respectively the options supplied to the constructor and the valid options for validator along with their default values. <p>If the supplied options hash ref contains an option not listed in valid options, this sub throws an exception.</p> </dd> 
<dt>last_error</dt> 
<dd>Returns the error from the last validate call. This is a hash ref with the following fields:</dd>
</dl> <ul> <li>message</li> <li>line</li> <li>column</li>
</ul> <p>Note that the error gets cleared at the beginning of each &quot;validate&quot; call.</p> <dl> 
<dt>add_error($error)</dt> 
<dd>Stores $error for retrieval by last_error. $error should be a hash ref.</dd> 
<dt>clear_errors</dt> 
<dd>Clears any errors held by the validator.</dd>
</dl> <h2>VERSION</h2>
<p>$Revision: 1.9 $ on $Date: 2005/09/06 11:05:08 $ by $Author: johna $</p> <h2>AUTHOR</h2>
<p>Colin Robertson &lt;cpan _at_ bbc _dot_ co _dot_ uk&gt;</p> <h2>COPYRIGHT</h2>
<p>(c) BBC 2005. This program is free software; you can redistribute it and/or modify it under the GNU GPL. See the file COPYING in this distribution, or http://www.gnu.org/licenses/gpl.txt</p>
