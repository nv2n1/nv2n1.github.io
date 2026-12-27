---
title: "org.bluez.obex.PhonebookAccess(5)"
name: "org-bluez-obex-phonebookaccess"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-bluez-obex-phonebookaccess/"
description: "org.bluez.obex.PhonebookAccess – BlueZ D-Bus OBEX PhonebookAccess API documentation"
---

<p>org.bluez.obex.PhonebookAccess - BlueZ D-Bus OBEX PhonebookAccess API documentation</p> <h2>Interface</h2> <dl> 
<dt><b>Service</b></dt> 
<dd>org.bluez.obex</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.obex.PhonebookAccess1</dd> 
<dt><b>Object path</b></dt> 
<dd>[Session object path]</dd>
</dl><h3>Methods</h3> <h3>void Select(string location, string phonebook)</h3>
<p>Selects the phonebook object for other operations.</p>
<p>Should be call before all the other operations.</p>
<p>Possible location values:</p> <dl> 
<dt><b>&quot;int&quot;, &quot;internal&quot; (default)</b></dt> 
<dd>Store in the Internal memory.</dd> 
<dt><b>&quot;sim{#}&quot;</b></dt> 
<dd>Store in the sim number.</dd>
</dl><p>Possible phonebook values:</p> <dl> 
<dt><b>&quot;pb&quot;</b></dt> 
<dd>Store as contact.</dd> 
<dt><b>&quot;ich&quot;</b></dt> 
<dd>Store as incoming call.</dd> 
<dt><b>&quot;och&quot;</b></dt> 
<dd>Store as outgoing call.</dd> 
<dt><b>&quot;mch&quot;</b></dt> 
<dd>Store as missing call.</dd> 
<dt><b>&quot;cch&quot;</b></dt> 
<dd>Store as a combination of incoming, outgoing and missing call.</dd>
</dl><p>&quot;spd&quot;:</p> <p>Store as speed dials entry ( only for &quot;internal&quot; )</p><p>&quot;fav&quot;:</p> <p>Store as favorites entry ( only for &quot;internal&quot; )</p><p>Possible errors:</p> <dl> 
<dt><b>org.bluez.obex.Error.InvalidArguments</b></dt> 
 
<dt><b>org.bluez.obex.Error.Failed</b></dt> 

</dl><h3>object, dict PullAll(string targetfile, dict filters)</h3>
<p>Returns the entire phonebook object from the PSE server in plain string with vcard format, and store it in a local file.</p>
<p>If an empty target file is given, a name will be automatically generated for the temporary file.</p>
<p>The returned path represents the newly created transfer, which should be used to find out if the content has been successfully transferred or if the operation fails.</p>
<p>The properties of this transfer are also returned along with the object path, to avoid a call to GetProperties, see <b>org.bluez.obex.Transfer(5)</b> for the possible list of properties.</p>
<p>Possible filters:</p> <dl> 
<dt><b>string Format</b></dt> 
<dd>Items vcard format. <p>Possible values:</p> </dd>
</dl> <dl> 
<dt><b>&quot;vcard21&quot; (default)</b></dt> 
 
<dt><b>&quot;vcard30&quot;</b></dt> 

</dl>
<dl> 
<dt><b>string Order</b></dt> 
<dd>Items order. <p>Possible values:</p> </dd>
</dl> <dl> 
<dt><b>&quot;&quot;</b></dt> 
 
<dt><b>&quot;indexed&quot;</b></dt> 
 
<dt><b>&quot;alphanumeric&quot;</b></dt> 
 
<dt><b>&quot;phonetic&quot;</b></dt> 

</dl>
<dl> 
<dt><b>uint16 Offset (default 0)</b></dt> 
<dd>Offset of the first item.</dd> 
<dt><b>uint16 MaxCount (default 65535)</b></dt> 
<dd>Maximum number of items.</dd> 
<dt><b>array{string} Fields (default all fields)</b></dt> 
<dd>Item vcard fields. <p>See <b>ListFilterFields()</b> for possible values.</p> </dd> 
<dt><b>array{string} FilterAll</b></dt> 
<dd>Filter items by fields using AND logic, cannot be used together with <b>FilterAny</b>. <p>See <b>ListFilterFields()</b> for possible values.</p> </dd> 
<dt><b>array{string} FilterAny</b></dt> 
<dd>Filter items by fields using OR logic, cannot be used together with <b>FilterAll</b>. <p>See <b>ListFilterFields()</b> for possible values.</p> </dd> 
<dt><b>bool ResetNewMissedCalls</b></dt> 
<dd>Reset new the missed calls items, shall only be used for folders mch and cch.</dd>
</dl><p>Possible errors:</p> <dl> 
<dt><b>org.bluez.obex.Error.InvalidArguments</b></dt> 
 
<dt><b>org.bluez.obex.Forbidden</b></dt> 

</dl><h3>array{string vcard, string name} List(dict filters)</h3>
<p>Returns array of vcard-listing data where every entry consists of a pair of strings containing the vcard handle and the contact name.</p>
<p>For example:</p> <dl> 
<dt><b>&quot;1.vcf&quot;</b></dt> 
<dd>&quot;John&quot;</dd>
</dl><p>Possible filters:</p> <dl> 
<dt><b>string Order</b></dt> 
<dd>Contact order. <p>Possible values:</p> </dd>
</dl> <dl> 
<dt><b>&quot;&quot;</b></dt> 
 
<dt><b>&quot;indexed&quot;</b></dt> 
 
<dt><b>&quot;alphanumeric&quot;</b></dt> 
 
<dt><b>&quot;phonetic&quot;</b></dt> 

</dl>
<dl> 
<dt><b>uint16 Offset</b></dt> 
<dd>Start offset.</dd> 
<dt><b>uint16 MaxCount</b></dt> 
<dd>Maximum number of contacts.</dd>
</dl><p>Possible errors:</p> <dl> 
<dt><b>org.bluez.obex.Error.InvalidArguments</b></dt> 
 
<dt><b>org.bluez.obex.Forbidden</b></dt> 

</dl><h3>object, dict Pull(string vcard, string targetfile, dict filters)</h3>
<p>Retrieves the vcard in the current phonebook object and store it in a local file.</p>
<p>If an empty target file is given, a name will be automatically generated for the temporary file.</p>
<p>The returned path represents the newly created transfer, which should be used to find out if the content has been successfully transferred or if the operation fails.</p>
<p>The properties of this transfer are also returned along with the object path, to avoid a call to GetProperties, see <b>org.bluez.obex.Transfer(5)</b> for the possible list of properties.</p>
<p>Possible filters:</p> <dl> 
<dt><b>string Format</b></dt> 
<dd>Contact data format. <p>Possible values:</p> </dd>
</dl> <dl> 
<dt><b>&quot;&quot;</b></dt> 
 
<dt><b>&quot;vcard21&quot;</b></dt> 
 
<dt><b>&quot;vcard30&quot;</b></dt> 

</dl>
<dl> 
<dt><b>array{string} Fields</b></dt> 
<dd>See <b>ListFilterFields()</b> for possible values.</dd>
</dl><p>Possible errors:</p> <dl> 
<dt><b>org.bluez.obex.Error.InvalidArguments</b></dt> 
 
<dt><b>org.bluez.obex.Error.Forbidden</b></dt> 
 
<dt><b>org.bluez.obex.Error.Failed</b></dt> 

</dl><h3>array{string vcard, string name} Search(string field, string value, dict filters)</h3>
<p>Searches for entries matching the given condition and return an array of vcard-listing data where every entry consists of a pair of strings containing the vcard handle and the contact name.</p>
<p>Possible field values:</p> <dl> 
<dt><b>&quot;name&quot; (default)</b></dt> 
<dd>Search by name.</dd> 
<dt><b>&quot;number&quot;</b></dt> 
<dd>Search by number.</dd> 
<dt><b>&quot;sound&quot;</b></dt> 
<dd>Search by sound.</dd>
</dl>
<p>value: the string value to search for</p>
<p>Possible filters:</p> <dl> 
<dt><b>string Order</b></dt> 
<dd>Contact order. <p>Possible values:</p> </dd>
</dl> <dl> 
<dt><b>&quot;&quot;</b></dt> 
 
<dt><b>&quot;indexed&quot;</b></dt> 
 
<dt><b>&quot;alphanumeric&quot;</b></dt> 
 
<dt><b>&quot;phonetic&quot;</b></dt> 

</dl>
<dl> 
<dt><b>uint16 Offset</b></dt> 
<dd>Start offset.</dd> 
<dt><b>uint16 MaxCount</b></dt> 
<dd>Maximum number of contacts.</dd>
</dl><p>Possible errors:</p> <dl> 
<dt><b>org.bluez.obex.Error.InvalidArguments</b></dt> 
 
<dt><b>org.bluez.obex.Error.Forbidden</b></dt> 
 
<dt><b>org.bluez.obex.Error.Failed</b></dt> 

</dl><h3>uint16 GetSize()</h3>
<p>Returns the number of entries in the selected phonebook object that are actually used (i.e. indexes that correspond to non-NULL entries).</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.obex.Error.Forbidden</b></dt> 
 
<dt><b>org.bluez.obex.Error.Failed</b></dt> 

</dl><h3>void UpdateVersion()</h3>
<p>Attempts to update PrimaryCounter and SecondaryCounter.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.obex.Error.NotSupported</b></dt> 
 
<dt><b>org.bluez.obex.Error.Forbidden</b></dt> 
 
<dt><b>org.bluez.obex.Error.Failed</b></dt> 

</dl><h3>array{string} ListFilterFields()</h3>
<p>Returns all Available fields that can be used in Fields filter.</p>
<p>Possible return:</p> <dl> 
<dt><b>&quot;VERSION&quot;</b></dt> 
 
<dt><b>&quot;FN&quot;</b></dt> 
 
<dt><b>&quot;N&quot;</b></dt> 
 
<dt><b>&quot;PHOTO&quot;</b></dt> 
 
<dt><b>&quot;BDAY&quot;</b></dt> 
 
<dt><b>&quot;ADR&quot;</b></dt> 
 
<dt><b>&quot;LABEL&quot;</b></dt> 
 
<dt><b>&quot;TEL&quot;</b></dt> 
 
<dt><b>&quot;EMAIL&quot;</b></dt> 
 
<dt><b>&quot;MAILER&quot;</b></dt> 
 
<dt><b>&quot;TZ&quot;</b></dt> 
 
<dt><b>&quot;GEO&quot;</b></dt> 
 
<dt><b>&quot;TITLE&quot;</b></dt> 
 
<dt><b>&quot;ROLE&quot;</b></dt> 
 
<dt><b>&quot;LOGO&quot;</b></dt> 
 
<dt><b>&quot;AGENT&quot;</b></dt> 
 
<dt><b>&quot;ORG&quot;</b></dt> 
 
<dt><b>&quot;NOTE&quot;</b></dt> 
 
<dt><b>&quot;REV&quot;</b></dt> 
 
<dt><b>&quot;SOUND&quot;</b></dt> 
 
<dt><b>&quot;URL&quot;</b></dt> 
 
<dt><b>&quot;UID&quot;</b></dt> 
 
<dt><b>&quot;KEY&quot;</b></dt> 
 
<dt><b>&quot;NICKNAME&quot;</b></dt> 
 
<dt><b>&quot;CATEGORIES&quot;</b></dt> 
 
<dt><b>&quot;PROID&quot;</b></dt> 
 
<dt><b>&quot;CLASS&quot;</b></dt> 
 
<dt><b>&quot;SORT-STRING&quot;</b></dt> 
 
<dt><b>&quot;X-IRMC-CALL-DATETIME&quot;</b></dt> 
 
<dt><b>&quot;X-BT-SPEEDDIALKEY&quot;</b></dt> 
 
<dt><b>&quot;X-BT-UCI&quot;</b></dt> 
 
<dt><b>&quot;X-BT-UID&quot;</b></dt> 
 
<dt><b>&quot;BIT-{#}&quot;</b></dt> 

</dl><p>Possible errors: None</p> <h3>Properties</h3> <h3>string Folder [readonly]</h3>
<p>Current folder.</p> <h3>string DatabaseIdentifier [readonly, optional]</h3>
<p>128 bits persistent database identifier.</p>
<p>Possible values:</p> <p>32-character hexadecimal such as A1A2A3A4B1B2C1C2D1D2E1E2E3E4E5E6</p><h3>string PrimaryCounter [readonly, optional]</h3>
<p>128 bits primary version counter.</p>
<p>Possible values:</p> <p>32-character hexadecimal such as A1A2A3A4B1B2C1C2D1D2E1E2E3E4E5E6</p><h3>string SecondaryCounter [readonly, optional]</h3>
<p>128 bits secondary version counter.</p>
<p>Possible values:</p> <p>32-character hexadecimal such as A1A2A3A4B1B2C1C2D1D2E1E2E3E4E5E6</p><h3>bool FixedImageSize [readonly, optional]</h3>
<p>Indicate support for fixed image size.</p>
<p>Possible values:</p> <p>True if image is JPEG 300x300 pixels otherwise False.</p>
