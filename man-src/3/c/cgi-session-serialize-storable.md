---
title: "CGI::Session::Serialize::storable(3)"
name: "cgi-session-serialize-storable"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-session-serialize-storable/"
description: "CGI::Session::Serialize::storable – Serializer for CGI::Session"
---

<p>CGI::Session::Serialize::storable – Serializer for CGI::Session</p> <h2>DESCRIPTION</h2>
<p>This library can be used by CGI::Session to serialize session data. Uses Storable.</p> <h2>METHODS</h2>
<dl> 
<dt>freeze($class, \%hash)</dt> 
<dd>Receives two arguments. First is the class name, the second is the data to be serialized. Should return serialized string on success, undef on failure. Error message should be set using &quot;set_error()|CGI::Session::ErrorHandler/&quot;set_error()&quot;&quot;</dd> 
<dt>thaw($class, $string)</dt> 
<dd>Receives two arguments. First is the class name, second is the <i>frozen</i> data string. Should return thawed data structure on success, undef on failure. Error message should be set using &quot;set_error()|CGI::Session::ErrorHandler/&quot;set_error()&quot;&quot;</dd>
</dl> <h2>LICENSING</h2>
<p>For support and licensing see CGI::Session</p>
