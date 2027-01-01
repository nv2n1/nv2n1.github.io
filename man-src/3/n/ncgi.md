---
title: "ncgi(3)"
name: "ncgi"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ncgi/"
description: "ncgi – Procedures to manipulate CGI values."
---

<p>ncgi – Procedures to manipulate CGI values.</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require ncgi ?1.4.6?</p><p>::ncgi::cookie cookie</p><p>::ncgi::decode str</p><p>::ncgi::empty name</p><p>::ncgi::exists name</p><p>::ncgi::encode string</p><p>::ncgi::header ?type? args</p><p>::ncgi::import cginame ?tclname?</p><p>::ncgi::importAll args</p><p>::ncgi::importFile cmd cginame ?filename?</p><p>::ncgi::input ?fakeinput? ?fakecookie?</p><p>::ncgi::multipart type query</p><p>::ncgi::nvlist</p><p>::ncgi::names</p><p>::ncgi::parse</p><p>::ncgi::parseMimeValue value</p><p>::ncgi::query</p><p>::ncgi::redirect url</p><p>::ncgi::reset query type</p><p>::ncgi::setCookie args</p><p>::ncgi::setDefaultValue key defvalue</p><p>::ncgi::setDefaultValueList key defvaluelist</p><p>::ncgi::setValue key value</p><p>::ncgi::setValueList key valuelist</p><p>::ncgi::type</p><p>::ncgi::urlStub ?url?</p><p>::ncgi::value key ?default?</p><p>::ncgi::valueList key ?default?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>ncgi</b> package provides commands that manipulate CGI values. These are values that come from Web forms and are processed either by CGI scripts or web pages with embedded Tcl code. Use the <b>ncgi</b> package to query these values, set and get cookies, and encode and decode www-url-encoded values.</p>
<p>In the simplest case, a CGI script first calls <b>::ncgi::parse</b> and then calls <b>::ncgi::value</b> to get different form values. If a CGI value is repeated, you should use <b>::ncgi::valueList</b> to get back the complete list of values.</p>
<p>An alternative to <b>::ncgi::parse</b> is <b>::ncgi::input</b>, which has semantics similar to Don Libes' <b>cgi_input</b> procedure. <b>::ncgi::input</b> restricts repeated CGI values to have names that end with &quot;List&quot;. In this case, <b>::ncgi::value</b> will return the complete list of values, and <b>::ncgi::input</b> will raise errors if it find repeated form elements without the right name.</p>
<p>The <b>::ncgi::reset</b> procedure can be used in test suites and Web servers to initialize the source of the CGI values. Otherwise the values are read in from the CGI environment.</p>
<p>The complete set of procedures is described below.</p>
<dl> 
<dt><b>::ncgi::cookie</b> <i>cookie</i></dt> 
<dd>Return a list of values for <i>cookie</i>, if any. It is possible that more than one cookie with the same name can be present, so this procedure returns a list.</dd> 
<dt><b>::ncgi::decode</b> <i>str</i></dt> 
<dd>Decode strings in www-url-encoding, which represents special characters with a %xx sequence, where xx is the character code in hex.</dd> 
<dt><b>::ncgi::empty</b> <i>name</i></dt> 
<dd>Returns 1 if the CGI variable <i>name</i> is not present or has the empty string as its value.</dd> 
<dt><b>::ncgi::exists</b> <i>name</i></dt> 
<dd>The return value is a boolean. It returns <b>0</b> if the CGI variable <i>name</i> is not present, and <b>1</b> otherwise.</dd> 
<dt><b>::ncgi::encode</b> <i>string</i></dt> 
<dd>Encode <i>string</i> into www-url-encoded format.</dd> 
<dt><b>::ncgi::header</b> ?<i>type</i>? <i>args</i></dt> 
<dd>Output the CGI header to standard output. This emits a Content-Type: header and additional headers based on <i>args</i>, which is a list of header names and header values. The <i>type</i> defaults to &quot;text/html&quot;.</dd> 
<dt><b>::ncgi::import</b> <i>cginame</i> ?<i>tclname</i>?</dt> 
<dd>This creates a variable in the current scope with the value of the CGI variable <i>cginame</i>. The name of the variable is <i>tclname</i>, or <i>cginame</i> if <i>tclname</i> is empty (default).</dd> 
<dt><b>::ncgi::importAll</b> <i>args</i></dt> 
<dd>This imports several CGI variables as Tcl variables. If <i>args</i> is empty, then every CGI value is imported. Otherwise each CGI variable listed in <i>args</i> is imported.</dd> 
<dt><b>::ncgi::importFile</b> <i>cmd</i> <i>cginame</i> ?<i>filename</i>?</dt> 
<dd>This provides information about an uploaded file from a form input field of type <b>file</b> with name <i>cginame</i>. <i>cmd</i> can be one of <b>-server</b> <b>-client</b>, <b>-type</b> or <b>-data</b>.</dd>
</dl> <dl> 
<dt><b>-client</b> <i>cginame</i></dt> 
<dd>returns the filename as sent by the client.</dd> 
<dt><b>-type</b> <i>cginame</i></dt> 
<dd>returns the mime type of the uploaded file.</dd> 
<dt><b>-data</b> <i>cginame</i></dt> 
<dd>returns the contents of the file.</dd> 
<dt><b>-server</b> <i>cginame</i> <i>filename</i></dt> 
<dd>writes the file contents to a local temporary file (or <i>filename</i> if supplied) and returns the name of the file. The caller is responsible for deleting this file after use.</dd>
</dl> <dl> 
<dt><b>::ncgi::input</b> ?<i>fakeinput</i>? ?<i>fakecookie</i>?</dt> 
<dd>This reads and decodes the CGI values from the environment. It restricts repeated form values to have a trailing &quot;List&quot; in their name. The CGI values are obtained later with the <b>::ncgi::value</b> procedure.</dd> 
<dt><b>::ncgi::multipart</b> <i>type query</i></dt> 
<dd>This procedure parses a multipart/form-data <i>query</i>. This is used by <b>::ncgi::nvlist</b> and not normally called directly. It returns an alternating list of names and structured values. Each structure value is in turn a list of two elements. The first element is meta-data from the multipart/form-data structure. The second element is the form value. If you use <b>::ncgi::value</b> you just get the form value. If you use <b>::ncgi::valueList</b> you get the structured value with meta data and the value. <p>The <i>type</i> is the whole Content-Type, including the parameters like <i>boundary</i>. This returns a list of names and values that describe the multipart data. The values are a nested list structure that has some descriptive information first, and the actual form value second. The descriptive information is list of header names and values that describe the content.</p> </dd> 
<dt><b>::ncgi::nvlist</b></dt> 
<dd>This returns all the query data as a name, value list. In the case of multipart/form-data, the values are structured as described in <b>::ncgi::multipart</b>.</dd> 
<dt><b>::ncgi::names</b></dt> 
<dd>This returns all names found in the query data, as a list. <b>::ncgi::multipart</b>.</dd> 
<dt><b>::ncgi::parse</b></dt> 
<dd>This reads and decodes the CGI values from the environment. The CGI values are obtained later with the <b>::ncgi::value</b> procedure. IF a CGI value is repeated, then you should use <b>::ncgi::valueList</b> to get the complete list of values.</dd> 
<dt><b>::ncgi::parseMimeValue</b> <i>value</i></dt> 
<dd>This decodes the Content-Type and other MIME headers that have the form of &quot;primary value; param=val; p2=v2&quot; It returns a list, where the first element is the primary value, and the second element is a list of parameter names and values.</dd> 
<dt><b>::ncgi::query</b></dt> 
<dd>This returns the raw query data.</dd> 
<dt><b>::ncgi::redirect</b> <i>url</i></dt> 
<dd>Generate a response that causes a 302 redirect by the Web server. The <i>url</i> is the new URL that is the target of the redirect. The URL will be qualified with the current server and current directory, if necessary, to convert it into a full URL.</dd> 
<dt><b>::ncgi::reset</b> <i>query type</i></dt> 
<dd>Set the query data and Content-Type for the current CGI session. This is used by the test suite and by Web servers to initialize the ncgi module so it does not try to read standard input or use environment variables to get its data. If neither <i>query</i> or <i>type</i> are specified, then the <b>ncgi</b> module will look in the standard CGI environment for its data.</dd> 
<dt><b>::ncgi::setCookie</b> <i>args</i></dt> 
<dd>Set a cookie value that will be returned as part of the reply. This must be done before <b>::ncgi::header</b> or <b>::ncgi::redirect</b> is called in order for the cookie to be returned properly. The <i>args</i> are a set of flags and values:</dd>
</dl> <dl> 
<dt><b>-name</b> <i>name</i></dt> 
 
