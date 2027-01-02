---
title: "CGI::Session::Serialize::default(3)"
name: "cgi-session-serialize-default"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-session-serialize-default/"
description: "CGI::Session::Serialize::default – Default CGI::Session serializer"
---

<p>CGI::Session::Serialize::default – Default CGI::Session serializer</p> <h2>DESCRIPTION</h2>
<p>This library is used by CGI::Session driver to serialize session data before storing it in disk.</p>
<p>All the methods are called as class methods.</p> <h2>METHODS</h2>
<dl> 
<dt>freeze($class, \%hash)</dt> 
<dd>Receives two arguments. First is the class name, the second is the data to be serialized. Should return serialized string on success, undef on failure. Error message should be set using &quot;set_error()|CGI::Session::ErrorHandler/&quot;set_error()&quot;&quot;</dd> 
<dt>thaw($class, $string)</dt> 
<dd>Received two arguments. First is the class name, second is the <i>frozen</i> data string. Should return thawed data structure on success, undef on failure. Error message should be set using &quot;set_error()|CGI::Session::ErrorHandler/&quot;set_error()&quot;&quot;</dd>
</dl> <h2>LICENSING</h2>
<p>For support and licensing see CGI::Session</p>
