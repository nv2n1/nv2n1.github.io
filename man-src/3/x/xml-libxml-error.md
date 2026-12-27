---
title: "XML::LibXML::Error(3)"
name: "xml-libxml-error"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-libxml-error/"
description: "XML::LibXML::Error – Structured Errors"
---

<p>XML::LibXML::Error – Structured Errors</p> <h2>SYNOPSIS</h2>
<pre><code>  eval { ... };
          if (ref($@)) {
            # handle a structured error (XML::LibXML::Error object)
          } elsif ($@) {
            # error, but not an XML::LibXML::Error object
          } else {
            # no error
          }
  $XML::LibXML::Error::WARNINGS=1;
  $message = $@-&gt;as_string();
  print $@-&gt;dump();
  $error_domain = $@-&gt;domain();
  $error_code = $@-&gt;code();
  $error_message = $@-&gt;message();
  $error_level = $@-&gt;level();
  $filename = $@-&gt;file();
  $line = $@-&gt;line();
  $nodename = $@-&gt;nodename();
  $error_str1 = $@-&gt;str1();
  $error_str2 = $@-&gt;str2();
  $error_str3 = $@-&gt;str3();
  $error_num1 = $@-&gt;num1();
  $error_num2 = $@-&gt;num2();
  $string = $@-&gt;context();
  $offset = $@-&gt;column();
  $previous_error = $@-&gt;_prev();</code></pre><h2>DESCRIPTION</h2>
<p>The XML::LibXML::Error class is a tiny frontend to <i>libxml2</i>'s structured error support. If XML::LibXML is compiled with structured error support, all errors reported by libxml2 are transformed to XML::LibXML::Error objects. These objects automatically serialize to the corresponding error messages when printed or used in a string operation, but as objects, can also be used to get a detailed and structured information about the error that occurred.</p>
<p>Unlike most other XML::LibXML objects, XML::LibXML::Error doesn't wrap an underlying <i>libxml2</i> structure directly, but rather transforms it to a blessed Perl hash reference containing the individual fields of the structured error information as hash key-value pairs. Individual items (fields) of a structured error can either be obtained directly as $@-&gt;{field}, or using autoloaded methods such as $@-&gt;<b>field()</b> (where field is the field name). XML::LibXML::Error objects have the following fields: domain, code, level, file, line, nodename, message, str1, str2, str3, num1, num2, and _prev (some of them may be undefined).</p>
<dl> 
<dt>$XML::LibXML::Error::WARNINGS</dt> 
<dd> <pre>  $XML::LibXML::Error::WARNINGS=1;
    </pre> <p>Traditionally, XML::LibXML was suppressing parser warnings by setting libxml2's global variable xmlGetWarningsDefaultValue to 0. Since 1.70 we do not change libxml2's global variables anymore; for backward compatibility, XML::LibXML suppresses warnings. This variable can be set to 1 to enable reporting of these warnings via Perl &quot;warn&quot; and to 2 to report hem via &quot;die&quot;.</p> </dd> 
<dt>as_string</dt> 
<dd> <pre>  $message = $@-&gt;as_string();
    </pre> <p>This function serializes an XML::LibXML::Error object to a string containing the full error message close to the message produced by <i>libxml2</i> default error handlers and tools like xmllint. This method is also used to overload &quot;&quot; operator on XML::LibXML::Error, so it is automatically called whenever XML::LibXML::Error object is treated as a string (e.g. in print $@).</p> </dd> 
<dt>dump</dt> 
<dd> <pre>  print $@-&gt;dump();
    </pre> <p>This function serializes an XML::LibXML::Error to a string displaying all fields of the error structure individually on separate lines of the form 'name' =&gt; 'value'.</p> </dd> 
