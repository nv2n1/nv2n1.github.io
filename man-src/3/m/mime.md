---
title: "mime(3)"
name: "mime"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mime/"
description: "mime – Manipulation of MIME body parts"
---

<p>mime – Manipulation of MIME body parts</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require mime ?1.7.2?</p><pre><code>::mime::initialize ?-canonical type/subtype ?-param {key value}...? ?-encoding value? ?-header {key value}...?? (-file name | -string value | -parts {token1 ... tokenN})</code></pre><p>::mime::finalize token ?-subordinates all | dynamic | none?</p><p>::mime::getproperty token ?property | -names?</p><p>::mime::getheader token ?key | -names?</p><p>::mime::setheader token key value ?-mode write | append | delete?</p><p>::mime::getbody token ?-decode? ?-command callback ?-blocksize octets??</p><p>::mime::copymessage token channel</p><p>::mime::buildmessage token</p><p>::mime::parseaddress string</p><p>::mime::parsedatetime (string | -now) property</p><p>::mime::mapencoding encoding_name</p><p>::mime::reversemapencoding charset_type</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>mime</b> library package provides the commands to create and manipulate MIME body parts.</p>
<dl> 
<dt><b>::mime::initialize</b> ?<b>-canonical</b> <i>type/subtype</i> ?<b>-param</b> {<i>key value</i>}...? ?<b>-encoding</b> <i>value</i>? ?<b>-header</b> {<i>key value</i>}...?? (<b>-file</b> <i>name</i> | <b>-string</b> <i>value</i> | <b>-parts</b> {<i>token1</i> ... <i>tokenN</i>})</dt> 
<dd>Creates a MIME part and returns a token representing it.</dd>
</dl> <ul> <li>If the <b>-canonical</b> option is present, then the body is in canonical (raw) form and is found by consulting either the <b>-file</b>, <b>-string</b>, or <b>-parts</b> option. <p>In addition, both the <b>-param</b> and <b>-header</b> options may occur zero or more times to specify <b>Content-Type</b> parameters (e.g., <b>charset</b>) and header keyword/values (e.g., <b>Content-Disposition</b>), respectively.</p> <p>Also, <b>-encoding</b>, if present, specifies the <b>Content-Transfer-Encoding</b> when copying the body.</p> </li> <li>If the <b>-canonical</b> option is not present, then the MIME part contained in either the <b>-file</b> or the <b>-string</b> option is parsed, dynamically generating subordinates as appropriate.</li>
</ul> <dl> 
<dt><b>::mime::finalize</b> <i>token</i> ?<b>-subordinates</b> <b>all</b> | <b>dynamic</b> | <b>none</b>?</dt> 
<dd>Destroys the MIME part represented by <i>token</i>. It returns an empty string. <p>If the <b>-subordinates</b> option is present, it specifies which subordinates should also be destroyed. The default value is <b>dynamic</b>, destroying all subordinates which were created by <b>::mime::initialize</b> together with the containing body part.</p> </dd> 
<dt><b>::mime::getproperty</b> <i>token</i> ?<i>property</i> | <b>-names</b>?</dt> 
<dd>Returns a string or a list of strings containing the properties of a MIME part. If the command is invoked with the name of a specific property, then the corresponding value is returned; instead, if <b>-names</b> is specified, a list of all properties is returned; otherwise, a serialized array of properties and values is returned. <p>The possible properties are:</p> </dd>
</dl> <dl> 
<dt><b>content</b></dt> 
<dd>The type/subtype describing the content</dd> 
<dt><b>encoding</b></dt> 
<dd>The &quot;Content-Transfer-Encoding&quot;</dd> 
<dt><b>params</b></dt> 
<dd>A list of &quot;Content-Type&quot; parameters</dd> 
<dt><b>parts</b></dt> 
<dd>A list of tokens for the part's subordinates. This property is present only if the MIME part has subordinates.</dd> 
<dt><b>size</b></dt> 
<dd>The approximate size of the content (unencoded)</dd>
</dl> <dl> 
<dt><b>::mime::getheader</b> <i>token</i> ?<i>key</i> | <b>-names</b>?</dt> 
<dd>Returns the header of a MIME part as a dictionary with possibly-redundant keys. <p>If <i>key</i> is provided, then a list of values of matching names, without regard to case, is returned.</p> <p>If <b>-names</b> is provided, a list of all keys is returned.</p> </dd> 
<dt><b>::mime::setheader</b> <i>token</i> <i>key value</i> ?<b>-mode</b> <b>write</b> | <b>append</b> | <b>delete</b>?</dt> 
<dd>If <b>append</b> is provided, creates a new header named <i>key</i> with the value of <i>value</i> is added. If <b>write</b> is provided, deletes any existing headers whose names match <i>key</i> and then creates a new header named <i>key</i> with the value of <i>value</i>. If <b>delete</b> is provided any existing header having a name that matches <i>key</i> is deleted. Returns a list of strings containing the previous value associated with the key. <p>The value for <b>-mode</b> is one of:</p> </dd>
</dl> <dl> 
<dt><b>write</b></dt> 
<dd>The <i>key</i>/<i>value</i> is either created or overwritten (the default).</dd> 
<dt><b>append</b></dt> 
<dd>A new <i>value</i> is appended for the <i>key</i> (creating it as necessary).</dd> 
<dt><b>delete</b></dt> 
<dd>All values associated with the key are removed (the <i>value</i> parameter is ignored).</dd>
</dl> <dl> 
<dt><b>::mime::getbody</b> <i>token</i> ?<b>-decode</b>? ?<b>-command</b> <i>callback</i> ?<b>-blocksize</b> <i>octets</i>??</dt> 
<dd>Returns a string containing the body of the leaf MIME part represented by <i>token</i> in canonical form. <p>If the <b>-command</b> option is present, then it is repeatedly invoked with a fragment of the body as this:</p> </dd>
</dl> <pre>  uplevel #0 $callback [list &quot;data&quot; $fragment]
</pre> <p>(The <b>-blocksize</b> option, if present, specifies the maximum size of each fragment passed to the callback.)</p>
<p>When the end of the body is reached, the callback is invoked as:</p> <pre>    uplevel #0 $callback &quot;end&quot;
</pre> <p>Alternatively, if an error occurs, the callback is invoked as:</p> <pre>    uplevel #0 $callback [list &quot;error&quot; reason]
</pre> <p>Regardless, the return value of the final invocation of the callback is propagated upwards by <b>::mime::getbody</b>.</p>
<p>If the <b>-command</b> option is absent, then the return value of <b>::mime::getbody</b> is a string containing the MIME part's entire body.</p>
<p>If the option <b>-decode</b> is absent the return value computed above is returned as is. This means that it will be in the charset specified for the token and not the usual utf-8. If the option <b>-decode</b> is present however the command will use the charset information associated with the token to convert the string from its encoding into utf-8 before returning it.</p>
<dl> 
<dt><b>::mime::copymessage</b> <i>token</i> <i>channel</i></dt> 
<dd>Copies the MIME represented by <i>token</i> part to the specified <i>channel</i>. The command operates synchronously, and uses fileevent to allow asynchronous operations to proceed independently. It returns an empty string.</dd> 
<dt><b>::mime::buildmessage</b> <i>token</i></dt> 
<dd>Returns the MIME part represented by <i>token</i> as a string. It is similar to <b>::mime::copymessage</b>, only it returns the data as a return string instead of writing to a channel.</dd> 
<dt><b>::mime::parseaddress</b> <i>string</i></dt> 
<dd>Takes a string containing one or more 822-style address specifications and returns a list of serialized arrays, one element for each address specified in the argument. If the string contains more than one address they will be separated by commas. <p>Each serialized array contains the properties below. Note that one or more of these properties may be empty.</p> </dd>
</dl> <dl> 
<dt><b>address</b></dt> 
<dd>local@domain</dd> 
<dt><b>comment</b></dt> 
<dd>822-style comment</dd> 
<dt><b>domain</b></dt> 
<dd>the domain part (rhs)</dd> 
<dt><b>error</b></dt> 
<dd>non-empty on a parse error</dd> 
<dt><b>group</b></dt> 
<dd>this address begins a group</dd> 
<dt><b>friendly</b></dt> 
<dd>user-friendly rendering</dd> 
<dt><b>local</b></dt> 
<dd>the local part (lhs)</dd> 
<dt><b>memberP</b></dt> 
<dd>this address belongs to a group</dd> 
<dt><b>phrase</b></dt> 
<dd>the phrase part</dd> 
<dt><b>proper</b></dt> 
<dd>822-style address specification</dd> 
<dt><b>route</b></dt> 
<dd>822-style route specification (obsolete)</dd>
</dl> <dl> 
<dt><b>::mime::parsedatetime</b> (<i>string</i> | <b>-now</b>) <i>property</i></dt> 
<dd>Takes a string containing an 822-style date-time specification and returns the specified property as a serialized array. <p>The list of properties and their ranges are:</p> </dd>
</dl> <dl> 
<dt><b>hour</b></dt> 
<dd>0 .. 23</dd> 
<dt><b>lmonth</b></dt> 
<dd>January, February, ..., December</dd> 
<dt><b>lweekday</b></dt> 
<dd>Sunday, Monday, ... Saturday</dd> 
<dt><b>mday</b></dt> 
<dd>1 .. 31</dd> 
<dt><b>min</b></dt> 
<dd>0 .. 59</dd> 
<dt><b>mon</b></dt> 
<dd>1 .. 12</dd> 
<dt><b>month</b></dt> 
<dd>Jan, Feb, ..., Dec</dd> 
<dt><b>proper</b></dt> 
<dd>822-style date-time specification</dd> 
<dt><b>rclock</b></dt> 
<dd>elapsed seconds between then and now</dd> 
<dt><b>sec</b></dt> 
<dd>0 .. 59</dd> 
<dt><b>wday</b></dt> 
<dd>0 .. 6 (Sun .. Mon)</dd> 
<dt><b>weekday</b></dt> 
<dd>Sun, Mon, ..., Sat</dd> 
<dt><b>yday</b></dt> 
<dd>1 .. 366</dd> 
<dt><b>year</b></dt> 
<dd>1900 ...</dd> 
<dt><b>zone</b></dt> 
<dd>-720 .. 720 (minutes east of GMT)</dd>
</dl> <dl> 
<dt><b>::mime::mapencoding</b> <i>encoding_name</i></dt> 
<dd>Maps tcl encodings onto the proper names for their MIME charset type. This is only done for encodings whose charset types were known. The remaining encodings return &quot;&quot; for now.</dd> 
<dt><b>::mime::reversemapencoding</b> <i>charset_type</i></dt> 
<dd>Maps MIME charset types onto tcl encoding names. Those that are unknown return &quot;&quot;.</dd>
</dl> <h2>KNOWN BUGS</h2>
<dl> 
<dt>Tcllib Bug #447037</dt> 
<dd>This problem affects only people which are using Tcl and Mime on a 64-bit system. The currently recommended fix for this problem is to upgrade to Tcl version 8.4. This version has extended 64 bit support and the bug does not appear anymore. <p>The problem could have been generally solved by requiring the use of Tcl 8.4 for this package. We decided against this solution as it would force a large number of unaffected users to upgrade their Tcl interpreter for no reason.</p> <p>See <i>Ticket 447037</i> [/tktview?name=447037] for additional information.</p> </dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>mime</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>ftp, http, pop3, smtp</p> <h2>KEYWORDS</h2>
<p>email, internet, mail, mime, net, rfc 2045, rfc 2046, rfc 2049, rfc 821, rfc 822, smtp</p> <h2>CATEGORY</h2>
<p>Text processing</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 1999-2000 Marshall T. Rose
</pre>