<dt><b>-value</b> <i>value</i></dt> 
 
<dt><b>-expires</b> <i>date</i></dt> 
 
<dt><b>-path</b> <i>path restriction</i></dt> 
 
<dt><b>-domain</b> <i>domain restriction</i></dt> 

</dl> <dl> 
<dt><b>::ncgi::setDefaultValue</b> <i>key defvalue</i></dt> 
<dd>Set a CGI value if it does not already exists. This affects future calls to <b>::ncgi::value</b> (but not future calls to <b>::ncgi::nvlist</b>). If the CGI value already is present, then this procedure has no side effects.</dd> 
<dt><b>::ncgi::setDefaultValueList</b> <i>key defvaluelist</i></dt> 
<dd>Like <b>::ncgi::setDefaultValue</b> except that the value already has list structure to represent multiple checkboxes or a multi-selection.</dd> 
<dt><b>::ncgi::setValue</b> <i>key value</i></dt> 
<dd>Set a CGI value, overriding whatever was present in the CGI environment already. This affects future calls to <b>::ncgi::value</b> (but not future calls to <b>::ncgi::nvlist</b>).</dd> 
<dt><b>::ncgi::setValueList</b> <i>key valuelist</i></dt> 
<dd>Like <b>::ncgi::setValue</b> except that the value already has list structure to represent multiple checkboxes or a multi-selection.</dd> 
<dt><b>::ncgi::type</b></dt> 
<dd>Returns the Content-Type of the current CGI values.</dd> 
<dt><b>::ncgi::urlStub</b> ?<i>url</i>?</dt> 
<dd>Returns the current URL, but without the protocol, server, and port. If <i>url</i> is specified, then it defines the URL for the current session. That value will be returned by future calls to <b>::ncgi::urlStub</b></dd> 
<dt><b>::ncgi::value</b> <i>key</i> ?<i>default</i>?</dt> 
<dd>Return the CGI value identified by <i>key</i>. If the CGI value is not present, then the <i>default</i> value is returned instead. This value defaults to the empty string. <p>If the form value <i>key</i> is repeated, then there are two cases: if <b>::ncgi::parse</b> was called, then <b>::ncgi::value</b> only returns the first value associated with <i>key</i>. If <b>::ncgi::input</b> was called, then <b>::ncgi::value</b> returns a Tcl list value and <i>key</i> must end in &quot;List&quot; (e.g., &quot;skuList&quot;). In the case of multipart/form-data, this procedure just returns the value of the form element. If you want the meta-data associated with each form value, then use <b>::ncgi::valueList</b>.</p> </dd> 
<dt><b>::ncgi::valueList</b> <i>key</i> ?<i>default</i>?</dt> 
<dd>Like <b>::ncgi::value</b>, but this always returns a list of values (even if there is only one value). In the case of multipart/form-data, this procedure returns a list of two elements. The first element is meta-data in the form of a parameter, value list. The second element is the form value.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Uploading a file</p> <pre>HTML:
&lt;html&gt;
&lt;form action=&quot;/cgi-bin/upload.cgi&quot; method=&quot;POST&quot; enctype=&quot;multipart/form-data&quot;&gt;
Path: &lt;input type=&quot;file&quot; name=&quot;filedata&quot;&gt;&lt;br&gt;
Name: &lt;input type=&quot;text&quot; name=&quot;filedesc&quot;&gt;&lt;br&gt;
&lt;input type=&quot;submit&quot;&gt;
&lt;/form&gt;
&lt;/html&gt;
TCL: upload.cgi
#!/usr/local/bin/tclsh
::ncgi::parse
set filedata [::ncgi::value filedata]
set filedesc [::ncgi::value filedesc]
puts &quot;&lt;html&gt; File uploaded at &lt;a href=\&quot;/images/$filedesc\&quot;&gt;$filedesc&lt;/a&gt; &lt;/html&gt;&quot;
set filename /www/images/$filedesc
set fh [open $filename w]
puts -nonewline $fh $filedata
close $fh
</pre> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>ncgi</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>html</p> <h2>KEYWORDS</h2>
<p>CGI, cookie, form, html</p> <h2>CATEGORY</h2>
<p>CGI programming</p>
