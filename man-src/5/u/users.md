---
title: "users(5)"
name: "users"
section: "5"
letter: "u"
url: "/docs/linux/man/5-users/"
description: "users – user authorization file for the FreeRADIUS server"
---

<p>users – user authorization file for the FreeRADIUS server</p> <h2>DESCRIPTION</h2>
<p>The <b>users</b> files reside in the files module configuration directory, by default <b>/etc/freeradius/3.0/mods-config/files/</b>. It contains a series of configuration directives which are used by the <i>files</i> module to decide how to authorize and authenticate each user request.</p>
<p>Every line starting with a hash sign ('<b>#</b>') is treated as comment and ignored.</p>
<p>Each entry of the file begins with a username, followed by a (possibly empty) list of check items, all on one line. The next line begins with a tab, and a (possibly empty) list of reply items. Each item in the check or reply item list is an attribute of the form <b>name =</b> <b>value</b>. Multiple items may be placed on one line, in which case they must be separated by commas. The reply items may be specified over multiple lines, in which case each line must end with a comma, and the last line of the reply items must not end with a comma.</p>
<p>The check items are a list of attributes used to match the incoming request. If the username matches, AND all of the check items match the incoming request, then the reply items are added to the list of attributes which will be used in the reply to that request. This process is repeated for all of the entries in the users file.</p>
<p>If the incoming request matches NO entry, then the request is rejected.</p>
 <h2>CAVEATS</h2>
<p>The special keyword <b>DEFAULT</b> matches any usernames.</p>
<p>The entries are processed in order, from the top of the <b>users</b> file, on down. If an entry contains the special item <b>Fall-Through =</b> <b>No</b> as a reply attribute, then the processing of the file stops, and no more entries are matched. Any reply item list without any <b>Fall-Through</b> attribute is treated as though it included a <b>Fall-Through = No</b> attribute.</p>
<p>If an entry contains the special item <b>Fall-Through = Yes</b> as a reply attribute, then the processing proceeds to the next entry in order.</p>
<p>Care should be taken when using <b>Fall-Through</b>. The server should be tested in debugging mode with a number of test requests, in order to verify that the configured entries behave as expected.</p>
<p>The special attribute <b>Auth-Type</b> is used to identify the authentication type to be used for that user. See the <b>dictionary</b> file for a list of permitted values for the <b>Auth-Type</b> attribute.</p>
<p>Once the <b>users</b> file has been processed, the request is authenticated, using the method given by <b>Auth-Type</b>.</p>
 <h2>OPERATORS</h2>
<p>Additional operators other than <b>=</b> may be used for the attributes in either the check item, or reply item list. The following is a list of operators, and their meaning.</p>

<dl> 
<dt><b>Attribute = Value</b></dt> 
<dd>Not allowed as a check item for RADIUS protocol attributes. It is allowed for server configuration attributes (Auth-Type, etc), and sets the value of on attribute, only if there is no other item of the same attribute. <br/> As a reply item, it means &quot;add the item to the reply list, but only if there is no other item of the same attribute.&quot;  </dd> 
<dt><b>Attribute := Value</b></dt> 
<dd>Always matches as a check item, and replaces in the configuration items any attribute of the same name. If no attribute of that name appears in the request, then this attribute is added. <br/> As a reply item, it has an identical meaning, but for the reply items, instead of the request items.  </dd> 
<dt><b>Attribute == Value</b></dt> 
<dd>As a check item, it matches if the named attribute is present in the request, AND has the given value. <br/> Not allowed as a reply item.  </dd> 
<dt><b>Attribute += Value</b></dt> 
<dd>Always matches as a check item, and adds the current attribute with value to the tail of the list of configuration items. <br/> As a reply item, it has an identical meaning, but the attribute is added to the tail of the reply items list.  </dd> 
<dt><b>Attribute ^= Value</b></dt> 
<dd>Always matches as a check item, and adds the current attribute with value to the head of the list of configuration items. <br/> As a reply item, it has an identical meaning, but the attribute is added to the head of the reply items list.  </dd> 
<dt><b>Attribute != Value</b></dt> 
<dd>As a check item, matches if the given attribute is in the request, AND does not have the given value. <br/> Not allowed as a reply item.  </dd> 
<dt><b>Attribute &gt; Value</b></dt> 
<dd>As a check item, it matches if the request contains an attribute with a value greater than the one given. <br/> Not allowed as a reply item.  </dd> 
<dt><b>Attribute &gt;= Value</b></dt> 
<dd>As a check item, it matches if the request contains an attribute with a value greater than, or equal to the one given. <br/> Not allowed as a reply item.  </dd> 
<dt><b>Attribute &lt; Value</b></dt> 
<dd>As a check item, it matches if the request contains an attribute with a value less than the one given. <br/> Not allowed as a reply item.  </dd> 
<dt><b>Attribute &lt;= Value</b></dt> 
<dd>As a check item, it matches if the request contains an attribute with a value less than, or equal to the one given. <br/> Not allowed as a reply item.  </dd> 
<dt><b>Attribute =* Value</b></dt> 
<dd>As a check item, it matches if the request contains the named attribute, no matter what the value is. <br/> Not allowed as a reply item.  </dd> 
<dt><b>Attribute !* Value</b></dt> 
<dd>As a check item, it matches if the request does not contain the named attribute, no matter what the value is. <br/> Not allowed as a reply item.  </dd>
</dl> <h2>EXAMPLES</h2> <pre>bob	Cleartext-Password := &quot;hello&quot;
</pre> 
<p>Requests containing the User-Name attribute, with value &quot;bob&quot;, will be authenticated using the &quot;known good&quot; password &quot;hello&quot;. There are no reply items, so the reply will be empty.</p>
 <pre>DEFAULT Service-Type == Framed-User, Framed-Protocol == PPP
	Service-Type = Framed-User,
	Framed-Protocol = PPP,
	Fall-Through = Yes
</pre> 
<p>If the request packet contains the attributes Service-Type and Framed-Protocol, with the given values, then include those attributes in the reply.</p><p>That is, give the user what they ask for. This entry also shows how to specify multiple reply items.</p> <p>See the <b>users</b> file supplied with the server for more examples and comments.</p>
 <h2>HINTS</h2>
<p>Run the server in debugging mode (<b>-X</b>), and use the <b>radclient</b> program to send it test packets which you think will match specific entries. The server will print out which entries were matched for that request, so you can verify your expectations. This should be the FIRST thing you do if you suspect problems with the file.</p>
<p>Care should be taken when writing entries for the <b>users</b> file. It is easy to misconfigure the server so that requests are accepted when you wish to reject them. The entries should be ordered, and the Fall-Through item should be used ONLY where it is required.</p>
<p>Entries rejecting certain requests should go at the top of the file, and should not have a Fall-Through item in their reply items. Entries for specific users, who do not have a Fall-Through item, should come next. Any DEFAULT entries should usually come last, except as fall-through entries that set reply attributes.</p>
 <h2>FILES</h2>
<p>/etc/freeradius/3.0/mods-config/files/</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-radclient/">radclient</a></b>(1), <b><a href="/docs/linux/man/8-radiusd/">radiusd</a></b>(8), <b><a href="/docs/linux/man/5-dictionary/">dictionary</a></b>(5),</p>
 <h2>AUTHOR</h2>
<p>The FreeRADIUS team.</p>