<dt>domain</dt> 
<dd> <pre>  $error_domain = $@-&gt;domain();
    </pre> <p>Returns string containing information about what part of the library raised the error. Can be one of: &quot;parser&quot;, &quot;tree&quot;, &quot;namespace&quot;, &quot;validity&quot;, &quot;HTML parser&quot;, &quot;memory&quot;, &quot;output&quot;, &quot;I/O&quot;, &quot;ftp&quot;, &quot;http&quot;, &quot;XInclude&quot;, &quot;XPath&quot;, &quot;xpointer&quot;, &quot;regexp&quot;, &quot;Schemas datatype&quot;, &quot;Schemas parser&quot;, &quot;Schemas validity&quot;, &quot;Relax-NG parser&quot;, &quot;Relax-NG validity&quot;, &quot;Catalog&quot;, &quot;C14N&quot;, &quot;XSLT&quot;, &quot;validity&quot;.</p> </dd> 
<dt>code</dt> 
<dd> <pre>  $error_code = $@-&gt;code();
    </pre> <p>Returns the actual libxml2 error code. The XML::LibXML::ErrNo module defines constants for individual error codes. Currently libxml2 uses over 480 different error codes.</p> </dd> 
<dt>message</dt> 
<dd> <pre>  $error_message = $@-&gt;message();
    </pre> <p>Returns a human-readable informative error message.</p> </dd> 
<dt>level</dt> 
<dd> <pre>  $error_level = $@-&gt;level();
    </pre> <p>Returns an integer value describing how consequent is the error. XML::LibXML::Error defines the following constants:</p> </dd>
</dl> <ul> <li>XML_ERR_NONE = 0</li> <li>XML_ERR_WARNING = 1 : A simple warning.</li> <li>XML_ERR_ERROR = 2 : A recoverable error.</li> <li>XML_ERR_FATAL = 3 : A fatal error.</li>
</ul> 
<dl> 
<dt>file</dt> 
<dd> <pre>  $filename = $@-&gt;file();
    </pre> <p>Returns the filename of the file being processed while the error occurred.</p> </dd> 
<dt>line</dt> 
<dd> <pre>  $line = $@-&gt;line();
    </pre> <p>The line number, if available.</p> </dd> 
<dt>nodename</dt> 
<dd> <pre>  $nodename = $@-&gt;nodename();
    </pre> <p>Name of the node where error occurred, if available. When this field is non-empty, libxml2 actually returned a physical pointer to the specified node. Due to memory management issues, it is very difficult to implement a way to expose the pointer to the Perl level as a XML::LibXML::Node. For this reason, XML::LibXML::Error currently only exposes the name the node.</p> </dd> 
<dt>str1</dt> 
<dd> <pre>  $error_str1 = $@-&gt;str1();
    </pre> <p>Error specific. Extra string information.</p> </dd> 
<dt>str2</dt> 
<dd> <pre>  $error_str2 = $@-&gt;str2();
    </pre> <p>Error specific. Extra string information.</p> </dd> 
<dt>str3</dt> 
<dd> <pre>  $error_str3 = $@-&gt;str3();
    </pre> <p>Error specific. Extra string information.</p> </dd> 
<dt>num1</dt> 
<dd> <pre>  $error_num1 = $@-&gt;num1();
    </pre> <p>Error specific. Extra numeric information.</p> </dd> 
<dt>num2</dt> 
<dd> <pre>  $error_num2 = $@-&gt;num2();
    </pre> <p>In recent libxml2 versions, this value contains a column number of the error or 0 if N/A.</p> </dd> 
<dt>context</dt> 
<dd> <pre>  $string = $@-&gt;context();
    </pre> <p>For parsing errors, this field contains about 80 characters of the XML near the place where the error occurred. The field &quot;$@-&gt;column()&quot; contains the corresponding offset. Where N/A, the field is undefined.</p> </dd> 
<dt>column</dt> 
<dd> <pre>  $offset = $@-&gt;column();
    </pre> <p>See &quot;$@-&gt;column()&quot; above.</p> </dd> 
<dt>_prev</dt> 
<dd> <pre>  $previous_error = $@-&gt;_prev();
    </pre> <p>This field can possibly hold a reference to another XML::LibXML::Error object representing an error which occurred just before this error.</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>Matt Sergeant, Christian Glahn, Petr Pajas</p> <h2>VERSION</h2>
<p>2.0207</p> <h2>COPYRIGHT</h2>
<p>2001-2007, AxKit.com Ltd.</p>
<p>2002-2006, Christian Glahn.</p>
<p>2006-2009, Petr Pajas.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
