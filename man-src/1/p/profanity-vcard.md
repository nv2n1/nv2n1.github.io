---
title: "profanity-vcard(1)"
name: "profanity-vcard"
section: "1"
letter: "p"
url: "/docs/linux/man/1-profanity-vcard/"
description: "/vcard – the Profanity /vcard command."
---

<p>/vcard – the Profanity /vcard command.</p>
 <h2>DESCRIPTION</h2>
<p>Read your vCard or a user's vCard, get a user's avatar via their vCard, or modify your vCard. If no arguments are given, your vCard will be displayed in a new window, or an existing vCard window.</p>
 <h2>SYNOPSIS</h2>
<p>/vcard get [&lt;nick|contact&gt;]</p><p>/vcard photo open &lt;nick|contact&gt; [&lt;index&gt;]</p><p>/vcard photo save &lt;nick|contact&gt; [output &lt;filepath&gt;] [index &lt;index&gt;]</p><p>/vcard set fullname &lt;fullname&gt;</p><p>/vcard set name family &lt;family&gt;</p><p>/vcard set name given &lt;given&gt;</p><p>/vcard set name middle &lt;middle&gt;</p><p>/vcard set name prefix &lt;prefix&gt;</p><p>/vcard set name suffix &lt;suffix&gt;</p><p>/vcard set &lt;index&gt; [&lt;value&gt;]</p><p>/vcard set &lt;index&gt; pobox &lt;value&gt;</p><p>/vcard set &lt;index&gt; extaddr &lt;value&gt;</p><p>/vcard set &lt;index&gt; street &lt;value&gt;</p><p>/vcard set &lt;index&gt; locality &lt;value&gt;</p><p>/vcard set &lt;index&gt; region &lt;value&gt;</p><p>/vcard set &lt;index&gt; pocode &lt;value&gt;</p><p>/vcard set &lt;index&gt; country &lt;value&gt;</p><p>/vcard set &lt;index&gt; type domestic|international</p><p>/vcard set &lt;index&gt; home on|off</p><p>/vcard set &lt;index&gt; work on|off</p><p>/vcard set &lt;index&gt; voice on|off</p><p>/vcard set &lt;index&gt; fax on|off</p><p>/vcard set &lt;index&gt; pager on|off</p><p>/vcard set &lt;index&gt; msg on|off</p><p>/vcard set &lt;index&gt; cell on|off</p><p>/vcard set &lt;index&gt; video on|off</p><p>/vcard set &lt;index&gt; bbs on|off</p><p>/vcard set &lt;index&gt; modem on|off</p><p>/vcard set &lt;index&gt; isdn on|off</p><p>/vcard set &lt;index&gt; pcs on|off</p><p>/vcard set &lt;index&gt; preferred on|off</p><p>/vcard set &lt;index&gt; parcel on|off</p><p>/vcard set &lt;index&gt; postal on|off</p><p>/vcard set &lt;index&gt; internet on|off</p><p>/vcard set &lt;index&gt; x400 on|off</p><p>/vcard add nickname &lt;nickname&gt;</p><p>/vcard add birthday &lt;date&gt;</p><p>/vcard add address</p><p>/vcard add tel &lt;number&gt;</p><p>/vcard add email &lt;userid&gt;</p><p>/vcard add jid &lt;jid&gt;</p><p>/vcard add title &lt;title&gt;</p><p>/vcard add role &lt;role&gt;</p><p>/vcard add note &lt;note&gt;</p><p>/vcard add url &lt;url&gt;</p><p>/vcard remove &lt;index&gt;</p><p>/vcard refresh</p><p>/vcard save</p><h2>ARGUMENTS</h2>
<p><b>get [&lt;nick|contact&gt;]</b></p>
<p>Get your vCard, if a nickname/contact is provided, get that user's vCard</p>
<p><b>photo open &lt;nick|contact&gt; [&lt;index&gt;]</b></p>
<p>Download a user's photo from their vCard to a file, and open it. If index is not specified, download the first photo (usually avatar) from their vCard</p>
<p><b>photo save &lt;nick|contact&gt;</b></p>
<p>Download a user's photo from their vCard to a file. If index is not specified, download the first photo (usually avatar) from their vCard. If output is not specified, download the photo to profanity's photos directory.</p>
<p><b>photo open-self [&lt;index&gt;]</b></p>
<p>Download a photo from your vCard to a file, and open it. If index is not specified, download the first photo (usually avatar) from your vCard</p>
<p><b>photo save-self</b></p>
<p>Download a photo from your vCard to a file. If index is not specified, download the first photo (usually avatar) from your vCard. If output is not specified, download the photo to profanity's photos directory. Same arguments as `photo open`</p>
<p><b>set fullname &lt;fullname&gt;</b></p>
<p>Set your vCard's fullname to the specified value</p>
<p><b>set name family &lt;family&gt;</b></p>
<p>Set your vCard's family name to the specified value</p>
<p><b>set name given &lt;given&gt;</b></p>
<p>Set your vCard's given name to the specified value</p>
<p><b>set name middle &lt;middle&gt;</b></p>
<p>Set your vCard's middle name to the specified value</p>
<p><b>set name prefix &lt;prefix&gt;</b></p>
<p>Set your vCard's prefix name to the specified value</p>
<p><b>set name suffix &lt;suffix&gt;</b></p>
<p>Set your vCard's suffix name to the specified value</p>
<p><b>set &lt;index&gt; [&lt;value&gt;]</b></p>
<p>Set the main field in a element in your vCard to the specified value, or if no value was specified, modify the field in an editor, This only works in elements that have one field.</p>
<p><b>set &lt;index&gt; pobox &lt;value&gt;</b></p>
<p>Set the P.O. box in an address element in your vCard to the specified value.</p>
<p><b>set &lt;index&gt; extaddr &lt;value&gt;</b></p>
<p>Set the extended address in an address element in your vCard to the specified value.</p>
<p><b>set &lt;index&gt; street &lt;value&gt;</b></p>
<p>Set the street in an address element in your vCard to the specified value.</p>
<p><b>set &lt;index&gt; locality &lt;value&gt;</b></p>
<p>Set the locality in an address element in your vCard to the specified value.</p>
<p><b>set &lt;index&gt; region &lt;value&gt;</b></p>
<p>Set the region in an address element in your vCard to the specified value.</p>
<p><b>set &lt;index&gt; pocode &lt;value&gt;</b></p>
<p>Set the P.O. code in an address element in your vCard to the specified value.</p>
<p><b>set &lt;index&gt; type domestic|international</b></p>
<p>Set the type in an address element in your vCard to either domestic or international.</p>
<p><b>set &lt;index&gt; home on|off</b></p>
<p>Set the home option in an element in your vCard. (address, telephone, e-mail only)</p>
<p><b>set &lt;index&gt; work on|off</b></p>
<p>Set the work option in an element in your vCard. (address, telephone, e-mail only)</p>
<p><b>set &lt;index&gt; voice on|off</b></p>
<p>Set the voice option in a telephone element in your vCard.</p>
<p><b>set &lt;index&gt; fax on|off</b></p>
<p>Set the fax option in a telephone element in your vCard.</p>
<p><b>set &lt;index&gt; pager on|off</b></p>
<p>Set the pager option in a telephone element in your vCard.</p>
<p><b>set &lt;index&gt; msg on|off</b></p>
<p>Set the message option in a telephone element in your vCard.</p>
<p><b>set &lt;index&gt; cell on|off</b></p>
<p>Set the cellphone option in a telephone element in your vCard.</p>
<p><b>set &lt;index&gt; video on|off</b></p>
<p>Set the video option in a telephone element in your vCard.</p>
<p><b>set &lt;index&gt; bbs on|off</b></p>
<p>Set the BBS option in a telephone element in your vCard.</p>
<p><b>set &lt;index&gt; modem on|off</b></p>
<p>Set the modem option in a telephone element in your vCard.</p>
<p><b>set &lt;index&gt; isdn on|off</b></p>
<p>Set the ISDN option in a telephone element in your vCard.</p>
<p><b>set &lt;index&gt; pcs on|off</b></p>
<p>Set the PCS option in a telephone element in your vCard.</p>
<p><b>set &lt;index&gt; preferred on|off</b></p>
<p>Set the preferred option in an element in your vCard. (address, telephone, e-mail only)</p>
<p><b>set &lt;index&gt; parcel on|off</b></p>
<p>Set the parcel option in an address element in your vCard.</p>
<p><b>set &lt;index&gt; postal on|off</b></p>
<p>Set the postal option in an address element in your vCard.</p>
<p><b>set &lt;index&gt; internet on|off</b></p>
<p>Set the internet option in an e-mail address in your vCard.</p>
<p><b>set &lt;index&gt; x400 on|off</b></p>
<p>Set the X400 option in an e-mail address in your vCard.</p>
<p><b>add nickname &lt;nickname&gt;</b></p>
<p>Add a nickname to your vCard</p>
<p><b>add birthday &lt;date&gt;</b></p>
<p>Add a birthday date to your vCard</p>
<p><b>add address</b></p>
<p>Add an address to your vCard</p>
<p><b>add tel &lt;number&gt;</b></p>
<p>Add a telephone number to your vCard</p>
<p><b>add email &lt;userid&gt;</b></p>
<p>Add an e-mail address to your vCard</p>
<p><b>add jid &lt;jid&gt;</b></p>
<p>Add a Jabber ID to your vCard</p>
<p><b>add title &lt;title&gt;</b></p>
<p>Add a title to your vCard</p>
<p><b>add role &lt;role&gt;</b></p>
<p>Add a role to your vCard</p>
<p><b>add note &lt;note&gt;</b></p>
<p>Add a note to your vCard</p>
<p><b>add url &lt;url&gt;</b></p>
<p>Add a URL to your vCard</p>
<p><b>remove &lt;index&gt;</b></p>
<p>Remove a element in your vCard by index</p>
<p><b>refresh</b></p>
<p>Refreshes the local copy of the current account's vCard (undoes all your unpublished modifications)</p>
<p><b>save</b></p>
<p>Save changes to the server</p>
